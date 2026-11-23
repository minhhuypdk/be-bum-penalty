"""Actual Blender render of a geometry round; no head changes or native saves."""
import bpy,sys,argparse,json,hashlib,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ai_adapter import capture,compare_ai
r=Path(__file__).resolve().parents[1];ap=argparse.ArgumentParser();ap.add_argument('--round',type=int,choices=[1,2],required=True);a=ap.parse_args(sys.argv[sys.argv.index('--')+1:]);d=r/'rounds'/f'round{a.round}';p=d/f'G1-AI-round{a.round}.blend';out=d/'renders';out.mkdir(exist_ok=True);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();original=sha(p)
bpy.ops.wm.open_mainfile(filepath=str(r/'G1-AI-working.blend'),use_scripts=False);baseline=capture();bpy.ops.wm.open_mainfile(filepath=str(p),use_scripts=False);state=capture();prov=json.loads((d/'provenance.json').read_text());audit=compare_ai(baseline,state,prov);assert audit['technical_review_ready'],audit['errors'];s=bpy.context.scene
marker=lambda v:{'raw':v['raw'],'matrix':v['setup']['head_matrix'],'visible':v['visible'],'index':v['active_key_index'],'pin':v['pin_key']}
fixed=marker(state);hud=bpy.data.objects['CAMERA_LOCAL_TECHNICAL_RULER'];rows=[];s.cycles.seed=0
for angle,slug in [(0,'front'),(45,'three-quarter'),(90,'profile'),(180,'back')]:
 s.camera=bpy.data.objects[f'P55_ORTHO_{angle:03d}'];hud.parent=s.camera;hud.location=(0,0,-3);bpy.data.objects['VIEW_LABEL'].data.body=f'ORTHO {angle:03d}';bpy.data.objects['HEAD_ONLY_LABEL'].data.body=f'G1-AI R{a.round} / NOT APPROVED';s.render.filepath=str(out/f'head-{slug}-{angle:03d}.png');bpy.context.view_layer.update();assert marker(capture())==fixed;t=time.time();bpy.ops.render.render(write_still=True);assert marker(capture())==fixed and sha(p)==original
 rows.append({'angle':angle,'file':str(Path(s.render.filepath).relative_to(d)),'sha256':sha(Path(s.render.filepath)),'duration_seconds':round(time.time()-t,3),'head_data_unchanged_during_render':True,'camera':s.camera.name,'type':s.camera.data.type,'ortho_scale':s.camera.data.ortho_scale})
 (d/'render-metadata.json').write_text(json.dumps({'round':a.round,'native_sha256':original,'engine':'Blender4.3.2 CyclesCPU32samples, seed0; no AI/postprocessing','resolution':[1200,1600],'same_model_all_views':True,'fixed_setup_matches_baseline':True,'renders':rows,'art_approval':'PENDING'},indent=2));print('G1AI_REAL_RENDER_READY',a.round,angle,flush=True)
print('ROUND_RENDER_SET_COMPLETE',a.round,flush=True)
