import bpy,sys,json,hashlib,numpy as np
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
P=Path(__file__).resolve().parents[1];repo=P.parents[1];sys.path.insert(0,str(repo/'research/g1-bum07-manual-sculpt/tools'))
from scene_contract import capture
source=repo/'research/g1-bum07-ai-sculpt/G1-AI-working.blend';bpy.ops.wm.open_mainfile(filepath=str(source),use_scripts=False);before=capture();o=next(o for o in bpy.context.scene.objects if o.type=='MESH');m=o.data;W=o.matrix_world;inv=W.inverted();v0=[W@k.co for k in m.shape_keys.key_blocks[0].data];q=np.load(P/'final/world.npy');faces=[list(f.vertices) for f in m.polygons]
def intersections(v,fs):
 tree=BVHTree.FromPolygons(v,fs,all_triangles=False,epsilon=1e-7);return sorted([list((a,b)) for a,b in tree.overlap(tree) if a<b and not(set(fs[a])&set(fs[b]))])
beforeCross=intersections(v0,faces)
for i,v in enumerate(q):
 co=inv@Vector(v);m.vertices[i].co=co;m.shape_keys.key_blocks[0].data[i].co=co
m.update();bpy.context.view_layer.update();after=capture();cross=intersections([W@v.co for v in m.vertices],faces)
a,b=before['raw'],after['raw'];assert a['topology_sha']==b['topology_sha'] and a['UV']==b['UV'] and a['keys'][1:]==b['keys'][1:];assert all(k['value']==0 for k in b['keys']);assert before['setup']==after['setup'];assert a['basis_sha']!=b['basis_sha']
ratio=b['signed_volume']/a['signed_volume'];new=[c for c in cross if c not in beforeCross]
# Evaluated surface BVH as well as cage; exclude adjacent triangles sharing vertices.
def evaluated():
 ob=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh();me.calc_loop_triangles();vs=[ob.matrix_world@x.co for x in me.vertices];fs=[list(t.vertices) for t in me.loop_triangles];hit=intersections(vs,fs);ob.to_mesh_clear();return hit
post_eval=evaluated()
ob=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh();(P/'final/evaluated.json').write_text(json.dumps({'world':[list(ob.matrix_world@v.co) for v in me.vertices],'edges':[list(e.vertices) for e in me.edges],'polygons':[list(f.vertices) for f in me.polygons]}));ob.to_mesh_clear()
# Read donor separately after capturing candidate data, then reopen candidate after save.
s=bpy.context.scene;s['provenance']='AI_ASSISTED_BLENDER_CONSTRAINED_CAGE_FITTING';s['art_approval']='PENDING';bpy.data.objects['HEAD_ONLY_LABEL'].data.body='G1-R REPAIR / NOT APPROVED'
bpy.context.preferences.filepaths.save_version=0;target=P/'final/G1-R-after.blend';assert not target.exists();bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(source),use_scripts=False);o=next(o for o in bpy.context.scene.objects if o.type=='MESH');pre_eval=evaluated();new_eval=[c for c in post_eval if c not in pre_eval]
report={'before':before,'after':after,'volume_ratio':ratio,'cage_intersections_before':beforeCross,'cage_intersections_after':cross,'new_cage_intersections':new,'evaluated_triangle_intersections_before':pre_eval,'evaluated_triangle_intersections_after':post_eval,'new_evaluated_intersections':new_eval,'intersection_method':'BVHTree polygon overlap, shared-vertex pairs excluded; finite epsilon, not exhaustive exact collision proof','technical_result':'PASS_SCOPED' if not new and not new_eval and b['finite'] and b['tiny_faces']==0 and .65<ratio<1.35 else 'FAIL','native_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'art_result':'OWNER_PENDING'}
(P/'final/geometry-audit.json').write_text(json.dumps(report,indent=2));print('AUDIT',report['technical_result'],'VOLUME',ratio,'INTERSECTIONS',len(new),len(new_eval))
