"""Local construction checks on emitted geometry, before IFC grouping."""
from geometry import *
import shoes,summit,tower
class Collect:
 def __init__(self):
  self.lines=collections.defaultdict(list)
  self.meshes=collections.defaultdict(list)
 def beam(self,name,c,a,b,w,d=None):
  assert dist(a,b)>1e-5,(name,a,b)
  self.lines[name].append((a,b))
 rod=beam
 def mesh(self,name,c,v,t):
  self.meshes[name].append(v)
 def box(self,name,c,q,size,angle=0):
  if name=='Socle de retombee':self.meshes[name].append(add(q,(0,0,size[2]/2)))

def line_distance(x,a,b):
 v=sub(b,a)
 t=max(0,min(1,sum(i*j for i,j in zip(v,sub(x,a)))/dist(a,b)**2))
 return dist(x,lerp(a,b,t))

def check():
 g=Collect()
 summit._support(g,summit._outline(8,1.52))
 braces=g.lines['Summit cross brace']
 posts=g.lines['Summit shaft chord']
 assert len(braces)==96 and len(posts)==16
 for a,b in posts:
  assert abs(a[2]-tower.Z[-1])<1e-7 and abs(b[2]-275.58)<1e-7
  assert abs(max(map(abs,a[:2]))-tower.outer(tower.Z[-1]))<1e-7
 for name,support,tol in [('Summit cross brace',posts,.046),
     ('Bracket web diagonal',g.lines['Bracket web heel']+g.lines['Bracket web edge'],1e-6),
     ('Cantilever double lattice',g.lines['Gallery flange'],.192)]:
  for line in g.lines[name]:
   for x in line:
    assert min(line_distance(x,*q) for q in support)<tol,(name,x)
 print('Summit brace ends on posts, web edges, heels or flanges:',sum(2*len(g.lines[n]) for n in ('Summit cross brace','Bracket web diagonal','Cantilever double lattice')))
 g=Collect()
 shoes.bearing(g,57.9,57.9)
 for a,b in g.lines['Tirant ancre']:
  assert abs(degrees(asin(unit(sub(b,a))[2]))-(54+35/60+26/3600))<1e-8
  assert a[2]>0 and b[2]>6.5
 for k in range(4):
  for x in (44.9,57.9):
   for y in (44.9,57.9):
    p=shoes.axes(*tower.rot(x,y,0,k)[:2],k)
    z=tower.Z[1]
    expected=tower.rot(*[tower.outer(z) if a==57.9 else tower.inner(z) for a in (x,y)],z,k)
    assert line_distance(p(0,0,shoes.SEAT),p(0,0,0),expected)<1.e-8
 print('All 16 seat axes aligned to first-panel chord axes')
 g=Collect()
 tower.arches(g)
 returns=g.lines['Retombee circulaire']
 seats=g.meshes['Socle de retombee'][3::4]
 assert len(returns)==256 and len(seats)==16
 for i,q in enumerate(seats):
  arc=returns[i*16:i*16+16]
  assert dist(arc[-1][1],q)<1e-7
  assert all(dist(a[1],b[0])<1e-7 for a,b in zip(arc,arc[1:]))
  assert any(dist(arc[0][0],x)<1e-7 for pair in g.lines['Membrure cintree'] for x in pair)
 for name in ('Entretoise de naissance','Attache de la membrure sur arbaletrier'):
  assert len(g.lines[name])==48
  for a,b in g.lines[name]:
   z=b[2];x,y=sorted(map(abs,b[:2]))
   assert abs(x-tower.inner(z))<1.e-7
   assert min(abs(y-f(z)) for f in (tower.inner,tower.outer))<1.e-7
 print('16 arch returns continuous to their seats and 96 ties on chord axes')
if __name__=='__main__':check()
