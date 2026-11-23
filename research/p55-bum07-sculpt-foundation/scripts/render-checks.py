"""Render unmodified donor Basis; only camera/HUD changes, never head shape."""
import bpy,json,hashlib,struct,time
from pathlib import Path
r=Path(__file__).resolve().parents[1];p=r/'bum07-p55-sculpt-workspace.blend';sha=hashlib.sha256(p.read_bytes()).hexdigest();bpy.ops.wm.open_mainfile(filepath=str(p),use_scripts=False);s=bpy.context.scene;o=next(x for x in s.objects if x.type=='MESH');hud=bpy.data.objects['CAMERA_LOCAL_TECHNICAL_RULER'];label=bpy.data.objects['VIEW_LABEL'];bpy.context.view_layer.update()
def fp():
 h=hashlib.sha256();h.update(str([list(x) for x in o.matrix_world]).encode());h.update(str((o.hide_render,o.hide_viewport)).encode())
 for v in o.data.vertices:h.update(struct.pack('<3f',*v.co))
 for k in o.data.shape_keys.key_blocks:
  h.update(str((k.name,k.value)).encode())
  for v in k.data:h.update(struct.pack('<3f',*v.co))
 return h.hexdigest()
f=fp();rows=[]
for angle,slug in [(0,'front'),(45,'three-quarter'),(90,'profile'),(180,'back')]:
 s.camera=bpy.data.objects[f'P55_ORTHO_{angle:03d}'];hud.parent=s.camera;hud.location=(0,0,-3);label.data.body=f'ORTHO {angle:03d}';bpy.context.view_layer.update();assert fp()==f and not o.hide_render;t=time.time();s.render.filepath=str(r/'renders'/f'donor-{slug}-{angle:03d}.png');bpy.ops.render.render(write_still=True);assert fp()==f
 rows.append({'angle':angle,'file':f'renders/donor-{slug}-{angle:03d}.png','camera':s.camera.name,'type':s.camera.data.type,'ortho_scale':s.camera.data.ortho_scale,'head_fingerprint':f,'duration_seconds':round(time.time()-t,3),'SHA256':hashlib.sha256(Path(s.render.filepath).read_bytes()).hexdigest(),'HUD_only_reparented':True});(r/'evidence/render-metadata.json').write_text(json.dumps({'source':'Actual Blender4.3.2 CyclesCPU; donor Basis, not BUM; no AI/postprocessing','native_SHA256':sha,'resolution':[1200,1600],'samples':32,'head_unchanged_all_views':True,'renders':rows},indent=2));print('DONOR_RENDER_READY',angle,flush=True)
assert hashlib.sha256(p.read_bytes()).hexdigest()==sha;print('P55_FOUR_RENDERS_COMPLETE_NO_NATIVE_CHANGE',flush=True)
