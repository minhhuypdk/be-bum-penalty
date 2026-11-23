"""GUI timer: ruler margin only. Never edit donor cage, UV or keys."""
import bpy,json,hashlib,struct
from pathlib import Path
r=Path(__file__).resolve().parents[1]
def done():
 o=next(x for x in bpy.context.scene.objects if x.type=='MESH');h=hashlib.sha256()
 for v in o.data.vertices:h.update(struct.pack('<3f',*v.co))
 assert h.hexdigest()==json.loads((r/'evidence/build-provenance.json').read_text())['geometry_signatures']['cage_vertices']
 for name in ['1H_RULER']+[f'H_TICK_{i}' for i in range(5)]:bpy.data.objects[name].location.x=.07
 for i in range(5):
  x=bpy.data.objects[f'H_VALUE_{i}'];x.location.x=.518;x.data.size=.017
 bpy.data.objects['H_LABEL'].location.x=.49;bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(r/'bum07-p55-sculpt-workspace.blend'),compress=True);print('P55_RULER_MARGIN_FINAL_SAVED',flush=True);return None
bpy.app.timers.register(done,first_interval=3)
