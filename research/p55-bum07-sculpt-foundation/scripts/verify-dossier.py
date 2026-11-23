"""Offline foundation integrity only; no art acceptance, network or model mutations."""
from pathlib import Path
import hashlib,json,struct,ast
r=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=json.loads((r/'evidence/build-provenance.json').read_text());assert p['geometry_UV_all_keys_unchanged'] and not p['production_sculpt_started'] and not p['art_approval'];assert p['asset']=='Head - Generic Topology' and p['author']=='Paul Kotelevets' and p['license']=='CC0'
a=json.loads((r/'evidence/workspace-audit.json').read_text());assert len(a)==2
for x in a:
 assert x['source_geometry_UV_all_keys_exact'] and x['one_head_mesh_only'] and x['edit_mode_enter_exit_without_change'] and x['vertices']==318 and x['quad_faces']==316 and x['armatures']==0 and x['actions']==0
 assert x['native_SHA_before']==x['native_SHA_after']==sha(r/x['file'])
w=a[1];assert abs(w['evaluated_head_H']-1)<1e-5 and w['unit_system']=='NONE' and len(w['cameras'])==4 and w['packed_reference_images']==7 and w['shape_key_values_zero'] and len(w['empty_checkpoint_collections'])==3
m=json.loads((r/'evidence/render-metadata.json').read_text());assert m['native_SHA256']==sha(r/'bum07-p55-sculpt-workspace.blend') and len(m['renders'])==4 and m['head_unchanged_all_views']
assert {x['angle'] for x in m['renders']}=={0,45,90,180};assert len({x['head_fingerprint'] for x in m['renders']})==1
for x in m['renders']:
 q=r/x['file'];b=q.read_bytes();assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1200,1600);assert sha(q)==x['SHA256'] and x['type']=='ORTHO' and x['ortho_scale']==1.5
u=json.loads((r/'evidence/gui-verification.json').read_text());assert u['native_SHA256']==m['native_SHA256'] and u['SCULPT_layout_visually_verified'] and u['REFERENCE_BOARD_visually_verified']
assert sha(r.parent/'p53ar-bum07-refinement/bum07-p53ar-refinement.blend')==json.loads((r/'evidence/protected-state-before-push.json').read_text())['R_SHA256']
cache=Path('/workspace/bum07-source-archives/human-base-meshes-bundle-v1.4.1.zip')
if cache.exists():assert sha(cache)==p['zip_sha256']
else:print('Original archive not local; source re-download/hash check not repeated by this offline verifier')
for f in (r/'scripts').glob('*.py'):ast.parse(f.read_text())
for n,expected in json.loads((r/'SHA256SUMS.json').read_text()).items():assert sha(r/n)==expected,n
print('P55_FOUNDATION_INTEGRITY_PASS;DONOR_CAGE_UV_10KEYS_PRESERVED;NO_BUM_ART_APPROVAL')
