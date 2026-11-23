"""Diagnostic-only fits under contour uncertainty; never saved as Blender candidates."""
from pathlib import Path
import json,numpy as np
P=Path(__file__).resolve().parents[1];script=P/'scripts/repair.py';source=script.read_text().split('q,report=solve();')[0];ns={'__file__':str(script),'__name__':'g1r_diagnostic'};exec(compile(source,str(script),'exec'),ns)
base=np.load(P/'final/world.npy');front=ns['frontW'].copy();profile=ns['profW'].copy();results=[]
for name,sign in [('visible_contours_plus_band',1),('visible_contours_minus_band',-1)]:
 ns['frontW']=front.copy();ns['profW']=profile.copy();ns['frontW'][:,0]+=sign*7/265;ns['profW'][:,0]+=sign*8/265
 q,r=ns['solve']();proj=(q-base)@np.array([[.70710678,0],[.70710678,0],[0,1.]])
 results.append({'case':name,'front_width_shift_px':sign*7,'profile_depth_shift_px':sign*8,'max_45_projection_delta_px':float(np.linalg.norm(proj,axis=1).max()*265),'rms_45_projection_delta_px':float(np.sqrt(np.mean(np.sum(proj*proj,axis=1)))*265),'front_residual':r['front'],'profile_residual':r['profile'],'saved_as_art_candidate':False})
(P/'final/landmark-sensitivity.json').write_text(json.dumps(results,indent=2));print(results)
