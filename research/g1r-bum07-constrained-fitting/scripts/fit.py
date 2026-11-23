"""One constrained cage fit; fixed cameras, ARAP local/global, no proportional fields."""
import json,numpy as np
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsqr
P=Path(__file__).resolve().parents[1]
if __name__=='__main__' and (P/'trial/world.npy').exists(): raise RuntimeError('Existing candidate: replay only in a separate copy; no extra art rounds.')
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
 q=V.copy();hist=[]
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
  for view,line,axis,weight in [('front',frontW,0,12/tol),('profile',profW,1,12/tol)]:
   edges=sil(q,view);counts[view]=len(edges)
   for a,b in edges:
    mid=(q[a]+q[b])/2;target=nearest(mid[[axis,2]],line);w=weight
    if view=='profile' and 4.12<mid[2]<4.38:w*=.25
    for k,d in enumerate([axis,2]):
     eq([(3*a+d,.5),(3*b+d,.5)],target[k],w)
     if view=='front':
      aa,bb=mir[a],mir[b];eq([(3*aa+d,.5),(3*bb+d,.5)],-target[k] if d==0 else target[k],w)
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
   return lens.min()>.5 and lens.max()<1.8
  while step>1/128 and not valid(q+delta*step):step/=2
  if step<=1/128:break
  q+=step*delta;hist.append({'iteration':it,'step':step,'max_update_H':float(np.linalg.norm(step*delta,axis=1).max()),'contour_edges':counts})
  if hist[-1]['max_update_H']<1e-5:break
 def residual(view,line,axis):
  dist=[np.linalg.norm((q[a]+q[b])[[axis,2]]/2-nearest((q[a]+q[b])[[axis,2]]/2,line))*265 for a,b in sil(q,view)]
  return {'samples':len(dist),'mean_px':float(np.mean(dist)),'rms_px':float(np.sqrt(np.mean(np.square(dist)))),'max_px':float(max(dist)),'note':'cage edge midpoint to skin polyline, not evaluated render silhouette'}
 return q,{'iterations':hist,'front':residual('front',frontW,0),'profile':residual('profile',profW,1),'max_delta_H':float(np.linalg.norm(q-V,axis=1).max())}
q,report=solve();np.save(P/'trial/world.npy',q);(P/'trial/solver.json').write_text(json.dumps(report,indent=2));print('BASE',report['front'],report['profile'],report['max_delta_H'])
sensitivity=[]
for label,tol,prior in [('tolerance_loose',1.5,0),('tolerance_tight',.75,0),('occiput_plus',1,.02),('occiput_minus',1,-.02)]:
 v,r=solve(tol,prior);np.save(P/f'trial/sensitivity-{label}.npy',v)
 # Held-out45 projection sensitivity to priors, not fitted to concept45.
 proj=(v-q)@np.array([[.70710678,0],[.70710678,0],[0,1.]])
 sensitivity.append({'case':label,'max_45_projection_delta_px':float(np.linalg.norm(proj,axis=1).max()*265),'rms_45_projection_delta_px':float(np.sqrt(np.mean(np.sum(proj*proj,axis=1)))*265),'residual':{'front':r['front'],'profile':r['profile']}})
(P/'trial/sensitivity.json').write_text(json.dumps(sensitivity,indent=2));print('SENSITIVITY',sensitivity)
