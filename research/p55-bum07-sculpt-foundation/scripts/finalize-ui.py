"""Run in Blender GUI on a temporary display; only editor layout changes and save workspace."""
import bpy,json,hashlib,struct,traceback
from pathlib import Path
r=Path(__file__).resolve().parents[1]
def signatures(o):
 def h(rows):
  x=hashlib.sha256()
  for a in rows:x.update(a)
  return x.hexdigest()
 m=o.data;return {'cage_vertices':h(struct.pack('<3f',*v.co) for v in m.vertices),'polygons':h(struct.pack('<'+'I'*len(p.vertices),*p.vertices) for p in m.polygons),'UV':{u.name:h(struct.pack('<2f',*v.uv) for v in u.data) for u in m.uv_layers},'shape_keys':{k.name:h(struct.pack('<3f',*v.co) for v in k.data) for k in m.shape_keys.key_blocks},'key_values':{k.name:k.value for k in m.shape_keys.key_blocks}}
W=None
BEFORE=None
def finish():
 try:
  w=W;screen=w.screen;views=sorted([a for a in screen.areas if a.type=='VIEW_3D'],key=lambda a:a.x);assert len(views)==2
  ref=views[0];ref.type='IMAGE_EDITOR';ref.spaces.active.image=bpy.data.images['P52R_AI_FRONT'];v=views[1];sp=v.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=10;sp.overlay.show_extras=False;sp.overlay.show_relationship_lines=False;sp.overlay.show_floor=False
  for a in screen.areas:
   if a.type=='PROPERTIES':a.spaces.active.context='DATA'
  for x in bpy.data.collections['10_REFERENCE_BOARD__VIEWPORT_ONLY'].objects:x.show_name=True
  # Configure inactive screen data directly; window.workspace switches are deferred.
  rw=bpy.data.workspaces['BUM07_REFERENCE_BOARD'];rw.object_mode='OBJECT';w.workspace.object_mode='OBJECT'
  for sc in rw.screens:
   for area in sc.areas:
    if area.type=='VIEW_3D':
     rs=area.spaces.active;rs.show_object_viewport_light=False;rs.show_object_viewport_camera=False;rs.show_object_viewport_curve=False;rs.show_object_viewport_font=False;rs.overlay.show_relationship_lines=False;rs.region_3d.view_distance=5.6;rs.region_3d.view_location=(-1.9,2,5.15)
  s=bpy.context.scene;s.unit_settings.system='NONE';s.unit_settings.scale_length=1
  t=bpy.data.texts['00_README_P55_MANUAL_WORKFLOW'];body=t.as_string().replace('working head + concept image in lower editor.','packed reference on LEFT + working head on RIGHT. Select another packed image via dropdown.');t.clear();t.write(body)
  guide=r/'SCULPT-GUIDE.vi.md'
  if guide.exists():
   t=bpy.data.texts.get('02_HUONG_DAN_SCULPT_VI') or bpy.data.texts.new('02_HUONG_DAN_SCULPT_VI');t.clear();t.write(guide.read_text())
  bpy.app.timers.register(save_final,first_interval=.4)
 except Exception:traceback.print_exc();print('P55_GUI_LAYOUT_FAILED',flush=True)
 return None
def split():
 try:
  w=W;view=max((a for a in w.screen.areas if a.type=='VIEW_3D'),key=lambda a:a.width*a.height)
  with bpy.context.temp_override(window=w,area=view):bpy.ops.screen.area_split(direction='VERTICAL',factor=.35)
  bpy.app.timers.register(finish,first_interval=.3)
 except Exception:traceback.print_exc();print('P55_GUI_LAYOUT_FAILED',flush=True)
 return None
def save_final():
 try:
  w=W;ref=next(a for a in w.screen.areas if a.type=='IMAGE_EDITOR');region=next(x for x in ref.regions if x.type=='WINDOW')
  with bpy.context.temp_override(window=w,area=ref,region=region):bpy.ops.image.view_all(fit_view=True)
  o=next(x for x in bpy.context.scene.objects if x.type=='MESH');assert signatures(o)==BEFORE;bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(r/'bum07-p55-sculpt-workspace.blend'),compress=True)
  (r/'evidence/ui-layout.json').write_text(json.dumps({'GUI':'Blender4.3.2 on temporary Xvfb1600x1000, not shared desktop viewer','layout_actions':['Packed P52R reference LEFT35percent, working head RIGHT','Fit image, hide viewport extras/relationship lines only; head visible','Data properties exposes preserved keys','Reference board labels visible, Object Mode, studio helpers filtered by type','Unit system NONE:1sceneunit=1H, not metres'],'geometry_UV_keys_unchanged':True,'saved_workspace_only':True,'donor_and_R_not_saved':True,'screens':[{'workspace':ws.name,'areas':[{'type':a.type,'x':a.x,'y':a.y,'width':a.width,'height':a.height} for sc in ws.screens for a in sc.areas]} for ws in bpy.data.workspaces if ws.name.startswith('BUM07_')]},indent=2));print('P55_GUI_LAYOUT_FINAL_SAVED',flush=True)
 except Exception:traceback.print_exc();print('P55_GUI_LAYOUT_FAILED',flush=True)
 return None
def configure():
 global W,BEFORE
 try:
  W=bpy.context.window;W.workspace=bpy.data.workspaces['BUM07_SCULPT'];o=next(x for x in bpy.context.scene.objects if x.type=='MESH');BEFORE=signatures(o);assert BEFORE==json.loads((r/'evidence/build-provenance.json').read_text())['geometry_signatures'];view=max((a for a in W.screen.areas if a.type=='VIEW_3D'),key=lambda a:a.width*a.height);ed=next(a for a in W.screen.areas if a.type=='IMAGE_EDITOR')
  with bpy.context.temp_override(window=W,area=view):bpy.ops.screen.area_join(source_xy=(view.x+40,view.y+40),target_xy=(ed.x+40,ed.y+10))
  bpy.app.timers.register(split,first_interval=.3)
 except Exception:traceback.print_exc();print('P55_GUI_LAYOUT_FAILED',flush=True)
 return None
bpy.app.timers.register(configure,first_interval=3)
