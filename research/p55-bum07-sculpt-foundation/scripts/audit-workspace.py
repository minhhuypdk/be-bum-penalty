"""Readback & editability check only, never save/sculpt/export."""
import bpy,bmesh,json,hashlib,struct,math
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
r=Path(__file__).resolve().parents[1];proof=json.loads((r/'evidence/build-provenance.json').read_text())
def signature(o):
 def h(items):
  z=hashlib.sha256()
  for x in items:z.update(x)
  return z.hexdigest()
 m=o.data;return {'cage_vertices':h(struct.pack('<3f',*v.co) for v in m.vertices),'polygons':h(struct.pack('<'+'I'*len(p.vertices),*p.vertices) for p in m.polygons),'UV':{u.name:h(struct.pack('<2f',*v.uv) for v in u.data) for u in m.uv_layers},'shape_keys':{k.name:h(struct.pack('<3f',*v.co) for v in k.data) for k in m.shape_keys.key_blocks},'key_values':{k.name:k.value for k in m.shape_keys.key_blocks}}
results=[]
for file in ['donor/head-generic-source-snapshot.blend','bum07-p55-sculpt-workspace.blend']:
 p=r/file;sha=hashlib.sha256(p.read_bytes()).hexdigest();bpy.ops.wm.open_mainfile(filepath=str(p),use_scripts=False);s=bpy.context.scene;bpy.context.view_layer.update();objs=[x for x in s.objects if x.type=='MESH'];assert len(objs)==1;o=objs[0];assert signature(o)==proof['geometry_signatures'];assert o.asset_data.author=='Paul Kotelevets' and o.asset_data.license=='CC0';assert not any(x.type=='ARMATURE' for x in s.objects)
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bm=bmesh.from_edit_mesh(o.data);assert len(bm.verts)==318 and len(bm.faces)==316;bpy.ops.object.mode_set(mode='OBJECT');assert signature(o)==proof['geometry_signatures']
 report={'file':file,'source_geometry_UV_all_keys_exact':True,'one_head_mesh_only':True,'vertices':len(o.data.vertices),'quad_faces':len(o.data.polygons),'license':o.asset_data.license,'author':o.asset_data.author,'edit_mode_enter_exit_without_change':True,'native_SHA_before':sha,'native_SHA_after':hashlib.sha256(p.read_bytes()).hexdigest(),'no_file_save':True,'armatures':0,'actions':len(bpy.data.actions)}
 if file.startswith('donor/'):
  assert o.name=='Head - Generic Topology' and [list(row) for row in o.matrix_world]==proof['snapshot_preserves_original_object_transform']
 if file.startswith('bum07'):
  dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();pts=[e.matrix_world@v.co for v in m.vertices];m.calc_loop_triangles();height=max(x.z for x in pts)-min(x.z for x in pts);assert abs(height-1)<1e-5;assert abs(min(x.z for x in pts)-4)<1e-5 and abs(max(x.z for x in pts)-5)<1e-5;report.update({'evaluated_head_H':height,'triangles_evaluated':len(m.loop_triangles),'head_visible':not(o.hide_render or o.hide_viewport),'cameras':[],'packed_reference_images':len([x for x in bpy.data.images if x.packed_file]),'workspaces':[w.name for w in bpy.data.workspaces],'empty_checkpoint_collections':[c.name for c in s.collection.children if c.name.startswith(('02_','03_','04_')) and not len(c.objects)],'unpacked_file_images':[x.filepath for x in bpy.data.images if x.source=='FILE' and not x.packed_file],'unpacked_fonts':[x.filepath for x in bpy.data.fonts if x.filepath not in ['','<builtin>'] and not x.packed_file],'shape_key_values_zero':all(k.value==0 for k in o.data.shape_keys.key_blocks),'full_body_5H':'NOT_MEASURED; head only','GUI_visual_inspection':'See separate gui-verification.json; not established by this headless audit','unit_system':s.unit_settings.system})
  assert report['unit_system']=='NONE'
  assert bpy.data.workspaces['BUM07_REFERENCE_BOARD'].object_mode=='OBJECT'
  assert all(not a.spaces.active.show_object_viewport_light for sc in bpy.data.workspaces['BUM07_REFERENCE_BOARD'].screens for a in sc.areas if a.type=='VIEW_3D')
  assert report['head_visible'] and not report['unpacked_file_images'] and not report['unpacked_fonts'] and report['packed_reference_images']==7 and len(report['empty_checkpoint_collections'])==3
  for cn in ['P55_ORTHO_000','P55_ORTHO_045','P55_ORTHO_090','P55_ORTHO_180']:
   c=bpy.data.objects[cn];assert c.data.type=='ORTHO' and c.data.ortho_scale==1.5;a=world_to_camera_view(s,c,Vector((0,0,4)));b=world_to_camera_view(s,c,Vector((0,0,5)));report['cameras'].append({'name':cn,'type':c.data.type,'angle_degrees':c.data['angle_degrees'],'location':list(c.location),'ortho_scale':c.data.ortho_scale,'projected_1H_pixels':(b.y-a.y)*1600});assert abs((b.y-a.y)*1600-1600/1.5)<.01
  e.to_mesh_clear()
 assert report['native_SHA_before']==report['native_SHA_after'];results.append(report)
(r/'evidence/workspace-audit.json').write_text(json.dumps(results,indent=2));print('P55_NATIVE_READBACK_EDITABILITY_AND_H_PASS_NOT_ART_APPROVAL',flush=True)
