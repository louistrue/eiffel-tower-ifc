from scopes import group
from geometry import *

ANGLE=radians(54+35/60+26/3600)
RUN=1/tan(ANGLE)/sqrt(2)
SEAT=1.045
SPACING=.68

def axes(x,y,k):
 # Right-handed normal section through the two bolts, plate VI figs 1, 7-16.
 a=pi/4+k*pi/2
 U=(cos(a)*sin(ANGLE),sin(a)*sin(ANGLE),cos(ANGLE))
 V=(-sin(a),cos(a),0)
 N=cross(U,V)
 def p(u,v,h):return add((x,y,6.5),add(mul(U,u),add(mul(V,v),mul(N,h))))
 return p

def bearing(g,x,y,k=0):
 with group(g,"Bearing","Inclined cast shoe"):
  p=axes(x,y,k)
  cast='#584539';steel='#81644f';face='#96785b';nut='#6b5141'
  def slab(name,c,xy,z,h):
   g.mesh(name,c,[p(u,v,w) for w in (z,h) for u,v in xy],prism(len(xy)))
  def rect(name,c,a,b,l,r,z,h):
   slab(name,c,[(a,l),(b,l),(b,r),(a,r)],z,h)
  def collar(name,c,a,z,h,ri,ro,n=20,phase=0):
   for j in range(n):
    u=phase+j*tau/n;v=u+tau/n
    slab(name,c,[(a+r*cos(t),r*sin(t)) for t,r in ((u,ri),(u,ro),(v,ro),(v,ri))],z,h)
  # Two bored anchor bosses and web between. The foot has clipped corners.
  for s in (-1,1):
   for i in range(24):
    poly=[]
    for j,out in [(i,0),(i,1),(i+1,1),(i+1,0)]:
     a=tau*j/24;dx,dy=cos(a),sin(a)
     r=.083
     if out:
      r=min((.95-SPACING)/max(dx,1e-12),SPACING/max(-dx,1e-12),
            .91/max(abs(dy),1e-12),(1.36-SPACING)/max(dx+abs(dy),1e-12))
     poly.append((s*(SPACING+r*dx),s*r*dy))
    slab('Sabot en fonte / semelle percee',cast,poly,0,.125)
  # Cast box with open jack access on the transverse side.
  for side in (-1,1):
   def wall(name,c,x0,x1,y0,y1,z,h):
    rect(name,c,*sorted([side*x0,side*x1]),*sorted([side*y0,side*y1]),z,h)
   wall('Sabot / paroi 100',cast,.3915,.4915,-.4915,.4915,.125,.865)
   wall('Jambage de lumiere du verin',cast,.298,.3915,.3915,.4915,.125,.745)
   wall('Linteau de lumiere',cast,0,.3915,.3915,.4915,.745,.865)
   wall('Jambage de lumiere du verin',cast,-.3915,-.298,.3915,.4915,.125,.745)
   wall('Linteau de lumiere',cast,-.3915,0,.3915,.4915,.745,.865)
   for i in (-1,1):
    for turn in (0,1):
     def rib(u,v,h):return p(-v,u,h) if turn else p(u,v,h)
     g.mesh('Nervure de fonte',steel,[rib(side*r,i*.31+t,h) for t in (.033*side,-.033*side)
            for r,h in ((.4915,.125),(.879,.125),(.4915,.82))],prism(3))
   for z,h,r,c,n in [(.865,.915,.554,cast,'Bord du sabot'),(.915,.965,.525,face,'Cales 50 mm'),(.965,SEAT,.568,steel,'Contre-sabot')]:
    wall(n,c,.366,r,-r,r,z,h)
    wall(n,c,-.366,.366,.366,r,z,h)
  # Projecting spigot inside the rhombic section of the chord.
  for side in (-1,1):
   for j in (-1,1):
    g.beam('Emboitement du contre-sabot',steel,p(.416*side,0,1.056),p(0,.511*j,1.056),.048,.17)
  for s in (-1,1):
   with group(g,"Anchor","Anchor set"):
    a=SPACING*s
    g.rod('Tirant ancre',cast,p(a,0,-5.49),p(a,0,1.858),.069,24)
    collar('Plaque basse de retenue',steel,a,-5.26,-5.15,.069,.365,16)
    collar('Ecrou de fond',cast,a,-5.44,-5.26,.069,.124,6)
    # Plate VI figs 13–16. Two inclined wings, continuous along the arris,
    # fold into the perforated triangular seat below the washer.
    for j in (-1,1):
     xy=[(.447,0),(.470,0),(.819,.429),(.797,.445),(.425,.015)]
     if j<0:xy.reverse()
     slab('Gousset de tirant',steel,[(s*u,j*s*v) for u,v in xy],1.063,1.985)
     for row in range(6):
      for col in range(5):
       v=.060+.077*col
       u=.463+v*sin(ANGLE)
       h=1.16+row*.120+.025*(col%2)
       g.rod('Rivet de gousset',face,p(s*(u-.009),j*s*(v+.007),h),
             p(s*(u+.026),j*s*(v-.021),h),.021,8)
    # Intersect each radial ray with the three sides of the folded seat.
    def seat(t,outer):
     dx,dy=cos(t),sin(t)
     r=min(.136/max(dx,1e-10),.225/max(abs(dy)*sin(ANGLE)-dx,1e-10)) if outer else .071
     return (s*(SPACING+r*dx),s*r*dy)
    corner=atan2(.361/sin(ANGLE),.136)
    ts=sorted([i*tau/24 for i in range(25)]+[corner,tau-corner])
    for lo,hi in zip(ts,ts[1:]):
     slab('Etrier forge 20 mm',steel,[seat(lo,0),seat(lo,1),seat(hi,1),seat(hi,0)],1.102,1.122)
    collar('Rondelle acier 100 mm',face,a,1.122,1.222,.070,.126,20)
    collar('Ecrou hexagonal',nut,a,1.222,1.448,.069,.124,6,pi/6)
    v=[];t=[]
    for j in range(385):
     theta=tau*j/24
     for r,dz in ((.069,-.006),(.076,0),(.069,.006)):
      v.append(p(a+r*cos(theta),r*sin(theta),1.46+.024*j/24+dz))
     if j:
      for i in range(3):
       u=(j-1)*3+i;w=(j-1)*3+(i+1)%3
       t.extend([(u,u+3,w+3),(u,w+3,w)])
    t.extend([(0,1,2),(1152,1154,1153)])
    g.mesh('Filetage helicoidal',face,v,t)
def caisson(g,A,B,foot=False):
 # Fabricated plate girder, four internal faces 800 mm apart
 with group(g,"Chord","Built-up chord"):
  for k in range(4):
   with group(g,"Face","Chord face"):
    def p(c,a,b):
     d=(*[(a,b),(-b,a),(-a,-b),(b,-a)][k],0)
     if foot:
      n=unit(sub(B,A))
      delta=-sum(x*y for x,y in zip(n,d))
      d=add(d,mul(n,delta*(1-dist(A,c)/dist(A,B))))
     return add(c,d)
    for n,c,x,w,y,h in [('Tole gauche 18.5','#815f48',-.2,.4,.40925,.0185),('Tole droite 18.5','#795741',.2,.4,.40925,.0185),('Couvre-joint 200 x 12','#9a7656',0,.2,.4245,.012),('Corniere L100','#946e50',.3805,.10,.4245,.012),('Corniere L100','#946e50',-.3685,.10,.4245,.012)]:
     verts=[p(C,x+i*w*.5,y+j*h) for C in (A,B) for i,j in [(-1,0),(1,0),(1,1),(-1,1)]]
     g.mesh(n,c,verts,prism(4))
    length=dist(A,B)
    # Three joints per 13.5 m axial panel, centered on the middle tie.
    joints=(1/6,.5,5/6) if length>5 else ()
    for z in joints:
     with group(g,"Splice","End splice"):
      g.mesh('Eclisse d about','#644938',[p(lerp(A,B,t),x,y) for t in (z-.26/length,z+.26/length) for x,y in ((-.434,.43),(.434,.43),(.434,.465),(-.434,.465))],prism(4))
      for off in (-.175,-.075,.075,.175):
       C=lerp(A,B,z+off/length)
       for x in (-.375,-.08,.08,.375):
        g.rod('Rivet d eclisse','#ba8d68',p(C,x,.462),p(C,x,.492),.022,8)
    for j in range(round(length/.22)):
     t=(j+.5)/round(length/.22)
     if any(abs(t-z)*length<.29 for z in joints):continue
     C=lerp(A,B,t)
     for x in (-.38,.38):
      g.rod('Rivet de rive','#ba8d68',p(C,x,.428),p(C,x,.46),.024,6)
def connection(g,A,B,E,F,offset=.135):
 # Twin clipped gusset plates in the plane of each sloping lattice face
 with group(g,"Crossing","Crossing plates"):
  C=lerp(lerp(A,F,.5),lerp(E,B,.5),.5)
  u=unit(sub(E,A));n=unit(cross(u,sub(B,A)));v=cross(n,u)
  def pt(x,y,z):return add(C,add(mul(n,z),add(mul(u,x),mul(v,y))))
  poly=[(-.49,-.27),(-.27,-.49),(.27,-.49),(.49,-.27),(.49,.27),(.27,.49),(-.27,.49),(-.49,.27)]
  for side in (-1,1):
   d=side*offset
   g.mesh('Gousset octogonal','#75503c',[pt(x,y,z) for z in (d-.016,d+.016) for x,y in poly],prism(8))
   for j in range(8):
    a=tau*j/8
    g.rod('Rivet de croisement','#a77b58',pt(.36*cos(a),.36*sin(a),d),pt(.36*cos(a),.36*sin(a),d+side*.044),.03,6)
  g.rod('Axe de croisement','#543c31',pt(0,0,-offset-.045),pt(0,0,offset+.045),.082,12)
