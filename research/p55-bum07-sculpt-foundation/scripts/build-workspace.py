"""Technical workspace only. Append exact donor; never generate/sculpt a face."""
import bpy,math,json,hashlib,struct,zipfile,shutil
from mathutils import Vector,Matrix,Quaternion
from pathlib import Path
R=Path(__file__).resolve().parents[1];P54=R.parent/'p54-bum07-artist-workflow';archive=Path('/workspace/bum07-source-archives/human-base-meshes-bundle-v1.4.1.zip');expected=json.loads((P54/'evidence/human-bases-acquisition.json').read_text())['zip_sha256'];assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
cache=archive.parent/'v1.4.1';cache.mkdir(exist_ok=True)
with zipfile.ZipFile(archive) as z:
 for item in z.infolist():
  assert (cache/item.filename).resolve().is_relative_to(cache);z.extract(item,cache)
SOURCE=cache/'human-base-meshes-bundle-v1.4.1/human_base_meshes_bundle.blend';source_hash=hashlib.sha256(SOURCE.read_bytes()).hexdigest();old=json.loads((P54/'evidence/human-bundle-audit.json').read_text());assert source_hash==old['sha256']
name='Head - Generic Topology';bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(str(SOURCE),link=False) as (a,b):
 assert name in a.objects;b.objects=[name];b.texts=[x for x in ['README','License'] if x in a.texts]
o=bpy.data.objects[name];bpy.context.scene.collection.objects.link(o)
assert len([x for x in bpy.data.objects if x.type=='MESH'])==1
assert not o.children and not o.parent and o.asset_data.author=='Paul Kotelevets' and o.asset_data.license=='CC0'
assert len(o.data.vertices)==318 and len(o.data.polygons)==316 and all(len(x.vertices)==4 for x in o.data.polygons)
assert all(k.value==0 for k in o.data.shape_keys.key_blocks)
def geometry_signature(obj):
 m=obj.data;out={}
 def digest(items):
  h=hashlib.sha256()
  for x in items:h.update(x)
  return h.hexdigest()
 out['cage_vertices']=digest(struct.pack('<3f',*v.co) for v in m.vertices)
 out['polygons']=digest(struct.pack('<'+'I'*len(p.vertices),*p.vertices) for p in m.polygons)
 out['UV']={uv.name:digest(struct.pack('<2f',*x.uv) for x in uv.data) for uv in m.uv_layers}
 out['shape_keys']={k.name:digest(struct.pack('<3f',*v.co) for v in k.data) for k in m.shape_keys.key_blocks}
 out['key_values']={k.name:k.value for k in m.shape_keys.key_blocks};return out
bpy.context.view_layer.update()
sig=geometry_signature(o);source_transform=[list(x) for x in o.matrix_world];source_mods=[{'name':m.name,'type':m.type,'levels':getattr(m,'levels',None),'render_levels':getattr(m,'render_levels',None)} for m in o.modifiers]
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(R/'donor/head-generic-source-snapshot.blend'),compress=True)
# New workspace transforms/shading only. Exact cage, UV and all keys unchanged.
s=bpy.context.scene;s.unit_settings.system='NONE';s.unit_settings.scale_length=1;s.name='BUM07_P55_SCULPT_FOUNDATION_NOT_ART_APPROVED'
for c in list(s.collection.children):s.collection.children.unlink(c)
def col(n,status):
 c=bpy.data.collections.new(n);s.collection.children.link(c);c['status']=status;return c
cage=col('01_G1_SILHOUETTE__UNSCULPTED','Basis donor; manual G1 not started');face=col('02_G2_FACE__EMPTY_PENDING','EMPTY: no face sculpt produced');hair=col('03_G3_HAIR__EMPTY_PENDING','EMPTY: no hair produced');checks=col('04_APPROVED_CHECKPOINTS__EMPTY','EMPTY: no art checkpoint approved');refs=col('10_REFERENCE_BOARD__VIEWPORT_ONLY','Packed historical references, not new renders');guides=col('20_H_DATUM_AND_RENDER_GUIDES','Technical labels/rulers; never head geometry');studio=col('30_CAMERAS_AND_LIGHTS','True orthographic cameras')
for c in list(o.users_collection):c.objects.unlink(o)
cage.objects.link(o);o.name='BUM07_G1_WORKING_HEAD__DONOR_BASIS_NOT_SCULPTED';o['source_object']=name;o['source_author']='Paul Kotelevets';o['license']='CC0';o['art_status']='NOT BUM appearance; no manual sculpt started'
# One level both viewport/render so evaluated H is reproducible. Do not apply modifier.
for m in o.modifiers:
 if m.type=='SUBSURF':m.levels=1;m.render_levels=1
bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();points=[v.co.copy() for v in m.vertices];e.to_mesh_clear()
lo=[min(p[i] for p in points) for i in range(3)];hi=[max(p[i] for p in points) for i in range(3)];H=hi[2]-lo[2];scale=1/H;cx=(lo[0]+hi[0])/2;cy=(lo[1]+hi[1])/2
# Source contains a closed head, no neck; lower/anterior midline is chin.
o.matrix_world=Matrix.Translation(Vector((-cx*scale,-cy*scale,4-lo[2]*scale)))@Matrix.Scale(scale,4)
def empty(n,co,size=.035,collection=guides):
 x=bpy.data.objects.new(n,None);collection.objects.link(x);x.location=co;x.empty_display_type='PLAIN_AXES';x.empty_display_size=size;return x
empty('H0_CHIN__Z4',(0,0,4));empty('H1_CROWN__Z5',(0,0,5));empty('HEAD_TARGET__4_5H',(0,0,4.5));s['H_definition']='1H = evaluated neutral donor crown-to-chin Z range; no neck in this selected closed head. Skull topZ5, chinZ4. Head-only; full-body5H NOT measured.'
s['axis_convention']='+Z up; face -Y; +X anatomical LEFT. Uniform object transform only.';s['art_status']='P55 FOUNDATION ONLY / NO BUM ART APPROVAL'
# Presentation clay, not a BUM skin design.
clay=bpy.data.materials.new('P55_NEUTRAL_CLAY_PRESENTATION_ONLY');clay.use_nodes=True;p=clay.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(.34,.38,.43,1);p.inputs['Roughness'].default_value=.7;o.data.materials.append(clay)
# Pack historical reference assets, no external paths needed after save.
ref_specs=[('B_P51_AI_CONCEPT',R.parent/'p53b1-bum07-head-sculpt/reference/B-selected-P51.png'),('P52R_AI_FRONT',R.parent/'p52r-bum07-design-lock/turnaround/06-neutral-face-000.png'),('P52R_AI_45',R.parent/'p52r-bum07-design-lock/expressions/01-neutral-045.png'),('P52R_AI_PROFILE',R.parent/'p52r-bum07-design-lock/turnaround/03-profile-090.png'),('P52R_AI_BACK',R.parent/'p52r-bum07-design-lock/turnaround/04-back-180.png'),('R_BLENDER_FRONT',R.parent/'p53ar-bum07-refinement/renders/after/face-front-000.png'),('R_BLENDER_45',R.parent/'p53ar-bum07-refinement/renders/after/face-three-quarter-045.png')]
ref_records=[]
for i,(label,path) in enumerate(ref_specs):
 assert path.exists(),path;im=bpy.data.images.load(str(path),check_existing=False);im.name=label;im.pack();x=bpy.data.objects.new(label,None);refs.objects.link(x);x.empty_display_type='IMAGE';x.data=im;x.empty_display_size=1.35;x.location=(-4.6+(i%4)*1.7,2,6.1-(i//4)*2.05);x.rotation_euler=(math.pi/2,0,0);x.color=(1,1,1,1);x.hide_render=True;x['reference_kind']='AI concept only' if '_AI_' in label else 'Historical actual Blender render, not P55';ref_records.append({'name':label,'source':str(path.relative_to(R.parent)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'packed':True})
refs.hide_render=True
# Camera formula from P52R/P54; target new normalized head centre, not pixel-identical R.
cameras=[]
for angle in [0,45,90,180]:
 a=math.radians(angle);d=bpy.data.cameras.new(f'P55_ORTHO_{angle:03d}');d.type='ORTHO';d.ortho_scale=1.5;d.lens=50;d.clip_start=.01;d.clip_end=100;x=bpy.data.objects.new(d.name,d);studio.objects.link(x);x.location=(-12*math.sin(a),-12*math.cos(a),4.5);x.rotation_euler=(Vector((0,0,4.5))-x.location).to_track_quat('-Z','Y').to_euler();d['angle_degrees']=angle;d['target']=(0,0,4.5);cameras.append(x)
s.camera=cameras[0]
world=bpy.data.worlds.new('P55_Neutral_Studio');world.use_nodes=True;world.node_tree.nodes['Background'].inputs['Color'].default_value=(.12,.14,.17,1);world.node_tree.nodes['Background'].inputs['Strength'].default_value=.5;s.world=world
for n,loc,energy,size in [('KEY',(-3,-5,8),500,4),('FILL',(4,-3,5),250,3),('RIM',(1,4,7),450,3)]:
 d=bpy.data.lights.new(n,'AREA');d.energy=energy;d.shape='DISK';d.size=size;x=bpy.data.objects.new(n,d);studio.objects.link(x);x.location=loc;x.rotation_euler=(Vector((0,0,4.5))-x.location).to_track_quat('-Z','Y').to_euler()
# Camera-local ruler overlays only. They move with camera; head never changes.
hud=empty('CAMERA_LOCAL_TECHNICAL_RULER',(0,0,-3),collection=guides);hud.parent=s.camera;hud['not_head_geometry']=True
ink=bpy.data.materials.new('GUIDE_LIGHT');ink.use_nodes=True;nd=ink.node_tree.nodes;nd.clear();a=nd.new('ShaderNodeEmission');a.inputs[0].default_value=(.8,.86,.95,1);out=nd.new('ShaderNodeOutputMaterial');ink.node_tree.links.new(a.outputs[0],out.inputs['Surface'])
def line(n,pts):
 d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=.0009;d.bevel_resolution=0;sp=d.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,co in zip(sp.points,pts):p.co=(*co,1)
 x=bpy.data.objects.new(n,d);guides.objects.link(x);x.parent=hud;d.materials.append(ink);return x
fontpath='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';font=bpy.data.fonts.load(fontpath);font.pack()
def text(n,body,loc,size=.025):
 d=bpy.data.curves.new(n,'FONT');d.body=body;d.size=size;d.font=font;x=bpy.data.objects.new(n,d);guides.objects.link(x);x.parent=hud;x.location=loc;d.materials.append(ink);return x
line('1H_RULER',[(.43,-.5,0),(.43,.5,0)])
for i in range(5):
 y=-.5+i*.25;line(f'H_TICK_{i}',[(.416,y,0),(.445,y,0)]);text(f'H_VALUE_{i}',f'{i*.25:.2f}',(.452,y-.008,0),.021)
text('HEAD_ONLY_LABEL','DONOR BASIS / NOT BUM',(-.52,.64,0),.028);text('H_LABEL','1H',(.49,.55,0),.028);viewlabel=text('VIEW_LABEL','ORTHO 000',(-.52,-.64,0),.025)
for n in ['1H_RULER']+[f'H_TICK_{i}' for i in range(5)]:bpy.data.objects[n].location.x=.07
for i in range(5):
 x=bpy.data.objects[f'H_VALUE_{i}'];x.location.x=.518;x.data.size=.017
# Embedded practical workflow and provenance, accessible without repository/network.
instructions='''P55 HEAD GENERIC SCULPT FOUNDATION — NOT AN ART APPROVAL\n\nSelected source: Head - Generic Topology / Paul Kotelevets / CC0, Blender Human Base Meshes1.4.1.\nOnly the selected object appended. All10 key blocks preserved; all preset values0.\n318 vertices /316 quads /UVMap intact. Uniform object normalization only; no face sculpt.\n\nWORKSPACES\nBUM07_SCULPT: working head + concept image in lower editor.\nBUM07_REFERENCE_BOARD: seven packed historical refs at left of the head, front view.\nBUM07_README: this text. Reference empties are viewport-only; head remains visible in render.\n\nMANUAL G1 — ONLY AFTER OWNER AUTHORIZATION AND A PERSON OPERATING BLENDER\nSave As a new G1_before file, never overwrite donor/source/R/P55.\nWorking head is selected, Basis active, other design keys0. Tab into Edit Mode for large cage changes.\nUse proportional edit/Grab with deliberate front/profile decisions; no automatic preset is BUM.\nSave G1_after separately, render0/45/90/180 with same camera/light/H. Owner approves silhouette.\n\nG2 — FACE, AFTER G1 APPROVAL\nSave a new copy. Keep a key-preserving G1 checkpoint.\nFor high-detail sculpt, duplicate approved working head; on that COPY only use Shape Keys menu\nDelete All Shape Keys (Apply Mix) when appropriate, remove unapplied Subsurf, then add Multires.\nDo not apply/remesh the preserved donor or use Dyntopo on a key-preserving cage.\nHuman sculpt required: sockets/canthi/lids, cheeks, nose/alar, lips/corners/chin/ears.\nNo facial rig/Blink/Smile work is present in P55.\n\nG3 — HAIR, AFTER FACE APPROVAL\nCollection is EMPTY. No finished hair has been created. Sculpt by hand using B low side part.\nAnatomical LEFT = viewer RIGHT front; follow P52R5–7 main groups, not a cap.\n\nH/CAMERAS\n1H is evaluated neutral donor crown-to-chin at Subsurf1. TopZ5/chinZ4.\nOnly a head exists; full-body5H is a DESIGN TARGET, not a measured body in this file.\n+Z up, face-Y, anatomical LEFT+X. Four true ORTHO cameras, scale1.5H, target(0,0,4.5).\nHUD ruler is camera-local, does not alter head. render-checks.py reparents HUD for each view.\n\nREFERENCES\nP51/P52R = AI design references only. R = historical Blender renders. No P55 BUM art renders.\nOnly neutral donor checks are rendered. All images/font packed.\n\nSTOP AT P55. No production sculpt, hair, rig, animation, GLB or integration authorized.\n'''
t=bpy.data.texts.new('00_README_P55_MANUAL_WORKFLOW');t.write(instructions)
t=bpy.data.texts.new('01_PROVENANCE_CC0_SCOPE');t.write(f'SourceURL: '+json.loads((R/'evidence/acquisition.json').read_text())['url']+f'\nZIP SHA256: {expected}\nNative SHA256: {source_hash}\nObject: {name}\nAuthor: Paul Kotelevets\nObject metadata license: CC0\nBundle README CC0 applies to provided assets. Original separate License text describes Rain Rig BY4; retained in snapshot. No Rain rig/Scott/body is appended. Workspace guide/scene/material are technical additions. No BUM face sculpt.\n')
# Configure existing screens rather than fabricate unavailable interactive area splits.
layout=bpy.data.workspaces.get('Layout');modeling=bpy.data.workspaces.get('Modeling');scripting=bpy.data.workspaces.get('Scripting')
if layout:
 layout.name='BUM07_SCULPT'
 for screen in layout.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.overlay.show_floor=False;sp.shading.type='SOLID';sp.shading.light='STUDIO';sp.shading.color_type='MATERIAL'
   elif area.type=='DOPESHEET_EDITOR':area.type='IMAGE_EDITOR';area.spaces.active.image=bpy.data.images['B_P51_AI_CONCEPT']
if modeling:
 modeling.name='BUM07_REFERENCE_BOARD'
 for screen in modeling.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    rr=area.spaces.active.region_3d;rr.view_rotation=Quaternion((1,0,0),math.pi/2);rr.view_distance=9;rr.view_location=(-1.2,0,5);rr.view_perspective='ORTHO';area.spaces.active.overlay.show_floor=False
if scripting:
 scripting.name='BUM07_README'
 for screen in scripting.screens:
  for area in screen.areas:
   if area.type=='TEXT_EDITOR':area.spaces.active.text=bpy.data.texts['00_README_P55_MANUAL_WORKFLOW']
if bpy.context.window and layout:bpy.context.window.workspace=layout
bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.active_shape_key_index=0
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.resolution_x=1200;s.render.resolution_y=1600;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.filepath='//renders/donor-front-000.png';s.view_settings.view_transform='AgX'
assert geometry_signature(o)==sig
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=str(R/'bum07-p55-sculpt-workspace.blend'),compress=True)
proof={'baseline':'2f96d880b15b6d259b2f5bfe0080a39e3c0537e1','source_native_sha256':source_hash,'zip_sha256':expected,'asset':name,'author':'Paul Kotelevets','license':'CC0','snapshot':'donor/head-generic-source-snapshot.blend','snapshot_preserves_original_object_transform':source_transform,'source_modifiers':source_mods,'workspace_modifiers':[{'name':m.name,'type':m.type,'levels':getattr(m,'levels',None),'render_levels':getattr(m,'render_levels',None)} for m in o.modifiers],'geometry_signatures':sig,'geometry_UV_all_keys_unchanged':geometry_signature(o)==sig,'evaluated_source_local_bounds':{'min':lo,'max':hi},'H_source_units':H,'uniform_scale':scale,'workspace_matrix_world':[list(row) for row in o.matrix_world],'H_datum':'evaluated neutral head Subsurf1, crownZ5/chinZ4; no full body ratio measured','references':ref_records,'reference_images_packed':True,'production_sculpt_started':False,'art_approval':False,'scope':'One donor head only; new technical scene/cameras/Hguide/referenceboard/clay, not BUM facial design'};(R/'evidence/build-provenance.json').write_text(json.dumps(proof,indent=2));assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==source_hash;print('P55_WORKSPACE_SAVED_NO_SCULPT',flush=True)
