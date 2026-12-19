from scopes import group
from tower import *
def build(g):
 for k in (1,3,0):
  g.zone={1:'Ouest',3:'Est',0:'Nord'}[k]
  def p(z,u=0,v=0):
   c=running(z);return rot(c+.7071*(u-v),c+.7071*(u+v),z,k)
  def offset(z,u,v):return add(p(112,u,v),(0,0,z-112))
  def wheel(name,fn,v,r,n=12):
   def pt(x,y,d=0):return fn(x,y,v+d)
   g.rod(name+' moyeu',dark,pt(0,0,-.13),pt(0,0,.13),r*.23,12)
   for j in range(n):
    t=tau*j/n;s=t+tau/n
    if j%2==0:g.beam(name+' rayon',edge,pt(0,0),pt(r*cos(t),r*sin(t)),r*.085)
    for d in [-.044,.044]:g.beam(name+' joue',base,pt(r*cos(t),r*sin(t),d),pt(r*cos(s),r*sin(s),d),r*.072,.05)
  zcar={1:27,3:47,0:82}[k];angle=pi/4+k*pi/2
  from cars import PITCH
  def wheelpt(x,y,v):return offset(112+y,-1.35+x,v)
  g.rod('Arbre de renvoi',dark,wheelpt(0,0,-2.17),wheelpt(0,0,2.17),.15,16)
  for v in (-1.45,-1.35,-1.25,1.25,1.35,1.45):
   wheel('Poulie haute',wheelpt,v,.90,32)
   g.rod('Cable moteur',dark,p(110.83,-.45,v),wheelpt(.9,0,v),.014)
   for i in range(16):
    def w(t):return wheelpt(.9*cos(t),.9*sin(t),v)
    g.rod('Cable en gorge',dark,w(i*pi/16),w((i+1)*pi/16),.014)
   a=wheelpt(-.9,0,v)
   for z in [z for z in Z[::-1] if zcar+PITCH-.06<z<=110.83]+[zcar+PITCH-.06]:
    b=p(z,-2.25,v)
    g.rod('Cable porteur',dark,a,b,.014);a=b
   g.rod('Douille de cable',edge,a,p(zcar+PITCH-.48,-2.25,v),.042,12)
  for v in (-1.94,1.94):
   g.box('Palier a semelle',base,wheelpt(0,0,v),(.79,.41,.72),angle)
   g.beam('Console de palier',dark,offset(111.55,-3.6,v),offset(111.55,.92,v),.39)
  # Outboard wheelsets and cradles under the two stepped passenger modules.
  for s in (-1,1):
   def runner(z):
    slope=sqrt(2)*(running(z+.01)-running(z-.01))/.02
    return .22+(.315+.06)*hypot(1,slope)
   for h in (0,PITCH):
    floor=zcar+h
    z=floor-.59
    def bogie(x,y,v):return add(p(z,runner(z)+x,v),(0,0,y))
    # Set the tangent face on the guide. The tread width is axial.
    centre=s*1.78
    normal=atan2(sqrt(2)*(running(z-.01)-running(z+.01))/.02,1)
    with group(g,"Bogie","Wheel and axle"):
     g.rod('Galet de chassis moyeu',dark,bogie(0,0,centre-.097),bogie(0,0,centre+.097),.111,20)
     for j in range(32):
      t=normal+j*tau/32
      def point(angle,r,v):return bogie(r*cos(angle),r*sin(angle),centre+v)
      if j%4==0:g.beam('Galet de chassis rayon',edge,point(t,.1,0),point(t,.286,0),.052,.036)
      polygon=[(t+dt*pi/32,r/cos(pi/32)) for dt,r in ((-1,.278),(-1,.315),(1,.315),(1,.278))]
      g.mesh('Galet de chassis bandage','#695e50',[point(d,r,v) for v in (.065,-.065) for d,r in polygon],prism(4))
     g.rod('Essieu',dark,bogie(0,0,s*1.59),bogie(0,0,s*2.16),.09,16)
    g.rod('Chapeau de moyeu',edge,bogie(0,0,s*2.16),bogie(0,0,s*2.20),.125,16)
    for j in range(6):
     x=.09*cos(j*pi/3);y=.09*sin(j*pi/3)
     g.rod('Boulon de moyeu',dark,bogie(x,y,s*2.2),bogie(x,y,s*2.218),.017,6)
    def under(u,v,d):return add(p(floor,u,s*v),(0,0,d))
    # A deep cheek below the lower floor and an inclined outside cheek
    # below the upper one leave the lower roof free.
    A=bogie(0,0,s*2.095)
    B=under(1.05,2.095,-.245)
    C=under(3.32,2.095,-.245)
    g.beam('Longeron de bogie',dark,B,C,.15,.16)
    for q in (B,C):
     g.beam('Console de chassis',dark,A,q,.135,.14)
     g.beam('Attache de berceau',edge,q,add(q,sub(under(0,1.90,0),under(0,2.095,0))),.12)
    if not h:lower=A
    else:g.beam('Timon incline',dark,lower,A,.16,.20)
   # Outboard forks reach around the rails to the crosshead below the track.
   head=zcar+PITCH-.48
   g.beam('Fourche de traction',dark,p(head,-2.25,s*2.095),A,.16,.18)
   g.box('Plaque de suspension',edge,p(head,-2.25,s*1.35),(.36,.54,.09),angle)
   for dv in (-.22,.22):
    for u in (-2.38,-2.12):
     q=p(head,u,s*1.35+dv)
     g.rod('Ecrou de suspension',dark,q,add(q,(0,0,.085)),.034,6)
   g.beam('Suspension cabine',dark,p(head,-2.25,1.08*s),p(head,-2.25,2.17*s),.24,.22)
  g.beam('Traverse des paliers',base,offset(111.39,-1.35,-4.85),offset(111.39,-1.35,4.85),.42)
  if k==0:
   for v in (-.77,.77):
    g.rod('Moteur electrique', '#556668',wheelpt(0,0,v-.42),wheelpt(0,0,v+.42),.52,20)
    for q in range(7):g.rod('Ailettes',dark,wheelpt(0,0,v-.33+q*.11),wheelpt(0,0,v-.3+q*.11),.56,20)
  for z in (6.5,57.63,115.73):
   # Side boarding. The inside ends follow the two reveals of the deck cut.
   d=(running(z)-(19.48 if z==57.63 else 11.94))*sqrt(2)
   for sign in (-1,1):
    def quay(u,v,h=0):return add(p(z,u,sign*v),(0,0,h))
    def back(v):return -4.6 if z==6.5 else -d+v
    a,b=2.31,3.68
    def front(v):return min(3.09,5.80-v) if z>100 else 3.09
    poly=[(back(a),a),(3.09,a)]+([(3.09,2.71)] if z>100 else [])+[(front(b),b),(back(b),b)]
    if sign<0:poly.reverse()
    g.mesh('Passerelle de station',base,[quay(u,v,h) for h in (-.16,0) for u,v in poly],prism(4))
    g.box('Seuil de quai','#aea99f',quay(2.17,2.185,-.005),(1.60,.25,.038),angle)
    for v in (a+.045,b-.045):
     for x in (back(v)+.10,1.29,front(v)-.075):
      g.beam('Montant de quai',dark,quay(x,v),quay(x,v,1.14),.059)
     for h in (.54,1.14):
      g.beam('Protection de quai',base,quay(back(v)+.10,v,h),quay(1.29,v,h),.052)
      if v>3:g.beam('Protection de quai',base,quay(1.29,v,h),quay(front(v)-.075,v,h),.052)
    for h in (.54,1.14):
     g.beam('Protection de quai',base,quay(3.015,a+.045,h),quay(front(b-.045)-.075,b-.045,h),.052)
    if z==6.5:
     for u in (-3.94,2.76):
      g.beam('Console de quai',dark,quay(.26,2.88,-.315),quay(u,2.88,-.24),.16)
 g.zone='Duplex / traction'
 for z in (115.93,278.52):
  for x in (-2.08,-.22,.22,2.08):
   g.beam('Support des guides de lest',base,(x,2,z),(x,2.26,z),.12)
  g.beam('Traverse des guides de lest',base,(-2.32,2.26,z),(2.32,2.26,z),.12)
  for x in (-2.32,2.32):g.beam('Retour sur poteau',base,(x,2,z),(x,2.26,z),.12)
 for x,z in [(-1.15,154),(1.15,233)]:
  other=115.73+276.13-z
  for xx in (x-.57,x+.57):
   for yy in (.65,2.4):g.beam('Poteau du treuil',base,(xx,yy,279.11),(xx,yy,280.06),.16)
  g.box('Traverse de suspension',base,(x,1.01,z+3.76),(2.13,.27,.16))
  g.box('Traverse de lest',base,(x,2.01,other+2.82),(1.92,.32,.18))
  for i in range(11):g.box('Masses empilees', '#48443f',(x,2.01,other+i*.26),(1.8,.29,.26))
  for t in (-.93,.93):
   g.beam('Guide contrepoids',dark,(x+t,2,115.73),(x+t,2,278.55),.074)
   g.beam('Cadre du lest',edge,(x+t,2,other-.1),(x+t,2,other+2.83),.104)
  for h in (0,2.55):
   for y in (-1.83,1.83):
    for t in range(5):g.box('Montant cabine',edge,(x+(t-2)*.49,y,z+h),(.05,.048,2.29))
  def pt(a,v):return (x+v,1.51+.50*cos(a),280.65+.50*sin(a))
  for j in range(36):
   for lane in range(6):
    v=(lane-2.5)*.075
    g.beam('Fond de gorge',base,pt(j*tau/36,v),pt((j+1)*tau/36,v),.076,.047)
   if j%3==0:g.beam('Entretoise de jante',dark,pt(j*tau/36,-.27),pt(j*tau/36,.27),.068)
  for side in (-1,1):
   for j in range(36):
    g.beam('Joue de poulie motrice',edge,pt(j*tau/36,side*.27),pt((j+1)*tau/36,side*.27),.09)
    if j%3==0:g.beam('Rayon',dark,(x+side*.27,1.51,280.65),pt(j*tau/36,side*.27),.1)
   g.box('Palier',base,(x+side*.57,1.51,280.65),(.27,.63,.7))
   g.beam('Sommier moteur',base,(x+side*.57,.58,280.26),(x+side*.57,2.5,280.26),.23)
  g.rod('Arbre moteur',dark,(x-.84,1.51,280.65),(x+.84,1.51,280.65),.19,16)
  g.rod('Frein',base,(x-.53,1.51,280.65),(x-.32,1.51,280.65),.62,24)
  g.rod('Machine de traction','#516062',(x+.45,1.51,280.65),(x+1.02,1.51,280.65),.51,20)
  for j in range(6):
   v=(j-2.5)*.075
   for a,h in [(pi,z+3.75),(0,other+2.82)]:
    b=pt(a,v);g.rod('Cables de traction',dark,(*b[:2],h),b,.022)
   for q in range(18):g.rod('Cables en gorge',dark,pt(pi*q/18,v),pt(pi*(q+1)/18,v),.022)
 for y in (.65,2.4):g.beam('Chassis de machine',dark,(-2.5,y,280.06),(2.5,y,280.06),.29)
 # South service and restaurant lifts flank the stair flights.
 for side,z0 in [(-1,33),(1,75)]:
  g.zone='Sud / '+('Monte-charge 4 t' if side<0 else 'Le Jules Verne')
  def shaft(z,u=0,v=0):
   c=interp(max(6.5,z),W)
   f=max(0,min(1,(17.5-z)/11))
   a=side*(2.25+.127*(interp(z,D)-7))*(1-f)+f*(-1.32 if side<0 else 2.92)+u
   if side>0:a-=.33*max(0,min(1,(z-100.83)/10))
   v+=f*(3.55 if side<0 else 3.65)
   return (-c-.7071*(a-v),-c-.7071*(a+v),z)
  angle=pi/4
  col='#575e5d' if side<0 else '#896037'
  # Each car runs between its guides. The separate return lane is
  # transverse to the slope so its ropes cannot descend through the car.
  for v in (-1.10,1.10):
   g.box('Plaque de pied de guide',base,shaft(.10,0,v),(.42,.36,.20),angle)
  for a,b in zip([.2]+Z[:11],Z[:12]):
   for v in (-1.10,1.10):
    g.beam('Rail en T',dark,shaft(a,0,v),shaft(b,0,v),.13,.17)
    g.beam('Patin de guidage',edge,shaft(a,0,v*.945),shaft(b,0,v*.945),.15,.055)
   for j in range(5):
    z=a+j*(b-a)/5
    setback=side*(.38 if z>100 and side>0 else .95 if z<6.5 else 1.98 if z<60 else 1.47)
    if side>0 and abs(z-8.7)<.01:setback=1.39
    # Outriggers meet the two adjacent cross beams at their inside faces.
    if j==0 and z>=17.5:
     for v in (-1.10,1.10):
      if z==57.63 and side<0 and v>0:continue  # stair discharge on this side
      start=shaft(z,setback,v)
      inward=side<0
      face=inner(z) if inward else outer(z)
      inset=.17 if z>=50 else .42791*hypot(1,RUN)
      if not inward and z in (50.5,110.83):face,inset=(35 if z==50.5 else 20.10),.37
      axis=0 if v*side<0 else 1
      end=list(start)
      end[axis]=-face+side*inset
      if z<50:
       # Saddle spanning the two edge angles of the lattice girder.
       def pad(t):
        q=end.copy();q[axis]+=RUN*t+side*.04*hypot(1,RUN);q[2]+=t
        return tuple(q)
       g.beam('Selle de fixation',base,pad(-.68),pad(.68),.21,.08)
       end=pad(0)
      g.beam('Attache sur arbaletrier',base,start,tuple(end),.12)
    for v in (-1.10,1.10):
     g.beam('Console de guide',base,shaft(z,0,v),shaft(z,setback,v),.11)
    g.beam('Entretoise',base,shaft(z,setback,-1.16),shaft(z,setback,1.16),.13)
  def fixed(u,v,h):return add(shaft(114,u,v),(0,0,h))
  g.rod('Arbre',dark,fixed(-1,.64,0),fixed(1,.64,0),.11,16)
  g.rod('Moteur',col,fixed(.42,.64,0),fixed(.78,.64,0),.37,20)
  for u in (-.9,.9):
   g.box('Palier',dark,fixed(u,.64,0),(.24,.46,.44),angle)
   g.beam('Sommier de poulie',base,fixed(u,-1.13,-.29),fixed(u,1.47,-.29),.18)
  for v in (-1.1,1.1):
   g.beam('Longeron technique',base,fixed(-1,v,-.29),fixed(1,v,-.29),.18)
  for u in (-.19,0,.19):
   g.rod('Poulie motrice',edge,fixed(u-.08,.64,0),fixed(u+.08,.64,0),.64,32)
   for v in (0,1.28):
    first=z0+2.54 if v==0 else 2.51
    start=add(shaft(z0+1.225,u,0),(0,0,1.315)) if v==0 else shaft(first,u,v)
    if v==0:g.rod("Douille de toit",edge,add(start,(0,0,-.105)),start,.055,10)
    for z in [a for a in Z if first<a<114]+[114]:
     end=shaft(z,u,v);g.rod('Suspente',dark,start,end,.015);start=end
   for j in range(24):
    def arc(t):return fixed(u,.64+.64*cos(t),.64*sin(t))
    g.rod('Mouflage',dark,arc(j*pi/24),arc((j+1)*pi/24),.015)
  def body(u=0,v=0):return add(shaft(z0+1.225,u,v),(0,0,-1.225))
  for h,d,c in ((.08,.16,dark),(.35,.39,col),(1.39,1.69,'#51626a'),(2.34,.22,col)):
   g.box('Cabine',c,add(body(),(0,0,h)),(1.66,1.84,d),angle)
  for v in (-.92,.92):
   for u in (-.82,0,.82):
    pt=body(u,v);g.beam('Meneaux',col,pt,add(pt,(0,0,2.45)),.067)
  for h in (.21,2.12):
   for v in (-1,1):
    pt=add(body(0,v),(0,0,h))
    g.rod('Galet',dark,add(pt,(-v*.067,v*.067,0)),add(pt,(v*.12,-v*.12,0)),.17,14)
  for j in range(14):
   g.box('Lest de retour',dark,add(shaft(.25,0,1.28),(0,0,.1+j*.16)),(1.25,.32,.16),angle)
