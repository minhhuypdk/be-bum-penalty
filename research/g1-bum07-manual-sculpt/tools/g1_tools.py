"""Blender CLI G1 support. Never sculpt, remove keys/UV, or save a candidate.
Only prepare-working saves a NEW technical copy with text/scene metadata.
"""
import sys,argparse,json,hashlib,datetime,shutil
from pathlib import Path
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scene_contract import capture,compare,sha,CAMERAS
ROOT=Path(__file__).resolve().parents[1];CFG=json.loads((ROOT/'config.json').read_text());BEFORE=ROOT/CFG['before'];WORK=ROOT/CFG['working']
def file_sha(p):return sha(p.read_bytes())
def read(p):
 h=file_sha(p);bpy.ops.wm.open_mainfile(filepath=str(p),use_scripts=False);r=capture();assert file_sha(p)==h;return r,h
def validate_notes(path):
 n=json.loads(path.read_text());required=['artist','completed_at','changes_summary','shape_keys_handling','manual_tools_used','regions_changed','known_issues']
 for k in required:
  if not n.get(k):raise ValueError('Human notes missing: '+k)
 if n.get('manual_sculpt_confirmed') is not True:raise ValueError('Human manual-sculpt confirmation missing')
 if n.get('stage')!='G1_MANUAL_SILHOUETTE' or n.get('baseline_sha256')!=CFG['before_sha256'] or n.get('baseline_commit')!=CFG['baseline_commit']:raise ValueError('Wrong notes stage/baseline')
 if not isinstance(n['regions_changed'],list) or not set(n['regions_changed'])<=set(['skull','forehead','temples','cheeks','jaw','chin','occiput']):raise ValueError('Wrong G1 regions')
 for k in ['artist','changes_summary','shape_keys_handling','known_issues']:
  if not isinstance(n[k],str) or not n[k].strip():raise ValueError('Empty human notes: '+k)
 if not isinstance(n['manual_tools_used'],list) or not all(isinstance(x,str) and x.strip() for x in n['manual_tools_used']):raise ValueError('Manual tools list required')
 dt=datetime.datetime.fromisoformat(n['completed_at'].replace('Z','+00:00'))
 if dt.tzinfo is None:raise ValueError('completed_at must include timezone')
 if n.get('owner_approval')!='PENDING':raise ValueError('Intake notes must not pre-approve G1')
 return n
def new_review_out(p):
 p=p.resolve();allowed=(ROOT/'reviews').resolve()
 if not p.is_relative_to(allowed) or p==allowed:raise ValueError('Output must be a NEW reviews/<run> directory')
 if p.exists():raise ValueError('Refuse to overwrite an existing review directory')
 return p
def safe_report(state):
 # Coordinates are retained in the read-only audit, no mesh is changed.
 return state
ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['prepare-working','self-test','audit','render-pair']);ap.add_argument('--candidate',type=Path);ap.add_argument('--notes',type=Path);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
assert file_sha(BEFORE)==CFG['before_sha256'],'Immutable before changed'
source=ROOT/CFG['source_workspace'];assert file_sha(source)==CFG['before_sha256'],'P55 original changed'
before,bsha=read(BEFORE)
if args.mode=='prepare-working':
 if args.out.resolve()!=WORK.resolve() or file_sha(WORK)!=CFG['before_sha256']:raise ValueError('Prepare only the initial exact working copy, never overwrite a sculpt')
 bpy.context.scene['G1_STAGE']='WORKING_COPY_WAITING_FOR_HUMAN; no manual sculpt by Codex';bpy.context.scene.name='BUM07_G1_MANUAL_WORKSPACE_NOT_SCULPTED'
 guide=(ROOT/'MANUAL-SCULPT-GUIDE.md').read_text();t=bpy.data.texts.new('G1_HUMAN_SCULPT_GUIDE_VI');t.write(guide)
 for sc in bpy.data.workspaces.get('BUM07_README').screens:
  for area in sc.areas:
   if area.type=='TEXT_EDITOR':area.spaces.active.text=t
 assert capture()==before,'Prep must change no head/setup inventory'
 bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(WORK),compress=True)
 check,_=read(WORK);assert check==before
 CFG['working_initial_sha256']=file_sha(WORK);CFG['working_initial_geometry_changed']=False;(ROOT/'config.json').write_text(json.dumps(CFG,indent=2));print('PREPARATION_COPY_ONLY_NO_SCULPT');sys.exit(0)
if args.mode=='self-test':
 # Test baseline/tooling and unchanged-copy refusal, NOT a submitted artist file.
 out=args.out.resolve()
 if out.exists():raise ValueError('Self-test output already exists')
 working,wsha=read(WORK);diff=compare(before,working,CFG['minimum_basis_delta_H_for_changed_gate']);assert diff['errors']==['NO_REAL_BASIS_GEOMETRY_CHANGE'],diff
 assert before['raw']['vertices']==318 and before['raw']['quads']==316 and len(before['raw']['keys'])==10 and len(before['raw']['UV'])==1 and len(before['references'])==7
 assert all(c['type']=='ORTHO' and abs(c['scale']-1.5)<1e-6 for c in before['setup']['cameras'])
 try:validate_notes(ROOT/'templates/SCULPT-NOTES.template.json')
 except ValueError:pass
 else:raise AssertionError('Unfilled notes accepted')
 assert not (ROOT/CFG['after']).exists();assert file_sha(source)==bsha
 out.mkdir(parents=True);(out/'preparation-test.json').write_text(json.dumps({'scope':'PREPARATION_TOOLING_TEST_ONLY_NOT_G1_AUDIT_OR_ACCEPTANCE','baseline_sha256':bsha,'working_sha256':wsha,'working_binary_differs_due_to_metadata':bsha!=wsha,'baseline_and_working_head_UV_keys_setup_identical':True,'unchanged_copy_refused_as_sculpt':diff,'G1_after_exists':False,'new_render_produced':False,'unfilled_notes_rejected':True,'actual_artist_audit_and_render_positive_path':'NOT_RUN_NO_REAL_SUBMISSION','G1_result':'NOT_PERFORMED_WAITING_FOR_HUMAN'},indent=2));(out/'baseline-contract.json').write_text(json.dumps(before,indent=2));print('TOOLING_SELF_TEST_PASS; G1_NOT_SCULPTED');sys.exit(0)
if not args.candidate or not args.notes:raise ValueError('Actual artist candidate AND completed human notes required')
candidate=args.candidate.resolve()
if candidate in [BEFORE.resolve(),source.resolve()]:raise ValueError('Immutable source is not a sculpt submission')
notes=validate_notes(args.notes);after,csha=read(candidate);diff=compare(before,after,CFG['minimum_basis_delta_H_for_changed_gate'])
if not diff['changed_vertices_above_threshold']:
 print('REFUSED_NO_REAL_SCULPT: file metadata/presets/transforms alone are not G1. No review/render created.');sys.exit(2)
out=new_review_out(args.out)
if args.mode=='render-pair' and not diff['technical_review_ready']:
 print('REFUSED_RENDER: fix technical issues manually first: '+','.join(diff['errors']));sys.exit(2)
out.mkdir(parents=True);report={'scope':'ACTUAL_SUBMISSION_TECHNICAL_REVIEW_NOT_ART_ACCEPTANCE','before_SHA256':bsha,'candidate_SHA256':csha,'notes':notes,'diff':diff,'before':safe_report(before),'candidate':safe_report(after),'result':'READY_FOR_OWNER_REVIEW' if diff['technical_review_ready'] else 'NEEDS_MANUAL_TECHNICAL_REPAIR','manual_authorship':'Human attestation only; not proved by geometry or file hash'};(out/'audit.json').write_text(json.dumps(report,indent=2))
if args.mode=='audit':print(report['result']);sys.exit(0 if diff['technical_review_ready'] else 2)
# Both preflight captures completed before any image. Same fixed cameras/lights/clay required.
rows=[]
for label,path,expected in [('before',BEFORE,bsha),('after',candidate,csha)]:
 state,h=read(path);s=bpy.context.scene;head=next(o for o in s.objects if o.type=='MESH');head_sig={k:state[k] for k in ['raw','visible','active_key_index','pin_key']};head_matrix=state['setup']['head_matrix'];hud=bpy.data.objects['CAMERA_LOCAL_TECHNICAL_RULER'];viewlabel=bpy.data.objects['VIEW_LABEL'];title=bpy.data.objects['HEAD_ONLY_LABEL'];s.cycles.seed=0
 for angle in [0,45,90,180]:
  s.camera=bpy.data.objects[f'P55_ORTHO_{angle:03d}'];hud.parent=s.camera;hud.location=(0,0,-3);viewlabel.data.body=f'ORTHO {angle:03d}';title.data.body='G1 BEFORE / DONOR' if label=='before' else 'G1 MANUAL AFTER / NOT APPROVED';d=out/label;d.mkdir(exist_ok=True);s.render.filepath=str(d/f'head-{angle:03d}.png');bpy.ops.render.render(write_still=True)
  now=capture();assert {k:now[k] for k in ['raw','visible','active_key_index','pin_key']}==head_sig and now['setup']['head_matrix']==head_matrix;assert file_sha(path)==expected
  rows.append({'label':label,'angle':angle,'PNG':str(Path(s.render.filepath).relative_to(out)),'SHA256':file_sha(Path(s.render.filepath)),'native_SHA256':expected,'head_basis_unchanged_during_render':True})
 assert file_sha(path)==expected
(out/'render-metadata.json').write_text(json.dumps({'source':'Actual Blender render; no AI/postprocessing','fixed_setup_identical_preflight':True,'render_setup':before['setup'],'renders':rows,'art_approval':'PENDING_OWNER'},indent=2));print('REAL_SUBMISSION_REVIEW_IMAGES_READY_NOT_ART_APPROVAL')
