"""Validate annotations and source integrity; no Blender operations."""
from pathlib import Path
import csv,json,hashlib
from PIL import Image
P=Path(__file__).resolve().parents[1]; R=P.parents[1]
for s in json.loads((P/'data/sources.json').read_text()):
 assert hashlib.sha256((R/s['source']).read_bytes()).hexdigest()==s['sha256']
rows=list(csv.DictReader((P/'data/landmarks.csv').open()))
assert len(rows)==37 and len({r['id'] for r in rows})==37
for r in rows:
 assert 0<=int(r['x_px'])<1024 and 0<=int(r['y_px'])<1536
 assert int(r['uncertainty_px'])>0
 assert r['evidence'] in ['VISIBLE','PARTLY_OCCLUDED','SURFACE_NOT_CONTOUR','HAIR_ONLY','INFERRED_HIDDEN']
for v in ['front','045','profile','back']:
 assert Image.open(P/'annotations'/f'{v}-landmarks.png').size==(1100,1000)
assert not any(p.suffix in ['.blend','.glb','.gltf'] for p in P.rglob('*'))
print('PASS: 37 typed 2D landmarks, image bounds, 4 annotations, source hashes; no model files. Reconstruction NOT TESTED.')
