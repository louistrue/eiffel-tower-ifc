from geometry import *
def bearing(g,x,y):
 def at(a,b,h):return (x+a,y+b,6.5+h)
 cast='#584539';steel='#81644f';face='#96785b';nut='#6b5141'
 g.box('Sabot en fonte / 1800',cast,at(0,0,.069),(1.8,1.8,.138))
 for k in range(4):
  def q(a,b,h):
   return at(*[(a,b),(-b,a),(-a,-b),(b,-a)][k],h)
  g.box('Sabot / paroi 100',cast,q(0,.4415,.5265),(.983,.1,.777) if k%2==0 else (.1,.983,.777))
  for d in (-.34,.34):
   g.mesh('Nervure de fonte',steel,[q(d+t,r,h) for t in (-.039,.039) for r,h in ((.49,.138),(.85,.138),(.49,.80))],prism(3))
  for h,w,col in ((.861,1.11,cast),(.935,1.04,face),(1.004,1.17,steel)):
   g.box('Contre-sabot et cales',col,q(0,.44,h),(w,.22,.06) if k%2==0 else (.22,w,.06))
 for a in (-.688,.688):
  g.rod('Tirant ancre',cast,at(a,0,-2.1),at(a,0,1.515),.071,16)
  for d in (-.157,.157):
   g.box('Gousset de tirant',steel,at(a*.81,d,.91),(.56,.037,.56))
   for h in (.77,.91,1.05):
    g.rod('Rivet de gousset',face,at(a*.61,d-.042,h),at(a*.61,d+.042,h),.035,8)
  g.box('Etrier forge 20 mm',steel,at(a,0,1.18),(.397,.37,.02))
  g.rod('Rondelle acier 100 mm',face,at(a,0,1.19),at(a,0,1.29),.138,20)
  g.rod('Ecrou hexagonal',nut,at(a,0,1.29),at(a,0,1.44),.128,6)
  v=[];t=[]
  for j in range(121):
   theta=tau*j/24
   for r,dz in ((.070,-.005),(.078,0),(.070,.005)):
    v.append(at(a+r*cos(theta),r*sin(theta),1.447+.0125*j/24+dz))
   if j:
    for i in range(3):
     u=(j-1)*3+i;w=(j-1)*3+(i+1)%3
     t.extend([(u,u+3,w+3),(u,w+3,w)])
  t.extend([(0,1,2),(360,362,361)])
  g.mesh('Filetage helicoidal',face,v,t)
def caisson(g,A,B):
 # Fabricated plate girder, four internal faces 800 mm apart
 for k in range(4):
  def p(c,a,b):return add(c,(*[(a,b),(-b,a),(-a,-b),(b,-a)][k],0))
  for n,c,x,w,y,h in [('Tole gauche 18.5','#815f48',-.2,.4,.40,.0185),('Tole droite 18.5','#795741',.2,.4,.40,.0185),('Couvre-joint 200 x 12','#9a7656',0,.2,.4185,.012),('Corniere L100','#946e50',.3885,.10,.4185,.012),('Corniere L100','#946e50',-.3885,.10,.4185,.012)]:
   verts=[p(C,x+i*w*.5,y+j*h) for C in (A,B) for i,j in [(-1,0),(1,0),(1,1),(-1,1)]]
   g.mesh(n,c,verts,prism(4))
  for z in (.025,.975):
   g.mesh('Eclisse d about','#644938',[p(lerp(A,B,t),x,y) for t in (z-.025,z+.025) for x,y in ((-.46,.43),(.46,.43),(.46,.465),(-.46,.465))],prism(4))
  for j in range(14):
   C=lerp(A,B,(j+.5)/14)
   for x in (-.38,.38):
    g.rod('Rivet de rive','#ba8d68',p(C,x,.46 if j in (0,13) else .43),p(C,x,.49 if j in (0,13) else .46),.024,6)
def connection(g,A,B,E,F):
 # Twin clipped gusset plates in the plane of each sloping lattice face
 C=lerp(lerp(A,F,.5),lerp(E,B,.5),.5)
 u=unit(sub(E,A));n=unit(cross(u,sub(B,A)));v=cross(n,u)
 def pt(x,y,z):return add(C,add(mul(n,z),add(mul(u,x),mul(v,y))))
 poly=[(-.49,-.27),(-.27,-.49),(.27,-.49),(.49,-.27),(.49,.27),(.27,.49),(-.27,.49),(-.49,.27)]
 for side in (-1,1):
  d=side*.135
  g.mesh('Gousset octogonal','#75503c',[pt(x,y,z) for z in (d-.016,d+.016) for x,y in poly],prism(8))
  for j in range(8):
   a=tau*j/8
   g.rod('Rivet de croisement','#a77b58',pt(.36*cos(a),.36*sin(a),d),pt(.36*cos(a),.36*sin(a),d+side*.044),.03,6)
 g.rod('Axe de croisement','#543c31',pt(0,0,-.18),pt(0,0,.18),.082,12)
