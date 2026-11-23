"""Read-only verification of delivered files; never edits Blender geometry."""
import hashlib,json,struct
from pathlib import Path
P=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads((P/p).read_text())
a=read('evidence/final-audit.json')
assert a['technical_result']=='PASS_SCOPED_GEOMETRY_AND_SETUP_CHECKS',a['technical_result']
assert a['geometry_rounds']==2 and a['negative_unchanged_AI_submission_rejected']
assert a['provenance_method']=='AI_ASSISTED_BLENDER_GEOMETRY_EDIT'
assert a['manual_human_sculpt_claimed'] is False
assert a['self_art_result'].startswith('FAIL')
assert sha(P/'final/G1-AI-after.blend')==a['native_sha256']
b,c=a['before']['raw'],a['after']['raw']
assert c['vertices']==318 and c['quads']==316 and c['polygons']==316
assert b['basis_sha']!=c['basis_sha']
assert b['topology_sha']==c['topology_sha'] and b['UV']==c['UV']
assert b['keys'][1:]==c['keys'][1:]
assert all(k['value']==0 for k in c['keys'])
for n in (1,2):
 root=P/f'rounds/round{n}'; m=read(f'rounds/round{n}/render-metadata.json')
 assert sha(root/f'G1-AI-round{n}.blend')==m['native_sha256']
 assert m['same_model_all_views'] and m['fixed_setup_matches_baseline']
 assert len(m['renders'])==4
 for r in m['renders']:
  p=root/r['file']; assert sha(p)==r['sha256']
  assert r['type']=='ORTHO' and r['head_data_unchanged_during_render']
  assert struct.unpack('>II',p.read_bytes()[16:24])==(1200,1600)
  if n==2: assert sha(P/'final'/p.name)==sha(p)
assert sha(P/'final/vertex-deltas.csv')==sha(P/'rounds/round2/vertex-deltas-from-donor.csv')
for r in read('evidence/before-render-source.json'): assert sha(P/r['file'])==r['sha256']
assert sha(P/'G1-AI-working.blend')=='2cbed040131586b1ba601b1e7a9ea0dba27b7df06ae8a34649c2e3169f3fe036'
assert sha(P.parent/'g1-bum07-manual-sculpt/working/G1-working.blend')==sha(P/'G1-AI-working.blend')
assert a['final_geometry_byte_signatures_equal_round2']
assert (P/'BUM07-G1AI-BEFORE-AFTER.pdf').read_bytes().startswith(b'%PDF')
print('PASS: file integrity, real Basis delta, preserved topology/UV/keys, two rounds, four fixed ORTHO renders; art remains FAIL.')
