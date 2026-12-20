"""Independent projections for the zenith and the sea of clouds."""
from scene_build import *
def painting():
 tag='M_Cloudscape'
 mat=load(COMMON+'/'+tag)
 if mat:return mat
 tex=load(COMMON+'/T_Sky')
 if not tex:raise RuntimeError('Sky texture missing')
 mat=A.create_asset(tag,COMMON,u.Material,u.MaterialFactoryNew())
 put(mat,two_sided=True,shading_model=u.MaterialShadingModel.MSM_UNLIT)
 maybe(mat,is_sky=True)
 def node(cls,x,y,**args):return put(M.create_material_expression(mat,cls,x,y),**args)
 def wire(a,b,inp,out=''):
  if not M.connect_material_expressions(a,out,b,inp):raise RuntimeError('Connect '+inp)
 def rgb(x,y,r,g,b):return node(u.MaterialExpressionConstant3Vector,x,y,constant=C(r,g,b,1.))
 uv=node(u.MaterialExpressionTextureCoordinate,-1600,420,coordinate_index=2)
 blend=node(u.MaterialExpressionLinearInterpolate,-240,-230)
 for i in range(2):
  y=i*500-600
  sample=node(u.MaterialExpressionTextureSample,-1350,y,texture=tex,const_coordinate=i)
  tint=node(u.MaterialExpressionMultiply,-940,y+30)
  wire(sample,tint,'A','RGB')
  wire(rgb(-1260,y+260,*[(.69,.94,1.36),(.62,.85,1.23)][i]),tint,'B')
  if i==1:
   haze=node(u.MaterialExpressionAdd,-650,y+60)
   wire(tint,haze,'A');wire(rgb(-950,y+240,.103,.18,.315),haze,'B')
   tint=haze
  wire(tint,blend,'AB'[i])
 mask=node(u.MaterialExpressionComponentMask,-1260,420,r=True,g=False,b=False,a=False)
 wire(uv,mask,'')
 wire(mask,blend,'Alpha')
 assert M.connect_material_property(blend,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
 M.recompile_material(mat);save(mat)
 return mat
def replace_sky(visible):
 mesh=static(SRC/'SM_Cloudscape.fbx',BASE+'/01_Castle/Mesh','SM_Cloudscape')
 mat=painting()
 target=next(a for a in visible if a.get_actor_label().startswith('Sky '))
 comp=target.static_mesh_component
 comp.set_static_mesh(mesh);comp.set_material(0,mat)
 comp.set_cast_shadow(False)
 maybe(comp,visible_in_ray_tracing=False,affect_distance_field_lighting=False,affect_dynamic_indirect_lighting=False)

