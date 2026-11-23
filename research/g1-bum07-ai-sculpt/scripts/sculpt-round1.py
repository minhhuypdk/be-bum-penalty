"""G1-AI round1: controlled proportional Basis coordinate edits on exact Head Generic.
No primitives, shader tricks, retopo, deleted keys, extra subdivision or expressions.
"""
import bpy,math,json,hashlib,struct,csv
from pathlib import Path
from mathutils import Vector
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ai_adapter import capture,compare_ai,PROVENANCE
R=Path(__file__).resolve().parents[1];BASE=R/'G1-AI-working.blend';OUT=R/'rounds/round1';OUT.mkdir(exist_ok=True);target=OUT/'G1-AI-round1.blend'
if target.exists():raise ValueError('Round1 already exists; never silently overwrite a geometry round')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();original_sha=sha(BASE);bpy.ops.wm.open_mainfile(filepath=str(BASE),use_scripts=False);before=capture();o=next(x for x in bpy.context.scene.objects if x.type=='MESH');m=o.data;ks=m.shape_keys.key_blocks;assert len(m.vertices)==318 and len(m.polygons)==316 and all(k.value==0 for k in ks)
W=o.matrix_world.copy();INV=W.inverted();local=[p.co.copy() for p in ks[0].data];P=[W@p for p in local];q=[p.copy() for p in P]
def g(z,centre,radius):return math.exp(-((z-centre)/radius)**2)
def ss(a,b,x):
 t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
def front(y):return 1-ss(-.05,.24,y)
stages=[]
def log_stage(name,previous,description):
 ds=[(b-a).length for a,b in zip(previous,q)];stages.append({'stage':name,'intent':description,'vertices_changed_over_1e5H':sum(d>1e-5 for d in ds),'max_increment_H':max(ds)})
# G1.1: front oval with broad cheek fullness, narrower jaw and rounded lower contour.
prev=[p.copy() for p in q]
for i,p in enumerate(P):
 x,y,z=p;f=front(y)
 width=.070*g(z,4.36,.145)-.105*g(z,4.17,.105)+.145*g(z,4.045,.070)+.025*g(z,4.71,.19)
 q[i].x=x*(1+f*width)
 # Lower lateral chin very slightly; keep central lowest point, avoiding a sharp V.
 q[i].z=z-.010*f*g(z,4.065,.080)*math.sin(math.pi*min(1,abs(x)/.17))
log_stage('G1.1_FRONT',prev,'Broad oval/temple/cheek/jaw/chin form; no eyelid/lip detailing')
# G1.2: compress over-deep cranium and carry the whole front plane, not local features.
prev=[p.copy() for p in q]
for i,p in enumerate(P):
 x,y,z=p;rear=ss(-.025,.20,y);f=front(y)
 q[i].y += -.17*y*rear
 q[i].y += f*(.034*g(z,4.35,.30)+.024*g(z,4.045,.115)-.019*g(z,4.79,.17))
log_stage('G1.2_PROFILE',prev,'Reduce posterior depth; soften forehead/front-plane/chin relationship, no new nose/mouth geometry')
# G1.3: smooth DISPLACEMENT across side-face neighbours, never smooth original feature geometry.
prev=[p.copy() for p in q];adj=[set() for p in P]
for e in m.edges:a,b=e.vertices;adj[a].add(b);adj[b].add(a)
for _ in range(3):
 d=[a-b for a,b in zip(q,P)];new=[v.copy() for v in q]
 for i,p in enumerate(P):
  x,y,z=p;mask=ss(.12,.23,abs(x))*(1-ss(.31,.40,abs(x)))*g(z,4.40,.28)*front(y)
  if adj[i] and mask:
   avg=sum((d[j] for j in adj[i]),Vector())/len(adj[i]);new[i] += .22*mask*(avg-d[i])
 q=new
log_stage('G1.3_THREE_QUARTER',prev,'Blend broad temple-cheek-jaw displacement, protecting central facial features')
# G1.4: balance parietal/occipital width, no hair creation.
prev=[p.copy() for p in q]
for i,p in enumerate(P):
 x,y,z=p;rear=ss(.03,.28,y);q[i].x += x*rear*(.026*g(z,4.77,.19)-.045*g(z,4.34,.20))
log_stage('G1.4_BACK',prev,'Balance posterior cranial width and lower occiput, no hair')
# Write only Basis + underlying mesh coordinates; every other design-key coordinate remains original.
for i,p in enumerate(q):
 co=INV@p;ks[0].data[i].co=co;m.vertices[i].co=co
m.update();bpy.context.view_layer.update();after=capture();provenance={'method':PROVENANCE,'round':1,'manual_human_sculpt_claimed':False,'script':'scripts/sculpt-round1.py','input_sha256':original_sha,'regions':['skull','forehead','temples','cheeks','jaw','chin','occiput'],'tools':['Blender Python Basis coordinate edit','broad proportional displacement fields','three neighbour displacement-blend passes'],'stages':stages,'preset_values':'All design keys0; Basis active','key_policy':'Only Basis coordinates and matching mesh vertices edited; other9design key coordinates preserved exactly; future mixed presets not tested','feature_detail_policy':'Broad planes only; no dedicated eyelid/lip/teeth/expression/hair edits'}
result=compare_ai(before,after,provenance);assert result['technical_review_ready'],result['errors'];assert before['raw']['UV']==after['raw']['UV'];assert [k['sha'] for k in before['raw']['keys'][1:]]==[k['sha'] for k in after['raw']['keys'][1:]]
# Metadata clarifies current AI stage; head geometry already changed, not an empty workspace.
s=bpy.context.scene;s.name='BUM07_G1_AI_ACTUAL_BASIS_EDIT_ROUND1';s['G1_STAGE']='AI_ASSISTED_ACTUAL_GEOMETRY_EDIT_NOT_ART_APPROVED';s['provenance']=PROVENANCE;s['manual_human_sculpt_claimed']=False
text=bpy.data.texts.new('G1_AI_CURRENT_PROVENANCE');text.write(json.dumps(provenance,ensure_ascii=False,indent=2)+'\nActual Basis edited. Not a human/manual sculpt. G1 only, no hair/rig/GLB. Owner art review pending.')
for sc in bpy.data.workspaces.get('BUM07_README').screens:
 for area in sc.areas:
  if area.type=='TEXT_EDITOR':area.spaces.active.text=text
bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True)
assert sha(BASE)==original_sha
(OUT/'provenance.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2));(OUT/'audit.json').write_text(json.dumps({'before':before,'after':after,'comparison':result,'native_sha256':sha(target)},indent=2))
with (OUT/'vertex-deltas.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['index','before_local_x','before_local_y','before_local_z','after_local_x','after_local_y','after_local_z','delta_world_x_H','delta_world_y_H','delta_world_z_H','distance_H'])
 for i,(a,b) in enumerate(zip(local,ks[0].data)):
  d=W.to_3x3()@(b.co-a);w.writerow([i,*a,*b.co,*d,d.length])
print('ROUND1_ACTUAL_GEOMETRY_SAVED',result['changed_vertices_above_threshold'],result['max_basis_delta_H'],flush=True)
