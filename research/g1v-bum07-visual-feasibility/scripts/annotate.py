from pathlib import Path
import csv,json,hashlib
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[3];P=R/'research/g1v-bum07-visual-feasibility';S=R/'research/p52r-bum07-design-lock/turnaround'
# Original source pixel positions, hand-marked by visual inspection; not automatic keypoint detection.
D={
'front':('01-front-000.png',[('F01','chin',505,345,'VISIBLE',6),('F02','cheek L',423,280,'VISIBLE',7),('F03','cheek R',590,280,'VISIBLE',7),('F04','jaw L',445,319,'VISIBLE',7),('F05','jaw R',568,319,'VISIBLE',7),('F06','forehead',505,155,'VISIBLE',8),('F07','temple L',413,208,'PARTLY_OCCLUDED',12),('F08','temple R',594,208,'PARTLY_OCCLUDED',12),('F09','eye L',465,219,'VISIBLE',4),('F10','eye R',550,219,'VISIBLE',4),('F11','nose tip',505,269,'VISIBLE',5),('F12','scalp top?',505,80,'INFERRED_HIDDEN',30)]),
'045':('02-three-quarter-045.png',[('Q01','chin',584,344,'VISIBLE',7),('Q02','near cheek',510,276,'SURFACE_NOT_CONTOUR',10),('Q03','far cheek contour',613,282,'VISIBLE',7),('Q04','jaw',540,332,'VISIBLE',8),('Q05','forehead',602,170,'VISIBLE',8),('Q06','nose tip',604,270,'VISIBLE',5),('Q07','ear center',428,253,'VISIBLE',6),('Q08','temple?',482,203,'PARTLY_OCCLUDED',15)]),
'profile':('03-profile-090.png',[('P01','chin tip',580,335,'VISIBLE',7),('P02','forehead',598,184,'VISIBLE',8),('P03','nose tip',618,264,'VISIBLE',5),('P04','subnasal',600,281,'VISIBLE',6),('P05','jaw-neck turn',535,337,'VISIBLE',8),('P06','ear center',467,252,'VISIBLE',6),('P07','occiput hair',336,190,'HAIR_ONLY',8),('P08','occiput skull?',365,190,'INFERRED_HIDDEN',30),('P09','scalp top?',468,82,'INFERRED_HIDDEN',30),('P10','nape hair',445,320,'HAIR_ONLY',8)]),
'back':('04-back-180.png',[('B01','hair crown',506,45,'HAIR_ONLY',8),('B02','hair L',366,172,'HAIR_ONLY',8),('B03','hair R',646,172,'HAIR_ONLY',8),('B04','nape hair',508,323,'HAIR_ONLY',9),('B05','ear L',397,262,'VISIBLE',7),('B06','ear R',621,262,'VISIBLE',7),('B07','occiput center?',508,185,'INFERRED_HIDDEN',35)])}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16); small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
rows=[]; manifest=[]
for idx,(view,(file,pts)) in enumerate(D.items()):
 im=Image.open(S/file).convert('RGB'); crop=(300,25,700,420); panel=im.crop(crop).resize((800,790)); out=Image.new('RGB',(1100,1000),'white');out.paste(panel,(0,65));draw=ImageDraw.Draw(out)
 draw.text((15,12),f'{view} | P5.2R AI CONCEPT - 2D ANNOTATION, NOT 3D',font=font,fill='black')
 for j,(id,label,x,y,kind,tol) in enumerate(pts):
  color='#b96b00' if kind in ['INFERRED_HIDDEN','PARTLY_OCCLUDED','HAIR_ONLY'] else '#007f86';xx=(x-300)*2; yy=(y-25)*2+65
  draw.ellipse((xx-5,yy-5,xx+5,yy+5),fill=color);draw.text((xx+7,yy-15),id,font=small,fill=color)
  if kind=='INFERRED_HIDDEN': draw.ellipse((xx-tol*2,yy-tol*2,xx+tol*2,yy+tol*2),outline=color,width=2)
  draw.text((810,80+29*j),f'{id} {label}',font=small,fill=color)
  rows.append(dict(view=view,source=file,id=id,label=label,x_px=x,y_px=y,evidence=kind,uncertainty_px=tol,coordinate_space='original 1024x1536; origin top-left'))
 draw.text((15,885),'Teal: visible surface/contour. Amber: hair / hidden / partly occluded.',font=font,fill='black')
 draw.text((15,920),'Circles: estimate uncertainty, not measured skull. No mesh or calibrated camera.',font=font,fill='black')
 out.save(P/'annotations'/f'{view}-landmarks.png')
 manifest.append({'source':str((S/file).relative_to(R)),'sha256':hashlib.sha256((S/file).read_bytes()).hexdigest()})
with (P/'data/landmarks.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n");w.writeheader();w.writerows(rows)
p51=R/'research/p51-bum07-art-direction/concepts/B-gio-san-co.png'
manifest.append({'source':str(p51.relative_to(R)),'sha256':hashlib.sha256(p51.read_bytes()).hexdigest(),'use':'Viewed art direction; no neutral coordinate transfer from smiling P5.1'})
(P/'data/sources.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Ratios are image-space proxies, deliberately not normalized to an invisible skull H.
F={r['id']:r for r in rows if r['view']=='front'}
width=F['F03']['x_px']-F['F02']['x_px'];jaw=F['F05']['x_px']-F['F04']['x_px'];eyes=F['F10']['x_px']-F['F09']['x_px']
(P/'data/image-ratios.json').write_text(json.dumps({'measurement_type':'MANUALLY_ANNOTATED_2D_PROXY_NOT_MESH','front_cheek_width_px':width,'front_jaw_width_px':jaw,'front_eye_center_span_px':eyes,'jaw_to_cheek':jaw/width,'eye_span_to_cheek':eyes/width,'uncertainty':'Endpoint uncertainty in landmarks.csv; cheek width ±14px worst case, jaw ±14px, eyes ±8px. No calibrated H; do not equate these to design ratios.'},indent=2)+'\n')
# Four-panel overview, original photos remain unmodified in history.
board=Image.new('RGB',(2200,2000),'white')
for i,v in enumerate(D):board.paste(Image.open(P/'annotations'/f'{v}-landmarks.png'),(i%2*1100,i//2*1000))
board.save(P/'annotations/LANDMARK-BOARD.png')
