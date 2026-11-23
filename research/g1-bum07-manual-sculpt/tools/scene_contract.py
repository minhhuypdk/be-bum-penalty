"""Blender-only READ-ONLY inventory. No vertex setters, save, sculpt or export calls."""
import bpy,bmesh,json,hashlib,struct,math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
CAMERAS=[f'P55_ORTHO_{a:03d}' for a in [0,45,90,180]]
def sha(data):return hashlib.sha256(data).hexdigest()
def packed(vectors):return b''.join(struct.pack('<'+'f'*len(v),*v) for v in vectors)
def val(x):
 if isinstance(x,(str,int,float,bool)) or x is None:return x
 if isinstance(x,bpy.types.ID):return {'ID':x.name,'type':x.bl_rna.identifier}
 try:return [val(v) for v in x]
 except TypeError:return str(x)
def tree(t):
 if not t:return None
 nodes=[]
 for n in sorted(t.nodes,key=lambda n:n.name):
  row={'name':n.name,'type':n.bl_idname,'inputs':{str(i)+':'+a.name:val(a.default_value) for i,a in enumerate(n.inputs) if hasattr(a,'default_value')}}
  for k in ['operation','blend_type','data_type','distribution','interpolation','noise_dimensions','normalize']:
   if hasattr(n,k):row[k]=val(getattr(n,k))
  nodes.append(row)
 return {'driver_count':len(t.animation_data.drivers) if t.animation_data else 0,'nodes':nodes,'links':sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier) for l in t.links)}
def mods(o):
 return [{k:val(getattr(m,k)) for k in ['name','type','show_viewport','show_render','levels','render_levels','subdivision_type','uv_smooth','boundary_smooth','quality','use_limit_surface'] if hasattr(m,k)} for m in o.modifiers]
def capture():
 s=bpy.context.scene;bpy.context.view_layer.update();heads=[o for o in s.objects if o.type=='MESH']
 if len(heads)!=1:raise ValueError('G1 requires exactly one head mesh; extra/hidden meshes are not ignored')
 o=heads[0]
 if o.mode!='OBJECT':raise ValueError('Save candidate in Object Mode after manual work before audit')
 m=o.data;keys=m.shape_keys
 if not keys:raise ValueError('Shape keys missing; never delete them to pass G1')
 basis=keys.key_blocks[0];coords=[list(v.co) for v in basis.data];bm=bmesh.new();bm.from_mesh(m)
 raw={'vertices':len(m.vertices),'polygons':len(m.polygons),'quads':sum(len(p.vertices)==4 for p in m.polygons),'topology_sha':sha(b''.join(struct.pack('<'+'I'*len(p.vertices),*p.vertices) for p in m.polygons)),'basis_sha':sha(packed(coords)),'UV':{u.name:sha(packed([list(a.uv) for a in u.data])) for u in m.uv_layers},'keys':[{'name':k.name,'relative':k.relative_key.name,'points':len(k.data),'sha':sha(packed([list(v.co) for v in k.data])),'value':k.value} for k in keys.key_blocks],'smooth_sha':sha(bytes(p.use_smooth for p in m.polygons)),'nonmanifold_edges':sum(not e.is_manifold for e in bm.edges),'tiny_faces':sum(f.calc_area()<1e-12 for f in bm.faces),'finite':all(math.isfinite(c) for v in m.vertices for c in v.co),'signed_volume':bm.calc_volume(signed=True)};bm.free()
 e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());em=e.to_mesh();pts=[e.matrix_world@v.co for v in em.vertices];em.calc_loop_triangles();lo=[min(p[i] for p in pts) for i in range(3)];hi=[max(p[i] for p in pts) for i in range(3)];height=hi[2]-lo[2];geom={'min':lo,'max':hi,'height_H_reference':height,'width_over_height':(hi[0]-lo[0])/height if height else None,'depth_over_height':(hi[1]-lo[1])/height if height else None,'triangles_evaluated':len(em.loop_triangles)};e.to_mesh_clear()
 cams=[]
 for n in CAMERAS:
  c=bpy.data.objects.get(n)
  if not c or c.type!='CAMERA':raise ValueError('Required camera missing: '+n)
  p=world_to_camera_view(s,c,Vector((0,0,4)));q=world_to_camera_view(s,c,Vector((0,0,5)));cams.append({'name':n,'type':c.data.type,'matrix':[list(r) for r in c.matrix_world],'scale':c.data.ortho_scale,'clip':[c.data.clip_start,c.data.clip_end],'projected_reference_1H_pixels':(q.y-p.y)*1600})
 materials=[{'slot':i,'name':mat.name if mat else None,'nodes':tree(mat.node_tree) if mat and mat.use_nodes else None,'diffuse':list(mat.diffuse_color) if mat else None} for i,mat in enumerate(m.materials)]
 lights=[{'name':l.name,'matrix':[list(x) for x in l.matrix_world],'type':l.data.type,'energy':l.data.energy,'color':list(l.data.color),'size':getattr(l.data,'size',None),'shape':getattr(l.data,'shape',None),'shadow':l.data.use_shadow,'node_shader':tree(l.data.node_tree) if l.data.use_nodes else None} for l in sorted(s.objects,key=lambda x:x.name) if l.type=='LIGHT']
 setup={'cameras':cams,'lights':lights,'world':tree(s.world.node_tree) if s.world and s.world.use_nodes else None,'head_materials':materials,'head_matrix':[list(x) for x in o.matrix_world],'modifiers':mods(o),'unit':[s.unit_settings.system,s.unit_settings.scale_length],'color_management':{k:getattr(s.view_settings,k) for k in ['view_transform','look','exposure','gamma']},'render':[s.render.engine,s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage,s.render.pixel_aspect_x,s.render.pixel_aspect_y,s.cycles.samples,s.cycles.use_denoising]}
 refs=sorted((im.name,sha(bytes(im.packed_file.data))) for im in bpy.data.images if im.packed_file)
 # Additional curves/fonts may visually replace a silhouette; report their identity.
 extras=[]
 for x in sorted(s.objects,key=lambda x:x.name):
  if x.type not in ['CURVE','FONT']:continue
  row={'name':x.name,'type':x.type,'hide_render':x.hide_render,'local_matrix':[list(v) for v in x.matrix_basis]}
  if x.type=='FONT':row.update(body=x.data.body,size=x.data.size)
  else:row.update(bevel=x.data.bevel_depth,points=[list(p.co) for sp in x.data.splines for p in sp.points])
  extras.append(row)
 setup['render_helpers']=extras
 return {'head':o.name,'source':{'author':o.asset_data.author if o.asset_data else None,'license':o.asset_data.license if o.asset_data else None},'raw':raw,'evaluated':geom,'setup':setup,'references':refs,'basis_coordinates':coords,'visible':not(o.hide_render or o.hide_viewport or o.hide_get()),'active_key_index':o.active_shape_key_index,'pin_key':o.show_only_shape_key,'armatures':sum(x.type=='ARMATURE' for x in s.objects),'actions':len(bpy.data.actions),'drivers':sum(len(x.animation_data.drivers) for x in list(bpy.data.objects)+list(bpy.data.meshes)+list(bpy.data.shape_keys)+list(bpy.data.materials)+list(bpy.data.worlds) if x.animation_data),'head_constraints':sum(len(x.constraints) for x in s.objects),'limitations':['No professional art judgment or manual-authorship proof from geometry alone.','No exhaustive self-intersection/deformation/rig/GLB/iPhone test.','5H body not measured; current file is head only.']}
def compare(before,after,epsilon_H):
 errors=[];a=before['raw'];b=after['raw']
 for k in ['vertices','polygons','topology_sha']:
  if a[k]!=b[k]:errors.append('TOPOLOGY_CHANGED:'+k)
 if a['UV']!=b['UV']:errors.append('UV_CHANGED_OR_MISSING')
 layout=lambda r:[(k['name'],k['relative'],k['points']) for k in r['keys']]
 if layout(a)!=layout(b):errors.append('KEY_LAYOUT_CHANGED_OR_MISSING')
 if any(abs(k['value'])>1e-8 for k in b['keys']):errors.append('PRESET_VALUE_NONZERO')
 if after['active_key_index']!=0 or after['pin_key']!=before['pin_key']:errors.append('ACTIVE_KEY_NOT_BASELINE_BASIS')
 if not b['finite'] or b['tiny_faces'] or b['nonmanifold_edges'] or b['signed_volume']<=0:errors.append('GEOMETRY_SANITY_FAILED')
 if not after['visible'] or after['armatures'] or after['actions'] or after['drivers'] or after['head_constraints']:errors.append('G1_SCOPE_OR_VISIBILITY_FAILED')
 if before['source']!=after['source']:errors.append('SOURCE_METADATA_CHANGED')
 if before['references']!=after['references']:errors.append('PACKED_REFERENCES_CHANGED')
 for k in before['setup']:
  if before['setup'][k]!=after['setup'][k]:errors.append('FIXED_SETUP_CHANGED:'+k)
 if a['smooth_sha']!=b['smooth_sha']:errors.append('SURFACE_SHADING_CHANGED')
 from mathutils import Matrix
 mx=Matrix(before['setup']['head_matrix']).to_3x3();deltas=[]
 if len(before['basis_coordinates'])==len(after['basis_coordinates']):deltas=[(mx@(Vector(y)-Vector(x))).length for x,y in zip(before['basis_coordinates'],after['basis_coordinates'])]
 changed=sum(d>epsilon_H for d in deltas);maximum=max(deltas,default=0)
 if not changed:errors.append('NO_REAL_BASIS_GEOMETRY_CHANGE')
 key_diffs=[k['name'] for k,j in zip(a['keys'],b['keys']) if k['sha']!=j['sha']]
 return {'technical_review_ready':not errors,'errors':errors,'changed_vertices_above_threshold':changed,'threshold_H':epsilon_H,'max_basis_delta_H':maximum,'changed_key_data':key_diffs,'before_ratios':before['evaluated'],'after_ratios':after['evaluated'],'art_result':'NOT_EVALUATED_OWNER_REVIEW_REQUIRED','authorship':'Requires human notes; coordinates cannot prove manual authorship'}
