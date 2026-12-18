from math import *
import json,collections,unicodedata
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,k):return tuple(x*k for x in a)
def unit(a):return mul(a,1/hypot(*a))
def cross(a,b):
 x,y,z=a;u,v,w=b;return y*w-z*v,z*u-x*w,x*v-y*u
def lerp(a,b,t):return add(a,mul(sub(b,a),t))
def frame(a,b):
 u=unit(sub(b,a));v=unit(cross((0,0,1) if abs(u[2])<.99999 else (1,0,0),u));return v,cross(u,v)
def prism(n):
 t=[]
 for i in range(n):
  j=(i+1)%n;t.extend([(i,j,j+n),(i,j+n,i+n)])
 for i in range(1,n-1):t.extend([(0,i+1,i),(n,i+n,i+1+n)])
 return t
class Model:
 def __init__(s,layer):
  s.layer=layer;s.groups=collections.defaultdict(lambda:[[],[]]);s.zone=''
 def mesh(s,name,color,vertices,triangles):
  v,t=s.groups[s.zone,name,color]
  k=len(v);v.extend(vertices);t.extend((a+k,b+k,c+k) for a,b,c in triangles)
 def solid(s,n,c,a,b,uv):
  s.mesh(n,c,[add(o,d) for o in (a,b) for d in uv],prism(len(uv)))
 def box(s,name,color,center,size,angle=0):
  x,y,z=center;w,h,d=size;C=cos(angle);S=sin(angle)
  s.solid(name,color,(x,y,z-d/2),(x,y,z+d/2),[(C*i*w-S*j*h,S*i*w+C*j*h,0) for i,j in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))])
 def beam(s,name,color,p1,p2,width,depth=None):
  u,v=frame(p1,p2);u=mul(u,width/2);v=mul(v,(depth or width)/2)
  s.solid(name,color,p1,p2,[add(mul(u,i),mul(v,j)) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))])
 def rod(s,name,color,p1,p2,radius,sides=8):
  u,v=frame(p1,p2)
  s.solid(name,color,p1,p2,[add(mul(u,radius*cos(i*tau/sides)),mul(v,radius*sin(i*tau/sides))) for i in range(sides)])
 def save(s):
  with open(s.layer+'.jsonl','w') as f:
   for i,((zone,name,color),(v,t)) in enumerate(s.groups.items()):
    name=unicodedata.normalize('NFKD',zone+' '+name).encode('ascii','ignore').decode().strip()
    z=min(p[2] for p in v)
    level=max((a,b) for a,b in [(-100,'SS Machines'),(-.54,'00 Parvis'),(5.85,'01 Piles'),(50,'02 Premier'),(63,'03 Intermediaire'),(104,'04 Deuxieme'),(122,'05 Fleche'),(268,'06 Sommet'),(291,'07 Antennes')] if a<=z+.01)
    info=dict(label=level[1],z=(-8 if level[0]==-100 else max(0,level[0])),description='Assembly band, local elevation')
    v=[[round(x,5) for x in p] for p in v]
    assert all(0<=min(q) and max(q)<len(v) for q in t) and len(color)==7,(name,color)
    print(json.dumps([s.layer,s.layer+'-%05d'%i,name,color,v,t,info],separators=(',',':'),allow_nan=False),file=f)
  print(s.layer,len(s.groups),sum(len(t) for v,t in s.groups.values()),flush=True)
