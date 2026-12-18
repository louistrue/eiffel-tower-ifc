from geometry import *
from collections import Counter
import sys,runpy,tower
class Audit:
 def __init__(self):self.zone='';self.count=Counter();self.triangles=0;self.bad=Counter()
 def mesh(self,n,c,v,t):
  self.count[n]+=1;self.triangles+=len(t)
  edges=Counter();vol=0
  for i,j,k in t:
   a,b,d=[sub(v[x],v[0]) for x in (i,j,k)]
   norm=cross(sub(b,a),sub(d,a));vol+=sum(x*y for x,y in zip(norm,a))
   if hypot(*norm)<1e-10:self.bad[n,'degenerate']+=1
   edges[i,j]+=1;edges[j,k]+=1;edges[k,i]+=1
  if vol<=0:self.bad[n,'reversed']+=1
  if not all(edges[j,i]==n0==1 for (i,j),n0 in edges.items()):self.bad[n,'open edge']+=1
 beam=Model.beam;solid=Model.solid;rod=Model.rod;box=Model.box
for name in sys.argv[1:]:
 g=Audit()
 (getattr(tower,name.lower()) if name in ('Iron','Arches','Transport') else runpy.run_path(name.lower()+'.py')['build'])(g)
 print(name,sum(g.count.values()),g.triangles,dict(g.bad),flush=True)
 assert not g.bad, g.bad
