from scopes import group
from geometry import *
from lattice import box_lattice,base_girder
from shoes import caisson,connection,RUN,SEAT,axes
# station elevations relative to the plaza and interpolated half distances between chord lines
Z=[6.5,17.5,28.5,39.5,50.5,57.63,68.63,79.63,90.63,100.83,110.83,115.73,127.03,137.73,148.33,158.83,169.33,179.33,189.33,198.933,208.019,216.615,224.748,232.443,239.723,246.611,253.128,259.293,264.473,268.373]
W=[51.4-RUN*(z-6.5) for z in Z[:5]]+[26.84,23.95,21.60,19.64,18.07,16.81,16.2,14.303,12.88,11.786,10.79,9.999,9.245,8.696,8.227,7.784,7.365,6.969,6.594,6.239,5.903,5.585,5.284,5.05,5.05]
D=[13,13,13,13,13,12.75,11.75,10.65,9.75,9.10,8.05,7,5.3,3.85,2.6,1.7,1,.45]+[0]*12
def interp(z,L):
 for j,b in enumerate(Z[1:]):
  if z<=b:return L[j]+(L[j+1]-L[j])*(z-Z[j])/(b-Z[j])
 return L[-1]
# Track centreline in plan. Keep both hydraulic interfaces fixed and inset the head station to clear the outer belt.
TRACK=[w+d/sqrt(2) for w,d in zip(W,[0]+[1.18]*7+[1,.51,-.46,-1.16]+[0]*18)]
def running(z):return interp(max(6.5,z),TRACK)
def outer(z):return interp(z,W)+interp(z,D)*.5
def inner(z):return interp(z,W)-interp(z,D)*.5
def rot(x,y,z,k):return [(x,y,z),(-y,x,z),(-x,-y,z),(y,-x,z)][k%4]
dark='#523c31';edge='#a07b5c';base='#795741';gold='#bb9062'
def web(g,a,b,w,n='Treillis',color=base,steps=12):
 u,v=frame(a,b)
 # Twin flanges and Warren lacing
 for side in (-1,1):
  d=mul(u,side*w*.41);g.beam(n,color,add(a,d),add(b,d),w*.18,w*.59)
 last=add(a,mul(u,-w*.41))
 for j in range(1,steps+1):
  p=add(lerp(a,b,j/steps),mul(u,(-1)**(j+1)*w*.41))
  g.beam(n,edge,last,p,w*.125,w*.18);last=p
def grid(g,p,n,h,width,th,clr,shared=False):
 for i in range(n):
  for j in range(h):
   for a in (0,1):g.beam('Croisillons',clr,p((i+a)/n,j/h),p((i+1-a)/n,(j+1)/h),th,width)
  if i or not shared:g.beam('Montants',clr,p(i/n,0),p(i/n,1),width,width)
 g.beam('Montants',clr,p(1,0),p(1,1),width,width)
def iron(g):
 for k in range(4):
  for j,(a,b) in enumerate(zip(Z,Z[1:])):
   g.zone='P%d / %02d'%(k+1,j+1)
   color=base if j<5 else '#84634c' if j<11 else '#927259'
   w=1.22 if j<5 else .9 if j<11 else .76 if j<16 else .56
   def post(i,z):
    o=outer(z);r=inner(z);return rot(*[(o,o),(r,o),(r,r),(o,r)][i%4],z,k)
   for i in range(4 if j<11 else 1):
    A,B=post(i,a),post(i,b)
    if j<4:
     if j==0:A=axes(*A[:2],k)(0,0,SEAT)
     caisson(g,A,B,j==0)
    else:
     g.beam('Arbaletrier',color,A,B,w,w)
     for s in (-1,1):
      d=mul(frame(A,B)[0],w*.49*s)
      g.beam('Corniere',edge,add(A,d),add(B,d),.09,1.08*w)
     g.beam('Eclisse',dark,A,lerp(A,B,.045),1.14*w,1.14*w)
    if j<11:
     E,F=post(i+1,a),post(i+1,b)
     if j==0:E=axes(*E[:2],k)(0,0,SEAT)
     if j<4:
      face=unit(cross(sub(E,A),sub(B,A)))
      def interrupted(name,x,y):
       delta=.39/dist(x,y)
       for start,end in ((0,.5-delta),(.5+delta,1)):
        box_lattice(g,name,color,lerp(x,y,start),lerp(x,y,end),face)
      if j:
       interrupted('Entretoise principale',A,E)
      else:
       A,E=base_girder(g,lerp(A,B,.085),B,lerp(E,F,.085),F,face,3.387 if i in (0,3) else 2.,color)
      box_lattice(g,'Lien longitudinal',color,lerp(A,E,.5),lerp(B,F,.5),face)
      box_lattice(g,'Diagonale continue',color,A,F,face)
      interrupted('Diagonale interrompue',E,B)
      interrupted('Entretoise mediane',lerp(A,B,.5),lerp(E,F,.5))
      connection(g,A,B,E,F,.39)
     else:
      g.beam('Entretoise',color,A,E,.34,.37)
      if j in (4,10):continue
      web(g,A,F,.53,steps=20,color=color);web(g,E,B,.53,steps=20,color=color)
      connection(g,A,B,E,F)
   def pt(t,z):return rot((t*2-1)*outer(z),outer(z),z,k)
   if j==28:
    # Plate XIV, lower belt of panel 29. The posts finish at the
    # nodes shared with the twelve smaller panels above.
    for m in range(1,4):
     g.beam('Montant de ceinture',color,pt(m/4,a),pt(m/4,b),.27)
    for z in (a,b):
     g.beam('Caisson de ceinture',color,pt(0,z),pt(1,z),.46,.6)
    # Four independent fields of crossed bars, clipped to the posts.
    for bay in range(4):
     for sign in (-1,1):
      def belt(u,h):
       z=a+(b-a)*h
       return rot(((bay+u)*.5-1)*outer(z),outer(z)+.063*sign,z,k)
      for start in (-.75,-.25,.25,.75):
       lo=max(0,start);hi=min(1,start+1)
       g.beam('Treillis de couronnement',edge,belt(lo if sign>0 else 1-lo,lo-start),
              belt(hi if sign>0 else 1-hi,hi-start),.089,.112)
   elif j>=11:
    def m(z):return inner(115.73)*max(0,(179.33-z)/(179.33-115.73))
    for side in (-1,1):
     def q(z):return rot(side*m(z),outer(z),z,k)
     def r(z):return rot(side*outer(z),outer(z),z,k)
     if j<17 or side==1:g.beam('Ame centrale',color,q(a),q(b),.49,.49)
     web(g,r(a),q(b),.39,'Diagonales hautes',color,13)
     web(g,q(a),r(b),.39,'Diagonales hautes',color,13)
    if j<17:
     for side in (-1,1):
      g.beam('Croix centrale',color,rot(side*m(a),outer(a),a,k),rot(-side*m(b),outer(b),b,k),.26)
    for z in (a,a+.63):g.beam('Ceinture',color,pt(0,z),pt(1,z),.27,.18)
    for t in range(26):
     g.beam('Dentelle de ceinture',color,pt(t/26,a+.63*(t%2)),pt((t+1)/26,a+.63*(1-t%2)),.105)
   if j in (4,9,10):
    za,zb=(43.5,51.03) if j==4 else (99,102.5) if j==9 else (102.5,110.83)
    for d in (0,1):
     def p(t,f):
      z=za+f*(zb-za);return rot((2*t-1)*inner(z),[outer,inner][d](z),z,k)
     for f in ((1,) if j==10 else (0,1)):g.beam('Poutre de rive',color,p(0,f),p(1,f),.55,.49)
     grid(g,p,{4:12,9:14,10:5}[j],1,.32,.24,color,d==1)
   if j in (4,10):
    z=za=50.5 if j==4 else 110.83;zb=56.9 if j==4 else 115
    L=35.0 if j==4 else 20.10
    for side in [L,L-(15.8 if j==4 else 9.25)]:
     for t in (z,zb-.3):g.beam('Longeron de plancher',dark,rot(-side,side,t,k),rot(side,side,t,k),.74,.6)
     grid(g,lambda x,f:rot((2*x-1)*side,side,z+(zb-z)*f,k),18 if j==4 else 12,1,.35,.29,color,True)
    for side in (1,):
     for q in (outer,inner):
      at=rot(side*q(z),q(z),z,k)
      target=L if q==outer else L-(15.8 if j==4 else 9.25)
      g.beam('Gousset de rive',base,at,rot(side*target,target,z,k),.42)
def arches(g):
 # Plate VII, fig. 1 is a developed face. Circular arcs in that plane
 # project to ellipses in elevation. The return has its own masonry seat.
 scale=hypot(1,RUN)
 z0=6.5
 ri,ro=38.30,40.53
 angle=atan(scale/RUN)
 n=40;dt=2*angle/n
 for k in range(4):
  for d in (0,1):
   g.zone='Arc %d %s'%(k+1,'intrados' if d else 'facade')
   def loc(x,z):return rot(x,(44.9 if d else 57.9)-RUN*(z-z0),z,k)
   def p(t,r):return loc(r*sin(t),z0+r*cos(t)/scale)
   def tie(t,r):
    z=z0+r*cos(t)/scale
    return rot(r*sin(t),inner(z),z,k)
   for i in range(n):
    a=-angle+i*dt;b=a+dt
    for r,w in [(ri,.38),(ri+.30,.12),(ro-.27,.10),(ro,.32)]:
     for j in range(2):g.beam('Membrure cintree',base,p(a+dt*j/2,r),p(a+dt*(j+1)/2,r),w*1.5,w)
    if i==0:g.beam('Rayon',edge,p(a,ri),p(a,ro),.16,.18)
    g.beam('Rayon',edge,p(b,ri),p(b,ro),.16,.18)
    def fan(x,y):return p(a+dt*(.5+x),ri+.19+y)
    for s in (-1,1):
     pts=[fan(s*.03,0),fan(s*.07,.61),fan(s*.18,1.14),fan(s*.32,1.46),fan(s*.5,1.59)]
     for u,v in zip(pts,pts[1:]):g.beam('Palmettes',edge,u,v,.085)
     for high in (0,1):
      start=fan(s*(.18 if high else .07),1.14 if high else .61)
      for j in range(12):
       t=j*.53;r=.30-.018*j
       q=fan(s*(.25+.43*r*sin(t)),(1.38 if high else .42)+(-1 if high else 1)*r*cos(t))
       g.beam('Volute',edge,start,q,.058);start=q
    g.beam('Tige',gold,fan(0,-.04),fan(0,1.88),.095)
    if not d:
     if i==0:g.beam('Liaison transversale',dark,p(a,ri),tie(a,ri),.28,.32)
     g.beam('Liaison transversale',dark,p(b,ri),tie(b,ri),.28,.32)
     g.beam('Liaison diagonale',base,p(a,ri),tie(b,ri),.16)
   for sign in (-1,1):
    # Tangent continuation of the inner flange at the foot of the ornament.
    def lower(t):
     r=44.526
     x=ri*sin(angle)+r*(sin(t)-sin(angle))
     z=z0+(ri*cos(angle)+r*(cos(t)-cos(angle)))/scale
     return loc(sign*x,z)
    for j in range(16):
     t=angle+(pi/2-angle)*j/16
     g.beam('Retombee circulaire',base,lower(t),lower(t+(pi/2-angle)/16),.49,.36)
    foot=lower(pi/2)
    for lo,hi,w,c in [(0,.34,1.68,'#a7947d'),(.34,foot[2]-.46,1.26,'#bfae96'),(foot[2]-.46,foot[2]-.14,1.55,'#c6b6a0'),(foot[2]-.14,foot[2],1.08,dark)]:
     g.box('Socle de retombee',c,(*foot[:2],(lo+hi)/2),(w,w,hi-lo))
    for j in range(3):
     t=angle+(pi/2-angle)*j/4;A=lower(t);z=A[2]
     B=loc(sign*inner(z),z)
     g.beam('Entretoise de naissance',base,A,B,.22)
     if j:g.beam('Treillis de naissance',edge,A,prev,.15)
     prev=B
    for j in range(3):
     t=angle-j*dt
     A=p(sign*t,ro);B=loc(sign*inner(A[2]),A[2])
     g.beam('Attache de la membrure sur arbaletrier',base,A,B,.38,.35)
    # Spandrel posts run radially to the belt or to the inclined chord.
    heads=[]
    for j in range(2,19,2):
     t=j*dt
     limit=min((43.5-z0)*scale/cos(t),inner(z0)/(sin(t)+RUN*cos(t)/scale))
     if limit<=ro+.04:continue
     a=p(sign*t,ro);b=p(sign*t,limit)
     g.beam('Tympan',base,a,b,.25,.27)
     heads.append((a,b,limit-ro))
    for (a,b,h),(c,e,l) in zip(heads,heads[1:]):
     depth=min(1.32,.68*h,.68*l)
     start=lerp(b,a,depth/h)
     for j in range(1,13):
      t=j*pi/12
      q=lerp(lerp(b,a,depth*(1-sin(t))/h),lerp(e,c,depth*(1-sin(t))/l),.5-.5*cos(t))
      g.beam('Arcatures',base,start,q,.21,.19);start=q
def transport(g):
 for k in range(4):
  g.zone='Pile %d'%(k+1)
  def p(z,u=0,v=0):
   c=running(z) if k!=2 else interp(z,W);return rot(c+.7071*(u-v),c+.7071*(u+v),z,k)
  if k!=2:
   for j in range(11):
    a,b=Z[j:j+2]
    for v in (-1.35,1.35):
     rail=copysign(1.78,v)
     g.beam('Rail incline',dark,p(a,0,rail),p(b,0,rail),.32,.42)
     g.beam('Guide',edge,p(a,.22,rail),p(b,.22,rail),.12)
     for q in (v,v*1.25/1.35,v*1.45/1.35):g.rod('Cable',dark,p(a,-.45,q),p(b,-.45,q),.014,8) if j<10 else None
    for i in range(8):
     z=a+(b-a)*i/8
     g.beam('Traverse',base,p(z,0,-1.93),p(z,0,1.93),.14)
    # Dropped crosshead leaves two independent paths for the moving forks.
    half=D[j]*.707-(.65 if j else 2.45)
    g.beam('Support rails',dark,p(a,-2.90,-2.57),p(a,-2.90,2.57),.29)
    g.beam('Support rails',dark,p(a,-2.90,0),p(a,0,0),.26)
    for sign in (-1,1):
     h=-.345 if j in (0,5) else 0
     g.beam('Support rails',dark,p(a,-2.90,sign*2.57),add(p(a,.26,sign*2.57),(0,0,h)),.29)
     g.beam('Support rails',dark,add(p(a,.26,sign*2.57),(0,0,h)),add(p(a,.26,sign*half),(0,0,h)),.37)
   z=[82,27,0,47][k];angle=pi/4+k*pi/2
   from cars import cabin
   cabin(g,p,z,angle,'#ae2425' if k==0 else '#e79b20')
   if k==0:
    for v in (-1.45,-1.35,-1.25,1.25,1.35,1.45):
     g.rod('Cable de lest',dark,p(6.5,-.45,v),p(3.66,-.45,v),.014)
     g.rod('Terminaison',edge,p(3.66,-.45,v),p(3.32,-.45,v),.057)
    for j in range(14):
     g.box('Contrepoids nord',dark,p(3.38-.18*j,-.45),(1.14,3.25,.18),angle)
    for v in (-1.72,1.72):
     g.beam('Glissiere',edge,p(.5,-.45,v),p(6.5,-.45,v),.21)
  else:
   for a,b,count in [(6.5,57.63,15),(57.63,115.73,18)]:
    for i in range(count):
     za=a+(b-a)*i/count;zb=a+(b-a)*(i+1)/count
     s=(-1)**(i+(a>7));A=p(za,0,-2*s);B=p(zb,0,2*s)
     if i or a<7:g.box('Palier',base,add(A,(0,0,-.08)),(2.6,1.36,.16),pi/4+k*pi/2)
     if i==count-1:
      g.box('Palier haut',base,add(B,(0,0,-.08)),(2.6,1.36,.16),pi/4+k*pi/2)
      end=interp(zb,D)*.707
      g.box('Debarque',base,add(p(zb,-end*.5,2*s),(0,0,-.09)),(end+.35,1.36,.18),pi/4+k*pi/2)
     nt=(19 if i<10 else 20) if count==15 else (20 if i<5 else 19)
     with group(g,"Flight","South flight",(nt,(zb-za)/nt,4/nt)):
      for j in range(nt):
       c=lerp(A,B,(j+.5)/nt)
       g.box('Marche',edge,c,(1.56,.31,.085),pi/4+k*pi/2)
      for d in (-.77,.77):
       for h in (-.11,1):
        g.beam('Limon' if h<0 else 'Main courante',dark,add(p(za,d,-2*s),(0,0,h)),add(p(zb,d,2*s),(0,0,h)),.16 if h<0 else .055)
       for j in range(int(i!=0 or a>7),5):
        c=lerp(p(za,d,-2*s),p(zb,d,2*s),j/4);g.beam('Balustre',dark,add(c,(0,0,-.12)),add(c,(0,0,1)),.05)
 g.zone='Duplex'
 for x in (-2.32,0,2.32):
  for y in (-2.26,2.26):
   g.beam('Guide vertical',dark,(x,y,115.73),(x,y,278.55),.23)
   
 for i in range(43):
  z=115.73+i*3.8
  for k in range(4):
   g.beam('Cadre',dark,rot(-2.32,2.26,z,k),rot(2.32,2.26,z,k),.18)
   if i>1 and i<41:g.beam('Contreventement',base,rot(-2.32,2.26,z,k),rot(2.32,2.26,min(z+3.8,278.55),k),.1)
 for z in Z[12:-1]:
  for k in range(4):
   x,y,_=rot(2.32,2.26,z,k)
   a=(copysign(2.32,x),copysign(2.26,y),z)
   b=rot(outer(z),outer(z),z,k)
   if x>0:
    # Pass outside the return landing before turning towards the corner post.
    c=(2.32,copysign(3.18,y),z)
    g.beam('Ancrage',dark,a,c,.22)
    a=c
   g.beam('Ancrage',dark,a,b,.22)
 for x,z in [(-1.15,154),(1.15,233)]:
  for h in (0,2.55):
   g.box('Ascenseur', '#454c4f',(x,0,z+h),(2.05,3.65,2.4))
   for t in (-1,1):g.box('Bandeau','#ba5a2a',(x,0,z+h+t),(2.11,3.71,.45))
if __name__=='__main__':
 import sys,runpy
 for layer in sys.argv[1:]:
  g=Model(layer)
  (globals()[layer.lower()] if layer in ['Arches','Transport','Iron'] else runpy.run_path(layer.lower()+'.py')['build'])(g)
  if layer=='Hydraulics':
   for v,t in g.groups.values():v[:]=[(y,-x,z) for x,y,z in v]
  g.save()
