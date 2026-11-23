"""Package actual round2. Label/provenance only; no third geometry round."""
import bpy,sys,json,hashlib,shutil,math,statistics
from pathlib import Path
from mathutils import Vector,Matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ai_adapter import capture,compare_ai,PROVENANCE
r=Path(__file__).resolve().parents[1];src=r/'rounds/round2';assert len(json.loads((src/'render-metadata.json').read_text())['renders'])==4;target=r/'final/G1-AI-after.blend'
if target.exists():raise ValueError('Delivery exists; no silent overwrite')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();bpy.ops.wm.open_mainfile(filepath=str(r/'G1-AI-working.blend'),use_scripts=False);before=capture();bpy.ops.wm.open_mainfile(filepath=str(src/'G1-AI-round2.blend'),use_scripts=False);state=capture();p=json.loads((src/'provenance.json').read_text())
bpy.data.objects['HEAD_ONLY_LABEL'].data.body='G1-AI R2 / NOT APPROVED';s=bpy.context.scene;s['SELF_ART_REVIEW']='FAIL_G1_ART_TARGET_WITH_PARTIAL_GEOMETRIC_PROGRESS';s['OWNER_APPROVAL']='PENDING';s['G1_AI_ROUNDS_USED']=2
assert capture()['raw']==state['raw'] and capture()['setup']['head_matrix']==state['setup']['head_matrix'];bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(target),use_scripts=False);after=capture();assert after['raw']==state['raw'];result=compare_ai(before,after,p);assert result['technical_review_ready'],result['errors']
# Negative gate remains: an unchanged donor must not pass the AI adapter.
negative=compare_ai(before,before,p);assert not negative['technical_review_ready'] and 'NO_REAL_BASIS_GEOMETRY_CHANGE' in negative['errors']
mx=Matrix(before['setup']['head_matrix']).to_3x3();ds=[(mx@(Vector(b)-Vector(a))).length for a,b in zip(before['basis_coordinates'],after['basis_coordinates'])];ordered=sorted(ds)
report={'provenance_method':PROVENANCE,'manual_human_sculpt_claimed':False,'geometry_rounds':2,'final_geometry_byte_signatures_equal_round2':True,'only_delivery_label_metadata_changed':True,'before':before,'after':after,'comparison':result,'delta_stats_H':{'count_gt_1e5':sum(x>1e-5 for x in ds),'max':max(ds),'mean':statistics.mean(ds),'median':statistics.median(ds),'rms':math.sqrt(sum(x*x for x in ds)/len(ds)),'p95':ordered[math.ceil(.95*len(ds))-1]},'negative_unchanged_AI_submission_rejected':True,'technical_result':'PASS_SCOPED_GEOMETRY_AND_SETUP_CHECKS','self_art_result':'FAIL_G1_ART_TARGET_WITH_PARTIAL_GEOMETRIC_PROGRESS','owner_approval':'PENDING','native_sha256':sha(target),'limitations':['Finite/manifold/volume does not prove no self-intersection.','No rig/deformation/GLB/iPhone tests; no facial detail/hair work.','Head only; no measured full-body5H.']}
(r/'evidence/final-audit.json').write_text(json.dumps(report,indent=2));shutil.copy2(src/'vertex-deltas-from-donor.csv',r/'final/vertex-deltas.csv')
for f in (src/'renders').glob('*.png'):shutil.copy2(f,r/'final'/f.name)
print('ACTUAL_AFTER_DELIVERED',report['delta_stats_H'],report['technical_result'],report['self_art_result'],flush=True)
