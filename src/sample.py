from geometry import *
import tower,hydraulics,drives,fasteners,steps,cornice
class Probe:
 def __init__(self):self.zone='';self.n=0;self.c=collections.Counter();self.endpoints=[]
 def beam(self,name,c,a,b,w,d=None):
  assert dist(a,b)>1e-5 and min(w,d or w)>0,(self.zone,name,a,b,w,d)
  self.n+=1;self.c[name]+=1
  if name=='Cable' and a[2]==6.5:self.endpoints.append(a)
 rod=beam
 def box(self,name,c,a,s,angle=0):
  assert min(s)>0,(self.zone,name,s)
  self.n+=1;self.c[name]+=1
 def mesh(self,name,c,v,t):
  self.n+=1;self.c[name]+=1
  if name.startswith('Câble acier'):
   self.endpoints.append(tuple(sum(q[i] for q in v[-8:])/8 for i in range(3)))
a=Probe();b=Probe()
tower.transport(a);hydraulics.build(b)
for x,y,z in b.endpoints:assert min(dist((y,-x,z),p) for p in a.endpoints)<1e-5
print('matched',len(b.endpoints),'stairs',a.c['Marche'])
for fn in (tower.iron,tower.arches,drives.build,fasteners.build,steps.build,cornice.build):
 g=Probe();fn(g);print(fn.__module__,fn.__name__,g.n,g.c.most_common(3))
class Connections(Probe):
 def __init__(self):
  super().__init__();self.rods=collections.defaultdict(list)
 def beam(self,n,c,a,b,w,d=None):
  super().beam(n,c,a,b,w,d);self.rods[n].append((a,b))
 rod=beam
g=Connections();drives.build(g);t=Connections();tower.transport(t)
from collections import Counter
def ends(lines):
 return Counter(tuple(round(x,5) for x in v) for line in lines for v in line)
def leaves(lines,count):
 degrees=ends(lines)
 assert set(degrees.values())=={1,2}
 tips=[p for p,n in degrees.items() if n==1]
 assert len(tips)==count
 return tips
q=leaves(t.rods['Cable']+sum((g.rods[n] for n in ['Cable moteur','Cable en gorge','Cable porteur','Douille de cable']),[]),36)
assert sum(p[2]==6.5 for p in q)==18
q=leaves(g.rods['Cables de traction']+g.rods['Cables en gorge'],24)
assert max(p[2] for p in q)<276.13<min(min(x[2],y[2]) for x,y in g.rods['Cables en gorge'])
assert all(b[2]>276.13 for a,b in t.rods['Guide vertical'])
leaves(g.rods['Suspente']+g.rods['Mouflage'],12)
print('End counts and degree checks passed for 18 inclined, 12 summit, 6 service cable runs')
