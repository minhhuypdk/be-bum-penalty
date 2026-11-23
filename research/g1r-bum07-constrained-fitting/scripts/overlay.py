from pathlib import Path
import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parents[1];repo=P.parents[1];D=json.loads((P/'final/evaluated.json').read_text());V=np.array(D['world']);E=D['edges'];trace=json.loads((P/'data/contours.json').read_text());out=P/'final/overlays';out.mkdir(exist_ok=True);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
metrics={}
for view,file,axis in [('front','01-front-000.png',0),('profile','03-profile-090.png',1)]:
 src=repo/'research/p52r-bum07-design-lock/turnaround'/file;im=Image.open(src).convert('RGB');dr=ImageDraw.Draw(im);points=[];errors=[];t=np.array(trace[view]);zline=4+(345-t[:,1])/265;values=(t[:,0]-505)/265 if axis==0 else -(t[:,0]-470)/265;order=np.argsort(zline)
 for z in np.linspace(4.025,4.51 if view=='front' else 4.635,100):
  vals=[]
  for a,b in E:
   if (z-V[a,2])*(z-V[b,2])>0 or abs(V[a,2]-V[b,2])<1e-10:continue
   f=(z-V[a,2])/(V[b,2]-V[a,2]);v=(1-f)*V[a]+f*V[b]
   if view=='front' and v[0]>0 and v[1]<-.085:vals.append(v[axis])
   if view=='profile' and abs(v[0])<.12 and v[1]<-.15:vals.append(v[axis])
  if vals:
   val=max(vals) if axis==0 else min(vals);u=505+265*val if axis==0 else 470-265*val;y=345-265*(z-4);points.append((float(u),float(y)));target=np.interp(z,zline[order],values[order]);errors.append(float(abs(val-target)*265))
 contour=[tuple(x) for x in t.tolist()];dr.line(contour,fill='#007f86',width=3);dr.line(points,fill='#e72f70',width=3)
 if view=='front':
  dr.line([(1010-x,y) for x,y in contour],fill='#007f86',width=3);dr.line([(1010-x,y) for x,y in points],fill='#e72f70',width=3)
 crop=im.crop((300,25,700,420)).resize((800,790));sheet=Image.new('RGB',(1050,1000),'white');sheet.paste(crop,(0,65));s=ImageDraw.Draw(sheet);s.text((15,12),f'{view} | G1-R evaluated mesh reprojection / P5.2R AI concept',font=font,fill='black');s.text((15,885),'Teal: reference skin trace. Pink: evaluated mesh section envelope.',font=font,fill='black');s.text((15,915),'Fixed 265px/H calibration assumption; NOT recovered source camera.',font=font,fill='black');s.text((15,945),'Hair / ears / hidden skull excluded; source concept is not Blender render.',font=font,fill='black');sheet.save(out/f'{view}-overlay.png')
 metrics[view]={'samples':len(errors),'mean_px':float(np.mean(errors)),'rms_px':float(np.sqrt(np.mean(np.square(errors)))),'max_px':max(errors),'tolerance_px':7 if axis==0 else 8,'within_tolerance_fraction':float(np.mean(np.array(errors)<=(7 if axis==0 else 8))),'method':'evaluated Subsurf1 edge-section envelope at100heights, fixed weak-perspective projection; not raster render silhouette'}
(P/'final/evaluated-residual.json').write_text(json.dumps(metrics,indent=2));print(metrics)
