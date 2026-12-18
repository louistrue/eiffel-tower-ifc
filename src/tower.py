from geometry import *
from shoes import caisson,connection
# station elevations relative to the plaza and interpolated half distances between chord lines
Z=[6.5,17.5,28.5,39.5,50.5,57.63,68.63,79.63,90.63,100.83,110.83,115.73,127.03,137.73,148.33,158.83,169.33,179.33,189.33,198.933,208.019,216.615,224.748,232.443,239.723,246.611,253.128,259.293,265.126,269]
W=[51.4,46.93,42.46,37.99,34.24,32.4,29.05,26.1,23.35,20.85,18.38,16.2,14.303,12.88,11.786,10.79,9.999,9.245,8.696,8.227,7.784,7.365,6.969,6.594,6.239,5.903,5.585,5.284,5.05,5.05]
D=[13,13,13,13,13,10.5,9.8,9.2,8.55,7.9,7.4,7,5.3,3.85,2.6,1.7,1,.45]+[0]*12
def interp(z,L):
 for j,b in enumerate(Z[1:]):
  if z<=b:return L[j]+(L[j+1]-L[j])*(z-Z[j])/(b-Z[j])
 return L[-1]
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
def grid(g,p,n,h,width,th,clr):
 for i in range(n):
  for j in range(h):
   for a in (0,1):g.beam('Croisillons',clr,p((i+a)/n,j/h),p((i+1-a)/n,(j+1)/h),th,width)
  g.beam('Montants',clr,p(i/n,0),p(i/n,1),width,width)
 g.beam('Montants',clr,p(1,0),p(1,1),width,width)
def iron(g):
 for k in range(4):
  for j,(a,b) in enumerate(zip(Z,Z[1:])):
   g.zone='P%d / %02d'%(k+1,j+1)
   color=base if j<5 else '#84634c' if j<11 else '#927259'
   w=1.22 if j<5 else .9 if j<11 else .76 if j<16 else .56
   def post(i,z):
    o=outer(z);r=inner(z);return rot(*[(o,o),(r,o),(r,r),(o,r)][i%4],z,k)
   for i in range(4 if j<17 else 1):
    A,B=post(i,a),post(i,b)
    if j<4:
     caisson(g,add(A,(0,0,1.03)) if j==0 else A,B)
     if j==0:A=add(A,(0,0,1.03))
    else:
     g.beam('Arbaletrier',color,A,B,w,w)
     for s in (-1,1):
      d=mul(frame(A,B)[0],w*.49*s)
      g.beam('Corniere',edge,add(A,d),add(B,d),.09,1.08*w)
     g.beam('Eclisse',dark,A,lerp(A,B,.045),1.14*w,1.14*w)
    if j<16:
     E,F=post(i+1,a),post(i+1,b)
     if j==0:E=add(E,(0,0,1.03))
     g.beam('Entretoise',color,A,E,.34,.37)
     if j in (4,10):continue
     if j<13:
      web(g,A,F,.72 if j<5 else .53,steps=20,color=color);web(g,E,B,.72 if j<5 else .53,steps=20,color=color)
      g.beam('Lisse mediane',dark,lerp(A,B,.5),lerp(E,F,.5),.17)
      connection(g,A,B,E,F)
     else:
      g.beam('Diagonale',color,A,F,.21);g.beam('Diagonale',color,E,B,.21)
   def pt(t,z):return rot((t*2-1)*outer(z),outer(z),z,k)
   if j>=11:
    def m(z):return max(0,12.7*(178-z)/62.27)**1.05*.88
    for side in (-1,1):
     def q(z):return rot(side*m(z),outer(z),z,k)
     def r(z):return rot(side*outer(z),outer(z),z,k)
     if j<17 or side==1:g.beam('Ame centrale',color,q(a),q(b),.49,.49)
     if j>=11:
      h=lambda z:rot(0,outer(z),z,k)
      web(g,r(a),h(b),.39,'Diagonales hautes',color,13)
      web(g,h(a),r(b),.39,'Diagonales hautes',color,13)
    for z in (a,a+.63):g.beam('Ceinture',color,pt(0,z),pt(1,z),.27,.18)
    for t in range(26):
     g.beam('Dentelle de ceinture',color,pt(t/26,a+.63*(t%2)),pt((t+1)/26,a+.63*(1-t%2)),.105)
   if j in (3,4,9,10):
    za,zb=(39.5,42.5) if j==3 else (42.5,50.5) if j==4 else (99,102.5) if j==9 else (102.5,110.83)
    for d in (0,1):
     def p(t,f):
      z=za+f*(zb-za);return rot((2*t-1)*outer(z),[outer,inner][d](z),z,k)
     for f in (0,1):g.beam('Poutre de rive',color,p(0,f),p(1,f),.55,.49)
     if j==3:
      for s in (-1,1):
       grid(g,lambda t,f:p(.5+s*(.32+.18*t),f),5,1,.18,.19,color)
     else:grid(g,p,{4:18,9:20,10:7}[j],2 if j==4 else 1,.32,.24,color)
   if j in (4,10):
    z=za=50.5 if j==4 else 110.83;zb=56.9 if j==4 else 115
    L=35.9 if j==4 else 19.45
    for side in [L,L-(10 if j==4 else 6)]:
     for t in (z,zb-.3):g.beam('Longeron de plancher',dark,rot(-side,side,t,k),rot(side,side,t,k),.74,.6)
     grid(g,lambda x,f:rot((2*x-1)*side,side,z+(zb-z)*f,k),18 if j==4 else 12,1,.35,.29,color)
    for i in range(19):
     x=(i/9-1)*L
     g.beam('Solive',dark,rot(x,L,zb-.37,k),rot(x,L-(11 if j==4 else 7),zb-.37,k),.33,.66)
def arches(g):
 for k in range(4):
  for d in (0,1):
   g.zone='Arc %d %s'%(k+1,'intrados' if d else 'facade')
   def loc(x,z):return rot(x,[outer,inner][d](z),z,k)
   def p(t,r):return loc(r*sin(t),2+r*cos(t))
   n=38;dt=2.28/n
   for i in range(n):
    a=(i-n/2)*dt;b=a+dt
    for r,w in [(37,.52),(37.42,.15),(39.68,.14),(40.1,.45)]:
     for j in range(2):g.beam('Membrure cintree',base,p(a+dt*j/2,r),p(a+dt*(j+1)/2,r),w*1.5,w)
    g.beam('Rayon',edge,p(a,37),p(a,40.1),.17,.19)
    def fan(x,y):return p(a+dt*(.5+x),37.27+y)
    def curve(pts,w):
     for u,v in zip(pts,pts[1:]):g.beam('Palmettes',edge,u,v,w)
    for s in (-1,1):
     curve([fan(s*.04,.02),fan(s*.11,1.29),fan(s*.25,1.98),fan(s*.46,2.28)],.102)
     for high in (0,1):
      if d and high:continue
      pts=[]
      for j in range(10):
       t=-pi*.5+j*.64;r=.37-.024*j
       pts.append(fan(s*(.26+r*cos(t)/2.25),(.48 if not high else 2.12)+(-1 if high else 1)*r*sin(t)))
      curve(pts,.071)
    g.beam('Tige',gold,fan(0,0),fan(0,2.72),.1)
    if not d:
     def tie(t):
      x,y,z=p(t,37.28);return rot(37.28*sin(t),inner(z),z,k)
     g.beam('Liaison transversale',dark,p(a,37.28),tie(a),.33,.37)
     g.beam('Liaison diagonale',base,p(a,37.28),tie(b),.17)
   for sign in (-1,1):
    for r in (37,40.1):
     start=p(sign*1.14,r)
     end=loc(sign*inner(7.53),7.53+(r-37)*1.18)
     mid=loc(sign*(r*sin(1.14)+4.2),start[2]-5.45)
     for i in range(9):
      def bezier(t):return lerp(lerp(start,mid,t),lerp(mid,end,t),t)
      g.beam('Retombee',base,bezier(i/9),bezier((i+1)/9),.69,.68)
     g.beam('Reprise de naissance',base,start,loc(sign*inner(start[2]),start[2]),.29,.28)
    g.beam('Gousset de naissance',base,p(sign*1.14,37),loc(sign*inner(28.5),28.5),.49,.57)
    for i in range(2,10):
     x=sign*3.18*i
     z=2+sqrt(40.1**2-x*x)
     top=min(42.5,50.5-max(0,i-8)*8)
     if z>=top:continue
     g.beam('Tympan',base,loc(x,z),loc(x,top),.35,.38)
     if i<9:
      pts=[loc(x+sign*1.59*(1-cos(t*pi/10)),top-1.58+1.58*sin(t*pi/10)) for t in range(11)]
      for u,v in zip(pts,pts[1:]):g.beam('Arcatures',base,u,v,.36,.25)
def transport(g):
 for k in range(4):
  g.zone='Pile %d'%(k+1)
  def p(z,u=0,v=0):
   c=interp(z,W);return rot(c+.7071*(u-v),c+.7071*(u+v),z,k)
  if k!=2:
   for j in range(11):
    a,b=Z[j:j+2]
    for v in (-1.35,1.35):
     g.beam('Rail incline',dark,p(a,0,v),p(b,0,v),.32,.42)
     g.beam('Guide',edge,p(a,.22,v),p(b,.22,v),.12)
     for q in (v,v*1.25/1.35,v*1.45/1.35):g.rod('Cable',dark,p(a,-.45,q),p(b,-.45,q),.014,8) if j<10 else None
    for i in range(8):
     z=a+(b-a)*i/8
     g.beam('Traverse',base,p(z,0,-1.55),p(z,0,1.55),.14)
    g.beam('Support rails',dark,p(a,.48,-D[j]*.707),p(a,.48,D[j]*.707),.37)
   z=[82,27,0,47][k];angle=pi/4+k*pi/2
   from cars import cabin
   cabin(g,lambda zz,u,v:p(zz,u+sqrt(2)*(interp(z+4.55,W)-interp(z,W))-.48,v),z,angle,['#997332','#b12d1e','#997332','#c09232'][k])
   if k==0:
    for v in (-1.45,-1.35,-1.25,1.25,1.35,1.45):
     g.rod('Cable de lest',dark,p(6.5,-.45,v),p(3.66,-.45,v),.014)
     g.rod('Terminaison',edge,p(3.66,-.45,v),p(3.32,-.45,v),.057)
    for j in range(14):
     g.box('Contrepoids nord',dark,p(3.38-.18*j,-.45),(1.14,3.25,.17),angle)
    for v in (-1.72,1.72):
     g.beam('Glissiere',edge,p(.5,-.45,v),p(6.5,-.45,v),.21)
  else:
   for a,b,count in [(6.5,57.63,15),(57.63,115.73,18)]:
    for i in range(count):
     za=a+(b-a)*i/count;zb=a+(b-a)*(i+1)/count
     s=(-1)**(i+(a>7));A=p(za,0,-2*s);B=p(zb,0,2*s)
     g.box('Palier',base,add(A,(0,0,-.08)),(2.6,1.36,.16),pi/4+k*pi/2)
     if i==count-1:
      g.box('Palier haut',base,add(B,(0,0,-.08)),(2.6,1.36,.16),pi/4+k*pi/2)
      end=interp(zb,D)*.707
      g.box('Debarque',base,add(p(zb,-end*.5,2*s),(0,0,-.09)),(end+.35,1.36,.18),pi/4+k*pi/2)
     nt=(19 if i<10 else 20) if count==15 else (20 if i<5 else 19)
     for j in range(nt):
      c=lerp(A,B,(j+.5)/nt)
      g.box('Marche',edge,c,(1.56,.31,.085),pi/4+k*pi/2)
     for d in (-.77,.77):
      for h in (-.11,1):
       g.beam('Limon' if h<0 else 'Main courante',dark,add(p(za,d,-2*s),(0,0,h)),add(p(zb,d,2*s),(0,0,h)),.16 if h<0 else .055)
      for j in range(5):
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
  for k in range(4):g.beam('Ancrage',dark,rot(2.32,2.26,z,k),rot(outer(z),outer(z),z,k),.22)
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
