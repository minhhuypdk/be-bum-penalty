"""One constrained cage fit; fixed cameras, ARAP local/global, no proportional fields."""
import json,numpy as np
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr
P=Path(__file__).resolve().parents[1]
if __name__=='__main__' and (P/'final/world.npy').exists(): raise RuntimeError('Existing candidate: replay only in a separate copy; no extra art rounds.')
D=json.loads((P/'data/donor.json').read_text());V=np.array(D['world']);F=D['faces'];E=np.array(D['edges']);N=len(V)
# Hand traced visible skin in original 1024x1536 P5.2R; ears/hair excluded.
front=np.array([[505,345],[525,342],[545,334],[568,319],[582,301],[590,280],[594,258],[596,237],[594,208]],float)
profile=np.array([[535,337],[552,344],[570,345],[583,339],[592,327],[596,307],[600,294],[600,281],[618,264],[607,247],[602,229],[598,211],[601,191],[600,175]],float)
# Fixed weak perspective design assumptions. H crown is hidden, never treated as measured.
frontW=np.c_[(front[:,0]-505)/265,4+(345-front[:,1])/265]
profW=np.c_[-(profile[:,0]-470)/265,4+(345-profile[:,1])/265]
(P/'data/contours.json').write_text(json.dumps({'source':'P5.2R turnaround; manually traced 2D skin only','front':front.tolist(),'profile':profile.tolist(),'confidence':{'front':'0.8; contour ±7px','profile':'0.7; contour ±8px; lip/nose weight0.25'},'camera':{'model':'fixed weak perspective; not recovered true camera','pixels_per_H':265,'front_origin_x':505,'profile_origin_x':470,'chin_y':345,'chin_world_z':4,'yaw_front':0,'yaw_profile':90,'pitch':0,'roll':0,'optimization_bounds':'all camera variables fixed; zero camera movement','hidden_crown':'y80 is an assumption only; not a target'},'excluded':['hair','ears','hidden crown','occiput landmarks','45 degree view']},indent=2))
# Face adjacency silhouette edges.
adj={tuple(sorted(e)):[] for e in E}
for fi,f in enumerate(F):
 for a,b in zip(f,f[1:]+f[:1]):adj[tuple(sorted((a,b)))].append(fi)
mir=np.array([np.argmin(np.linalg.norm(V-np.array([-v[0],v[1],v[2]]),axis=1)) for v in V])
def nearest(q,line):
 a=line[:-1];v=np.diff(line,axis=0);t=np.clip(np.sum((q-a)*v,axis=1)/np.sum(v*v,axis=1),0,1);pts=a+t[:,None]*v
 return pts[np.argmin(np.sum((pts-q)**2,axis=1))]
def sil(q,view):
 normals=np.array([np.cross(q[f[1]]-q[f[0]],q[f[2]]-q[f[0]]) for f in F]);out=[]
 for (a,b),fs in adj.items():
  if len(fs)!=2:continue
  axis=1 if view=='front' else 0
  if normals[fs[0],axis]*normals[fs[1],axis]>=0:continue
  mid=(q[a]+q[b])/2
  if view=='front':
   if not(mid[0]>.035 and mid[1]<-.08 and 4.01<mid[2]<4.53):continue
  else:
   if not(abs(mid[0])<.12 and mid[1]<-.17 and 4.0<mid[2]<4.65):continue
  out.append((a,b))
 return out

def solve(tol=1.0,prior=0.0):
 q=np.load(P/'trial/world.npy');hist=[]
 for it in range(24):
  rot=[]
  for i in range(N):
   nei=[b if a==i else a for a,b in E if a==i or b==i];A=(V[nei]-V[i]).T@(q[nei]-q[i]);u,s,vt=np.linalg.svd(A);r=vt.T@u.T
   if np.linalg.det(r)<0:vt[-1]*=-1;r=vt.T@u.T
   rot.append(r)
  rr=[];cc=[];vv=[];rhs=[]
  def eq(coeff,target,w):
   k=len(rhs);rhs.append(target*w)
   for c,v in coeff:rr.append(k);cc.append(c);vv.append(v*w)
  for a,b in E:
   target=.5*(rot[a]+rot[b])@(V[a]-V[b])
   for d in range(3):eq([(3*a+d,1),(3*b+d,-1)],target[d],5.0)
  # Soft symmetry; keep all sides, ears and unobserved skull anchored.
  for i in range(N):
   j=mir[i]
   if i<j:
    for d in range(3):eq([(3*i+d,1),(3*j+d,1 if d==0 else -1)],0,3)
   hidden=V[i,1]>.04 or V[i,2]>4.72
   for d in range(3):
    offset=prior if hidden and d==1 else 0
    eq([(3*i+d,1)],V[i,d]+offset,3.5 if hidden else .6)
  counts={}
  for view,line,axis,weight in [('front',frontW,0,16/tol),('profile',profW,1,16/tol)]:
   count=0
   for z in np.linspace(4.025,4.51 if view=='front' else 4.635,40):
    candidates=[]
    for a,b in E:
     za,zb=q[a,2],q[b,2]
     if (z-za)*(z-zb)>0 or abs(za-zb)<1e-8:continue
     t=(z-za)/(zb-za);v=(1-t)*q[a]+t*q[b]
     if view=='front' and (v[0]<=0 or v[1]>-.085):continue
     if view=='profile' and (abs(v[0])>.12 or v[1]>-.15):continue
     candidates.append((v[axis],a,b,t))
    if not candidates:continue
    value,a,b,t=(max(candidates) if view=='front' else min(candidates))
    # Interpolate observed contour at the SAME fixed height, never take inner socket edges.
    order=np.argsort(line[:,1]);target=float(np.interp(z,line[order,1],line[order,0]));w=weight
    if view=='profile' and 4.12<z<4.38:w*=.25
    eq([(3*a+axis,1-t),(3*b+axis,t)],target,w);count+=1
    if view=='front':eq([(3*mir[a]+axis,1-t),(3*mir[b]+axis,t)],-target,w)
   counts[view]=count
  # Linearized global volume preservation, plus hard volume bound in line search.
  vol=0.;grad=np.zeros_like(q)
  for f in F:
   for k in range(1,len(f)-1):
    i,j,l=f[0],f[k],f[k+1];vol+=np.dot(q[i],np.cross(q[j],q[l]))/6
    grad[i]+=np.cross(q[j],q[l])/6;grad[j]+=np.cross(q[l],q[i])/6;grad[l]+=np.cross(q[i],q[j])/6
  targetvol=sum(np.dot(V[f[0]],np.cross(V[f[k]],V[f[k+1]]))/6 for f in F for k in range(1,len(f)-1))
  eq([(3*i+d,grad[i,d]) for i in range(N) for d in range(3)],targetvol-vol+np.sum(grad*q),8)
  # Visible front eye/nose alignment: low confidence surface proxy, no detail sculpt.
  for loc,target in [([.16,-.32,4.48],[85/2/265,-.32,4+(345-219)/265]),([0,-.48,4.34],[0,-(618-470)/265,4+(345-269)/265])]:
   i=np.argmin(np.linalg.norm(V-np.array(loc),axis=1))
   for d in [0,2]:eq([(3*i+d,1)],target[d],2/tol)
  mat=coo_matrix((vv,(rr,cc)),shape=(len(rhs),N*3)).tocsr();new=lsqr(mat,np.array(rhs),atol=1e-9,btol=1e-9,iter_lim=700)[0].reshape(N,3)
  # Conservative trust region step; reject orientation reversal or excessive local strain.
  delta=new-q;step=1.
  def valid(z):
   for f in F:
    a=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]);b=np.cross(z[f[1]]-z[f[0]],z[f[2]]-z[f[0]])
    if np.dot(a,b)<=0 or np.linalg.norm(b)<.2*np.linalg.norm(a):return False
   lens=np.linalg.norm(z[E[:,0]]-z[E[:,1]],axis=1)/np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1)
   vol=sum(np.dot(z[f[0]],np.cross(z[f[k]],z[f[k+1]]))/6 for f in F for k in range(1,len(f)-1))
   ref=sum(np.dot(V[f[0]],np.cross(V[f[k]],V[f[k+1]]))/6 for f in F for k in range(1,len(f)-1))
   return lens.min()>.5 and lens.max()<1.8 and .8<vol/ref<1.2
  while step>1/128 and not valid(q+delta*step):step/=2
  if step<=1/128:break
  q+=step*delta;hist.append({'iteration':it,'step':step,'max_update_H':float(np.linalg.norm(step*delta,axis=1).max()),'contour_edges':counts})
  if hist[-1]['max_update_H']<1e-5:break
 def residual(view,line,axis):
  dist=[]
  for z in np.linspace(4.025,4.51 if view=='front' else 4.635,40):
   vals=[]
   for a,b in E:
    if (z-q[a,2])*(z-q[b,2])>0 or abs(q[a,2]-q[b,2])<1e-8:continue
    t=(z-q[a,2])/(q[b,2]-q[a,2]);v=(1-t)*q[a]+t*q[b]
    if view=='front' and v[0]>0 and v[1]<-.085:vals.append(v[axis])
    if view=='profile' and abs(v[0])<.12 and v[1]<-.15:vals.append(v[axis])
   if vals:
    order=np.argsort(line[:,1]);target=np.interp(z,line[order,1],line[order,0]);value=max(vals) if view=='front' else min(vals);dist.append(abs(value-target)*265)
  return {'samples':len(dist),'mean_px':float(np.mean(dist)),'rms_px':float(np.sqrt(np.mean(np.square(dist)))),'max_px':float(max(dist)),'note':'cage section-envelope at fixed heights; not evaluated render contour'}
 return q,{'iterations':hist,'front':residual('front',frontW,0),'profile':residual('profile',profW,1),'max_delta_H':float(np.linalg.norm(q-V,axis=1).max())}

q,report=solve();np.save(P/'final/world.npy',q);(P/'final/solver.json').write_text(json.dumps(report,indent=2));print('REPAIR',report['front'],report['profile'],report['max_delta_H'],flush=True)
sensitivity=[]
for label,tol,prior in [('tolerance_loose',1.5,0),('tolerance_tight',.75,0),('occiput_plus',1,.02),('occiput_minus',1,-.02)]:
 v,r=solve(tol,prior);np.save(P/f'final/sensitivity-{label}.npy',v);proj=(v-q)@np.array([[.70710678,0],[.70710678,0],[0,1.]])
 sensitivity.append({'case':label,'max_45_projection_delta_px':float(np.linalg.norm(proj,axis=1).max()*265),'rms_45_projection_delta_px':float(np.sqrt(np.mean(np.sum(proj*proj,axis=1)))*265),'residual':{'front':r['front'],'profile':r['profile']}})
(P/'final/sensitivity.json').write_text(json.dumps(sensitivity,indent=2));print('SENSITIVITY_DONE',flush=True)
