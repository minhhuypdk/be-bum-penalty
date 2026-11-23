import bpy,sys,json,hashlib
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parents[1];repo=P.parents[1];sys.path.insert(0,str(repo/'research/g1-bum07-manual-sculpt/tools'));from scene_contract import capture
expected=json.loads((P/'final/geometry-audit.json').read_text())
def eval_data():
 o=next(o for o in bpy.context.scene.objects if o.type=='MESH');ob=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh();v=[ob.matrix_world@x.co for x in me.vertices];f=[list(x.vertices) for x in me.polygons];ob.to_mesh_clear();return v,f
bpy.ops.wm.open_mainfile(filepath=str(repo/'research/g1-bum07-ai-sculpt/G1-AI-working.blend'),use_scripts=False);dv,df=eval_data()
bpy.ops.wm.open_mainfile(filepath=str(P/'final/G1-R-after.blend'),use_scripts=False);actual=json.loads(json.dumps(capture()));av,af=eval_data();assert df==af;assert actual['raw']==expected['after']['raw'];assert actual['basis_coordinates']==expected['after']['basis_coordinates'];assert actual['raw']['keys'][1:]==expected['before']['raw']['keys'][1:]
a=actual['setup'];b=expected['before']['setup']
for helper in a['render_helpers']:
 if helper['name']=='HEAD_ONLY_LABEL':helper['body']=next(x['body'] for x in b['render_helpers'] if x['name']=='HEAD_ONLY_LABEL')
assert a==b,'Only title label is allowed to change in setup'
flip=0;tiny=0
for f in df:
 for k in range(1,len(f)-1):
  i,j,l=f[0],f[k],f[k+1];n=(dv[j]-dv[i]).cross(dv[l]-dv[i]);m=(av[j]-av[i]).cross(av[l]-av[i]);flip+=int(n.dot(m)<=0);tiny+=int(m.length<1e-10)
result={'native_reopened':'PASS','raw_saved_geometry_matches_audit':True,'UV_keys_topology':'PASS','camera_lights_materials_subdivision_setup':'PASS_EXCEPT_DISCLOSED_TITLE','evaluated_triangle_orientation_reversals_vs_donor':flip,'evaluated_tiny_triangle_count':tiny,'technical_geometry_result':'PASS_SCOPED' if not flip and not tiny else 'FAIL','native_sha256':hashlib.sha256((P/'final/G1-R-after.blend').read_bytes()).hexdigest()};(P/'final/native-readback.json').write_text(json.dumps(result,indent=2));print(result)
