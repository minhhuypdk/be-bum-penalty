"""Read-only packaging verification. Does not fit/sculpt or render."""
from pathlib import Path
import json,hashlib
from PIL import Image
P=Path(__file__).resolve().parents[1];repo=P.parents[1]
def read(f):return json.loads((P/f).read_text())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
a=read('final/geometry-audit.json');r=read('final/native-readback.json')
assert sha(P/'final/G1-R-after.blend')==a['native_sha256']==r['native_sha256']
assert a['technical_result']=='PASS_SCOPED' and r['technical_geometry_result']=='PASS_SCOPED'
assert a['new_cage_intersections']==a['new_evaluated_intersections']==[]
assert a['before']['raw']['basis_sha']!=a['after']['raw']['basis_sha']
for k in ['topology_sha','UV']:assert a['before']['raw'][k]==a['after']['raw'][k]
assert a['before']['raw']['keys'][1:]==a['after']['raw']['keys'][1:]
assert all(k['value']==0 for k in a['after']['raw']['keys'])
for stage in ['trial','final']:
 m=read(f'{stage}/render-metadata.json');assert len(m['renders'])==4 and m['same_model']
 for x in m['renders']:
  f=P/stage/x['file'];assert sha(f)==x['sha256'];assert Image.open(f).size==(1200,1600);assert x['type']=='ORTHO' and x['ortho_scale']==1.5
for x in read('final/comparison-sources.json'):assert sha(repo/x['source'])==x['sha256']
assert sha(repo/'research/g1-bum07-ai-sculpt/G1-AI-working.blend')=='2cbed040131586b1ba601b1e7a9ea0dba27b7df06ae8a34649c2e3169f3fe036'
assert len(list(P.rglob('*.blend')))==2
assert not any(P.rglob('*.glb'))
assert read('final/evaluated-residual.json')['profile']['within_tolerance_fraction']<1
print('PASS packaging/native/render hashes and preserved donor. Overall G1-R remains FAIL; no art acceptance.')
