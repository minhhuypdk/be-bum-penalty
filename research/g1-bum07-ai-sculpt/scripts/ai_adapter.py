"""G1-AI audit adapter. Reuses read-only structural checks, never edits manual dossier."""
from pathlib import Path
import sys,json,copy
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'g1-bum07-manual-sculpt/tools'))
from scene_contract import capture,compare
PROVENANCE='AI_ASSISTED_BLENDER_GEOMETRY_EDIT'
def compare_ai(before,after,provenance):
 if provenance.get('method')!=PROVENANCE:raise ValueError('Exact AI provenance required, no fake human attestation')
 if provenance.get('manual_human_sculpt_claimed') is not False:raise ValueError('Do not claim human sculpt')
 if provenance.get('round') not in [1,2]:raise ValueError('Maximum two geometry rounds')
 # Only the clearly whitelisted title text may differ; never normalize geometry,
 # cameras, materials, H ruler, fonts, lighting or other helper data.
 b=copy.deepcopy(before);a=copy.deepcopy(after);label_changes=[]
 for x,y in zip(b['setup']['render_helpers'],a['setup']['render_helpers']):
  if x['name']==y['name']=='HEAD_ONLY_LABEL' and y.get('body') in ['G1-AI R1 / NOT APPROVED','G1-AI R2 / NOT APPROVED']:
   label_changes.append({'object':y['name'],'before':x['body'],'after':y['body']});y['body']=x['body']
 r=compare(b,a,1e-5)
 r['presentation_label_changes']=label_changes
 r['authorship']=PROVENANCE+'; script/controls disclosed, not human/manual sculpt'
 r['art_result']='NOT_AUTOMATICALLY_APPROVED_OWNER_REVIEW_REQUIRED'
 r['provenance']=provenance
 return r
