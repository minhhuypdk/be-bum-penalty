import bpy,json,sys
from pathlib import Path
P=Path(__file__).resolve().parents[1];repo=P.parents[1]
sys.path.insert(0,str(repo/'research/g1-bum07-manual-sculpt/tools'))
from scene_contract import capture
bpy.ops.wm.open_mainfile(filepath=str(repo/'research/g1-bum07-ai-sculpt/G1-AI-working.blend'),use_scripts=False)
o=next(o for o in bpy.context.scene.objects if o.type=='MESH');W=o.matrix_world
v=[list(W@k.co) for k in o.data.shape_keys.key_blocks[0].data]
(P/'data/donor.json').write_text(json.dumps({'world':v,'faces':[list(f.vertices) for f in o.data.polygons],'edges':[list(e.vertices) for e in o.data.edges],'audit':capture()},indent=2))
print('EXPORT',len(v),min(x[1] for x in v),max(x[1] for x in v))
