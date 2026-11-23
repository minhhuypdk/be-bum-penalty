from pathlib import Path
import hashlib,json
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parents[1];repo=P.parents[1];out=P/'final/comparison';out.mkdir(exist_ok=True);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22);sources=[]
for angle,slug in [(0,'front'),(45,'three-quarter'),(90,'profile'),(180,'back')]:
 name=f'head-{slug}-{angle:03d}.png';paths=[repo/f'research/g1-bum07-ai-sculpt/reference/P55-before/donor-{slug}-{angle:03d}.png',repo/'research/g1-bum07-ai-sculpt/final'/name,P/'final/renders'/name];sheet=Image.new('RGB',(1800,885),'white');d=ImageDraw.Draw(sheet)
 for i,(label,p) in enumerate(zip(['P5.5 donor','G1-AI final','G1-R repair / NOT APPROVED'],paths)):
  im=Image.open(p).convert('RGB');assert im.size==(1200,1600);sheet.paste(im.resize((600,800)),(i*600,45));d.text((i*600+12,10),label,font=font,fill='black');sources.append({'source':str(p.relative_to(repo)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 d.text((10,852),f'{angle} deg | Same P55 cameras / clay / lights / 1H scale; labels differ. Blender renders only.',font=font,fill='black');sheet.save(out/f'comparison-{angle:03d}.png')
(P/'final/comparison-sources.json').write_text(json.dumps(sources,indent=2))
