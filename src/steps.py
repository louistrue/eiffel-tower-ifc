from scopes import group
from tower import *
def build(g):
 g.zone='Sud / acces'
 A=(-51.10,-50.35,2.2);B=(-51.10,-54,4.35);B2=(-52.814,-54,4.35);C=(-52.814,-49.986,6.5)
 def flight(a,b,n,width=1.29):
  with group(g,"Flight","Stair flight",(n,(b[2]-a[2])/n,dist(a[:2],b[:2])/n)):
   v=unit(sub(b[:2],a[:2]));ang=atan2(v[1],v[0]);d=dist(a[:2],b[:2])/n
   for j in range(n):
    g.box('Marche',base,lerp(a,b,(j+.5)/n),(d+.03,width,.08),ang)
   for side in (-1,1):
    u=(-v[1]*side*(width/2-.045),v[0]*side*(width/2-.045),0)
    for h in (-.115,1):
     t=add(u,(0,0,h));g.beam('Limon' if h<0 else 'Main courante',dark,add(a,t),add(b,t),.17 if h<0 else .056)
    for j in range(5):
     q=add(u,lerp(a,b,j/4));g.beam('Barreau',base,add(q,(0,0,-.13)),add(q,(0,0,1)),.055)
 flight(A,B,12);flight(B2,C,13)
 g.box('Palier bas',dark,(-51.96,-54.42,4.27),(3.15,1.35,.16))
 g.zone='Escalier technique'
 for j in range(60):
  z=115.73+(276.13-115.73)*j/60;h=(276.13-115.73)/60
  t=(-1)**j;x=3.68+t*.56
  flight((x,-t*1.94,z),(x,t*1.94,z+h),17 if j<31 else 16,1.08)
  if j==59:continue  # The observation floor is the last landing.
  g.box('Palier technique',base,(3.68,t*2.39,z+h-.085),(2.26,1.05,.17))
  g.beam('Console de palier',dark,(2.32,t*2.26,z+h-.15),(4.81,t*2.26,z+h-.15),.16)
  for edge in (2.6,4.77):g.beam('Garde-corps',base,(edge,t*2.85,z+h),(edge,t*2.85,z+h+1),.05)
  g.beam('Lisse',base,(2.6,t*2.85,z+h+1),(4.77,t*2.85,z+h+1),.057)
