"""Verify preparation dossier only. NOT a sculpt audit; no Blender/model writes."""
from pathlib import Path
import json,hashlib,ast
r=Path(__file__).resolve().parents[1];c=json.loads((r/'config.json').read_text());h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert c['stage']=='PREPARATION_ONLY_WAITING_FOR_HUMAN_SCULPT' and c['baseline_commit']=='aa3f95c7003783ab3f25f72312fcf8b6d803dbeb'
assert h(r/c['before'])==h(r/c['source_workspace'])==c['before_sha256'];assert h(r/c['working'])==c['working_initial_sha256'];assert not c['working_initial_geometry_changed'];assert not (r/c['after']).exists()
assert len({((r/f).stat().st_dev,(r/f).stat().st_ino) for f in [c['before'],c['working'],c['source_workspace']]})==3
assert not list((r/'after').glob('*.blend'));assert not list((r/'incoming').glob('*.blend'));assert not list(r.rglob('*.png'));assert not list((r/'reviews').rglob('audit.json'))
p=json.loads((r/'evidence/preparation-test/preparation-test.json').read_text());assert p['baseline_and_working_head_UV_keys_setup_identical'] and p['unchanged_copy_refused_as_sculpt']['changed_vertices_above_threshold']==0 and p['unfilled_notes_rejected'] and not p['new_render_produced'];assert p['G1_result']=='NOT_PERFORMED_WAITING_FOR_HUMAN'
n=json.loads((r/'templates/SCULPT-NOTES.template.json').read_text());assert n['manual_sculpt_confirmed'] is False and not n['artist']
for s in (r/'tools').glob('*.py'):ast.parse(s.read_text())
for name,expected in json.loads((r/'SHA256SUMS.json').read_text()).items():assert h(r/name)==expected,name
print('PREPARATION_DOSSIER_INTEGRITY_PASS;NO_G1_SCULPT_OR_AFTER_OR_ACCEPTANCE')
