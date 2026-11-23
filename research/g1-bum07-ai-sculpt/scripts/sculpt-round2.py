"""Second and FINAL round. Only lower-cheek/jaw/chin fixes identified in R1 renders."""
import bpy,sys,math,json,hashlib,csv
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ai_adapter import capture,compare_ai,PROVENANCE
R=Path(__file__).resolve().parents[1];BASE=R/'rounds/round1/G1-AI-round1.blend';OUT=R/'rounds/round2';OUT.mkdir(exist_ok=True);target=OUT/'G1-AI-round2.blend'
if target.exists():raise ValueError('Round2 exists. No overwriting or third round permitted.')
assert (BASE.parent/'ART-REVIEW.md').exists();assert len(json.loads((BASE.parent/'render-metadata.json').read_text())['renders'])==4
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();oldsha=sha(BASE);bpy.ops.wm.open_mainfile(filepath=str(R/'G1-AI-working.blend'),use_scripts=False);donor=capture();bpy.ops.wm.open_mainfile(filepath=str(BASE),use_scripts=False);before=capture();o=next(x for x in bpy.context.scene.objects if x.type=='MESH');m=o.data;ks=m.shape_keys.key_blocks;W=o.matrix_world.copy();INV=W.inverted();local=[v.co.copy() for v in ks[0].data];P=[W@v for v in local];q=[v.copy() for v in P]
def g(z,c,r):return math.exp(-((z-c)/r)**2)
def ss(a,b,x):
 t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
for i,p in enumerate(P):
 x,y,z=p;front=1-ss(-.10,.10,y);lower=1-ss(4.12,4.18,z);central=1-ss(.10,.24,abs(x))
 # Broad lower chin carry, not lip/teeth detailing. No new point or sphere added.
 chin=front*lower*central
 q[i].y += .025*chin*g(z,4.035,.085)
 q[i].z += .020*chin*g(z,4.015,.072)
 # Return some lower-jaw fullness and widen the U-like low chin contour.
 q[i].x += x*front*(.045*g(z,4.16,.115)+.060*g(z,4.035,.065))
 # Lateral lower-cheek plane only; central eyes/nose/mouth protected by x mask.
 lateral=ss(.12,.22,abs(x))*(1-ss(.31,.39,abs(x)))*front*g(z,4.29,.15)
 q[i].y -= .010*lateral;q[i].x += x*.035*lateral
for i,v in enumerate(q):c=INV@v;ks[0].data[i].co=c;m.vertices[i].co=c
m.update();bpy.context.view_layer.update();after=capture();prov={'method':PROVENANCE,'round':2,'manual_human_sculpt_claimed':False,'script':'scripts/sculpt-round2.py','input_round1_sha256':oldsha,'regions':['lower_cheeks','jaw','chin'],'tools':['Controlled proportional Basis coordinate edit'], 'identified_issues':'See round1/ART-REVIEW.md; pointed lowest chin and planar lower-cheek/jaw at45','preserved_from_R1':'Forehead/upper cranium/posterior unchanged by round2 field (tiny analytic tails below audit threshold may remain)','controls_H':{'chin_backward_max':.025,'chin_up_max':.020,'lateral_cheek_forward_max':.010},'max_rounds_reached':True,'feature_detail_policy':'No eyelid/lip/teeth/expression/hair sculpt'}
cumulative=compare_ai(donor,after,prov);increment=compare_ai(before,after,prov);assert cumulative['technical_review_ready'] and increment['technical_review_ready'],(cumulative['errors'],increment['errors']);assert [k['sha'] for k in donor['raw']['keys'][1:]]==[k['sha'] for k in after['raw']['keys'][1:]]
s=bpy.context.scene;s.name='BUM07_G1_AI_ACTUAL_GEOMETRY_FINAL_ROUND2';s['G1_STAGE']='G1_AI_ROUND2_ACTUAL_BASIS_EDIT_NOT_ART_APPROVED';s['provenance']=PROVENANCE;s['manual_human_sculpt_claimed']=False;o.name='BUM07_G1_AI_HEAD_BASIS_EDITED'
t=bpy.data.texts.new('G1_AI_ROUND2_CURRENT_PROVENANCE');t.write(json.dumps(prov,ensure_ascii=False,indent=2)+'\nAI geometry edit, not human/manual. Maximum2rounds reached. Stop for owner image review; no G2.');
for screen in bpy.data.workspaces.get('BUM07_README').screens:
 for a in screen.areas:
  if a.type=='TEXT_EDITOR':a.spaces.active.text=t
bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(target),compress=True);assert sha(BASE)==oldsha
(OUT/'provenance.json').write_text(json.dumps(prov,ensure_ascii=False,indent=2));(OUT/'audit.json').write_text(json.dumps({'before_donor':donor,'after':after,'comparison':cumulative,'increment_from_round1':increment,'native_sha256':sha(target)},indent=2))
with (OUT/'vertex-deltas-from-donor.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['index','before_local_x','before_local_y','before_local_z','after_local_x','after_local_y','after_local_z','delta_world_x_H','delta_world_y_H','delta_world_z_H','distance_H'])
 for i,(a,b) in enumerate(zip(donor['basis_coordinates'],ks[0].data)):
  delta=W.to_3x3()@(b.co-Vector(a));w.writerow([i,*a,*b.co,*delta,delta.length])
print('ROUND2_ACTUAL_GEOMETRY_SAVED',cumulative['changed_vertices_above_threshold'],cumulative['max_basis_delta_H'],'INCREMENT',increment['changed_vertices_above_threshold'],increment['max_basis_delta_H'],flush=True)
