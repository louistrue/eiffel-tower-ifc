import numpy as np,os,re,struct
import sqlite3,moderngl as gl,sys
from PIL import Image
ctx=gl.create_standalone_context(backend='egl')
def perspective(c,eye,fov,aspect):
 forward=-unit(eye);side=unit(np.cross(forward,[0,0,1]));up=np.cross(side,forward)
 rot=np.eye(4);rot[:3,:3]=[side,up,-forward];rot[:3,3]=-rot[:3,:3]@c
 t=1/np.tan(np.radians(fov)*.5);mat=np.array([[t,0,0,0],[0,t*aspect,0,0],[0,0,-1.0001,-.24],[0,0,-1,0]])
 return (mat@rot).T.astype('f4').tobytes()

def unit(x):return x/np.linalg.norm(x)
sun=unit(np.array([.54,-.83,.83]))
def camera(c,view,width,aspect):
 look=unit(np.array(view));right=unit(np.cross(look,[0,0,1]));up=unit(np.cross(right,look))
 m=np.eye(4);m[:3,:3]=np.array([right*2/width,up*2*aspect/width,look/520]);m[:3,3]=-m[:3,:3]@c
 return m.T.astype('f4').tobytes()
prog=ctx.program(vertex_shader="""#version 330
in vec3 pos;in vec3 color;out vec3 p;out vec3 col;uniform mat4 mvp;
void main(){p=pos;col=color;gl_Position=mvp*vec4(pos,1.);}
""",fragment_shader="""#version 330
in vec3 p;in vec3 col;out vec4 frag;uniform mat4 light;uniform sampler2DShadow shadowMap;
uniform vec3 sun;uniform vec3 eye;uniform vec3 ctr;uniform float scale;uniform bool glazing;uniform float bias;
void main(){
 vec3 n=normalize(cross(dFdx(p),dFdy(p)));
 float ds=dot(n,sun);
 vec3 q=(light*vec4(p+n*bias,1.)).xyz*.5+.5;
 float sh=0.;
 for (int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
 sh+=texture(shadowMap,vec3(q.xy+vec2(i,j)/4096.,q.z-bias/440.))/9.;
 vec3 ambient=vec3(.62,.675,.735)+.165*n.z;
 vec3 diffuse=vec3(.68,.56,.456)*max(ds,0.)*sh;
 vec3 rgb=col*(ambient+diffuse);
 float glass=step(col.r+.04,col.b);
 rgb+=glass*vec3(.085,.115,.15)*(.32+.68*max(0.,n.z+0.6))*smoothstep(0.,220.,p.z);
 rgb*=.96+.04*smoothstep(0.,48.,p.z);
 if(false)rgb=vec3(.182,.342,.401)*(.89+.11*sh + .038*sin(1.7*p.x+3.*p.y+sin(p.x*3.))+ .05*sin(6.*p.x+11.*p.y+sin(p.y*4.)));
 float haze=clamp(.025-dot(p-ctr,eye)/scale*.071,0.,.39);
 if(glazing)rgb=vec3(.44,.6,.68)+.16*(p.z-29.)/3.;
 frag=vec4(mix(rgb,vec3(.79,.85,.884),haze),glazing?.32:1.);
}""")
depth=ctx.program(vertex_shader="""#version 330
in vec3 pos;uniform mat4 light;void main(){gl_Position=light*vec4(pos,1.);}
""",fragment_shader="""#version 330
void main(){}
""")
ctx.enable(gl.DEPTH_TEST)
def render(name,center,eye,width,aspect=1.6,res=2400,fov=0,include=[],exclude=[]):
 print(name,flush=True)
 x,y,z=center;r=width*1.28+420 if name not in ("Spire","Crown") else 2650
 data=[];idx=[];panes=[];count=0
 if fov:r=float(os.getenv("VIEW_RADIUS","240"))
 for layer,v,t,rgb in parts:
  if layer in exclude or include and layer not in include:continue
  if (name=='Premier' and v[:,2].min()>80) or (name=='Second' and v[:,2].max()<85):continue
  data.append(np.column_stack([v,np.broadcast_to(rgb,v.shape)]));(panes if name in ('Cabine','Portes') and np.allclose(rgb,[110/255,135/255,144/255]) else idx).append(np.asarray(t,dtype='i4')+count);count+=len(v)
 vb=ctx.buffer(np.concatenate(data));ib=ctx.buffer(np.concatenate(idx+panes));opaque=sum(t.size for t in idx);del data,idx
 shadow=ctx.depth_texture((4096,4096));shadow.repeat_x=shadow.repeat_y=False
 fb=ctx.framebuffer(depth_attachment=shadow);fb.use();fb.clear(depth=1)
 light=camera(center,-sun,(width*1.52+12),1)
 depth['light'].write(light);dv=ctx.vertex_array(depth,[(vb,'3f 12x','pos')],ib);dv.render(vertices=opaque)
 w=res;h=round(w/aspect);out=ctx.simple_framebuffer((w,h),components=4);out.use();out.clear(.795,.858,.89,1,depth=1)
 prog['mvp'].write(perspective(center,eye,fov,aspect) if fov else camera(center,-unit(eye),width,aspect));prog['light'].write(light)
 prog['eye'].value=tuple(unit(eye));prog['sun'].value=tuple(sun);prog['ctr'].value=center;prog['scale'].value=width;prog['bias'].value=((width*1.52+12))/4096*1.15
 shadow.use(0);prog['shadowMap'].value=0
 vao=ctx.vertex_array(prog,[(vb,'3f 3f','pos','color')],ib);prog['glazing']=False;vao.render(vertices=opaque)
 if panes:
  ctx.enable(gl.BLEND|gl.CULL_FACE);ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  prog['glazing']=True;vao.render(first=opaque,vertices=sum(t.size for t in panes))
  ctx.disable(gl.BLEND|gl.CULL_FACE)
 img=Image.frombytes('RGB',(w,h),out.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 if fov:
  from lighting import daylight
  img=daylight(out,w,h,fov,img)
 img.thumbnail((2450,3300));img.save(name+'.png');img.thumbnail((960,750));img.save(name+'-review.png')
 for obj in (dv,vao,vb,ib,out,fb,shadow):obj.release()
parts=[]
names={}
for l in open('Eiffel.ifc'):
 if '=IFCMEMBER(' in l or '=IFCBUILDINGELEMENTPROXY(' in l:
  names[int(l.split('=')[0][1:])]=l.split("',$,'")[-1].split("'")[0]
with open('decoded.bin','rb') as f:
 while buf:=f.read(28):
  n,m,i,r,g,b,a=struct.unpack('IIIffff',buf)
  p=np.frombuffer(f.read(n*4),'f4').reshape(-1,3)
  t=np.frombuffer(f.read(m*4),'i4').reshape(-1,3)
  v=p[:,[0,2,1]].copy();v[:,1]*=-1
  parts.append((names[i],v,t,np.array([r,g,b],'f4')))
print(set(names.values()))
render('Elevation',(0,0,162),(0,-1,.015),204,.56,2100)
render('Paris',(0,0,142),(.47,-1,.255),260,.68,2550)
render('Parvis',(0,-68,1.7),(-.18,-1,-.38),130,1.54,2200,82)
render('Couronne',(0,0,281),(.55,-1,.47),41,1.38,2700)
render('Springing',(32,-47,21),(.24,-1,.03),47,1.25,1700,include=['Iron','Arches','Site','Fasteners'])
render('Arc',(0,-42,42),(.24,-1,-.1),41,1.59,2700)
render('Premier',(0,0,58),(.44,-1,1.1),118,1.45,2600,include=['Decks','Cornice'])
render('Second',(0,0,118),(.64,-1,.65),64,1.32,2550,include=['Decks','Cornice'])
render('Machines',(61.3,-61.3,-4.35),(.29,1,.99),39,1.8,2700,include=['Hydraulics'])
render('Mouflage',(53.4,-53.4,-4.15),(.45,.85,1.6),14,1.49,2450,include=['Hydraulics'])
render('Sabot',(57.9,-57.9,7),(.9,-.37,.52),6.1,1.33,2550,include=['Iron','Site','Fasteners'])
render('Cabine',(-43.0,43.0,28.81),(-.29,.95,.21),11.5,1.3,2450,include=['Transport','Drives'])
render('Renvoi',(15.85,-15.85,112),(-.78,-.4,.52),9,1.45,2450,include=['Drives','Transport'])

render('Portes',(-43.46,43.46,28.05),(-.88,-.52,.09),4.75,1.46,2100,include=['Transport','Drives'])
