from scopes import group
"""Inclined passenger cars. Local x is outward, y across the rails, z vertical."""
from geometry import *
PITCH=2.76
STEEL='#423934'
INOX='#b1b6b4'
BLACK='#23272a'
GLASS='#6e8790'
def cabin(g,p,z,angle,paint):
 for tier in (0,1):
  with group(g,"Cabin","Upper cabin" if tier else "Lower cabin"):
   floor=z+tier*PITCH
   def pt(x,y,h):return add(p(floor,2.17+x,y),(0,0,h))
   def box(n,c,x,y,h,a,b,d):g.box(n,c,pt(x,y,h),(a,b,d),angle)
   def rod(n,c,a,b,r,s=10):g.rod(n,c,pt(*a),pt(*b),r,s)
   def line(n,c,a,b,w):g.beam(n,c,pt(*a),pt(*b),w)
   def rounded(n,c,h,d,w,l,r):
    points=[]
    for i,(x,y) in enumerate(((w,l),(-w,l),(-w,-l),(w,-l))):
     for j in range(6):
      t=(i+j/5)*pi/2
      points.append((x-copysign(r,x)+r*cos(t),y-copysign(r,y)+r*sin(t)))
    g.mesh(n,c,[pt(x,y,k) for k in (h-d/2,h+d/2) for x,y in points],prism(len(points)))
   # Rolled edges and several distinct skin thicknesses around the sill.
   rounded('Plancher porteur',STEEL,-.085,.17,1.25,2.025,.145)
   rounded('Sol antiderapant','#484845',.014,.028,1.18,1.955,.12)
   rounded('Pavillon',paint,2.285,.09,1.251,2.026,.15)
   rounded('Rehausse de toit',paint,2.355,.05,1.219,1.994,.127)
   rounded('Plafond ivoire','#ded8c6',2.222,.036,1.195,1.967,.11)
   for y in (-1.32,0,1.32):
    box('Reglette encastree',INOX,0,y,2.193,1.92,.145,.022)
    box('Diffuseur opale','#ffefd0',0,y,2.172,1.85,.099,.02)
   for j in range(-10,11):
    box('Nervure de sol','#686764',j*.104,0,.03,.012,3.83,.004)
   for s in (-1,1):
    # Curved corners, skin returned into the side doorway.
    for t in (-1,1):
     curve=[(s*(1.09+.13*cos(i*pi/16)),t*(1.865+.13*sin(i*pi/16))) for i in range(9)]
     for a,b in zip(curve,curve[1:]):
      x,y=((a[k]+b[k])/2 for k in (0,1))
      g.box('Angle roule',paint,pt(x,y,1.12),(dist(a,b)+.001,.047,2.24),angle+atan2(b[1]-a[1],b[0]-a[0]))
     box('Joue de porte',paint,.921*t,1.995*s,1.12,.34,.048,2.24)
     box('Habillage de jambage',INOX,.747*t,1.993*s,1.064,.022,.069,2.13)
     for h in (.11,.42,1.84,2.11):
      rod('Vis de panneau',INOX,(.80*t,2.019*s,h),(.80*t,2.026*s,h),.009,8)
    # Four tall windows on each observation face, with recessed seals.
    for h,d in ((.153,.306),(2.147,.186)):
     box('Bandeau de facade',paint,1.22*s,0,h,.05,3.73,d)
    for y in (-1.795,-.865,0,.865,1.795):
     box('Trumeau de baie',paint,1.22*s,y,1.18,.05,.14 if abs(y)>1.7 else .06,1.748)
    for j in range(4):
     y=(j-1.5)*.865
     box('Vitrage panoramique',GLASS,1.215*s,y,1.18,.012,.80,1.703)
     for t in (-1,1):
      box('Joint de baie',BLACK,1.235*s,y+t*.397,1.18,.03,.028,1.748)
      box('Parclose verticale',INOX,1.252*s,y+t*.415,1.18,.01,.009,1.747)
      box('Joint de traverse',BLACK,1.235*s,y,1.18+t*.862,.03,.78,.024)
     for h in (.289,2.074):
      for dy in (-.365,.365):
       rod('Vis de parclose',INOX,(1.245*s,y+dy,h),(1.251*s,y+dy,h),.008,8)
    # Interior tubular rail, mounting roses and stanchions.
    rod('Main courante inox',INOX,(1.075*s,-1.82,.94),(1.075*s,1.82,.94),.024,16)
    for y in (-1.77,0,1.77):
     rod('Console de main courante',INOX,(1.075*s,y,.94),(1.196*s,y,.94),.013)
     rod('Rosace',INOX,(1.18*s,y,.94),(1.195*s,y,.94),.042,16)
    for y in (-1.76,1.76):
     rod('Barre de maintien',INOX,(1.075*s,y,.028),(1.075*s,y,2.205),.02,16)
    # Header, paired leaves, glazing gaskets, finger guards and grooved threshold.
    with group(g,"Door","Cabin sliding pair"):
     box('Carter operateur',paint,0,s*1.975,2.181,1.51,.134,.118)
     box('Temoin de fermeture',BLACK,0,s*2.048,2.18,.28,.016,.046)
     for x in (-.08,0,.08):rod('Voyant','#ffe9a2',(x,2.056*s,2.18),(x,2.062*s,2.18),.014)
     box('Seuil inox',INOX,0,1.993*s,.022,1.49,.117,.044)
     for y in (1.966,2.015):box('Rainure du seuil',BLACK,0,y*s,.045,1.46,.011,.002)
     for t in (-1,1):
      x=.371*t
      for h,d in ((.184,.276),(2.026,.19)):
       box('Vantail coulissant',paint,x,1.987*s,h,.716,.053,d)
      for dx in (-.325,.325):
       box('Montant de porte',paint,x+dx,1.987*s,1.1265,.066,.053,1.609)
       box('Joint de porte',BLACK,x+.895*dx,1.99*s,1.1265,.019,.03,1.604)
      for h in (.332,1.921):box('Joint de porte',BLACK,x,1.99*s,h,.576,.03,.02)
      box('Vitrage de porte',GLASS,x,1.983*s,1.1265,.575,.012,1.58)
      box('Bord sensible',BLACK,.008*t,1.987*s,1.083,.012,.043,2.075)
      box('Traverse de protection',INOX,x,1.952*s,.94,.71,.021,.033)
      box('Poignee encastree',BLACK,.069*t,2.016*s,1.054,.033,.013,.204)
    # Underframe cheek, flange, bolt rows, louvres and latch.
    box('Longeron de caisse',STEEL,0,s*1.88,-.245,2.55,.16,.15)
    for x in (-1.21,-.89,-.55,-.21,.21,.55,.89,1.21):
     rod('Boulon de longeron','#867a6e',(x,s*1.96,-.24),(x,s*1.984,-.24),.022,6)
    for j in range(15):
     box('Lames de ventilation',BLACK,s*1.247,-1.45+j*.046,.135,.005,.022,.074)
    rod('Grille circulaire',BLACK,(1.244*s,0,.152),(1.255*s,0,.152),.094,24)
    for j in range(-3,4):
     a=sqrt(.085**2-(j*.02)**2)
     rod('Lamelle de grille',INOX,(1.256*s,-a,.152+j*.02),(1.256*s,a,.152+j*.02),.004)
   for x in (-.99,-.33,.33,.99):
    box('Traverse de plancher',STEEL,x,0,-.24,.112,3.60,.14)
   box('Platine de commande',INOX,-.936,-1.948,1.18,.195,.046,.45)
   for i in range(3):
    rod('Bouton de commande',BLACK,(-.936,-1.925,1.05+i*.13),(-.936,-1.912,1.05+i*.13),.036,14)
   # Access hatch and low-profile panel fasteners.
   box('Cadre de trappe',BLACK,0,0,2.396,.96,.83,.032)
   box('Capot de trappe',paint,0,0,2.42,.924,.801,.016)
   for s in (-1,1):
    rod('Charniere de trappe',INOX,(-.46,s*.28-.068,2.424),(-.46,s*.28+.068,2.424),.019)
    box('Verrou de trappe',INOX,.457,s*.28,2.424,.088,.053,.021)
   if tier==0 and paint=='#e79b20':
    # Fives-Lille external operator position, seen beneath the downhill end.
    box('Plateforme de conduite',STEEL,1.13,0,-1.68,1.10,3.10,.106)
    box('Surface striee','#65605b',1.13,0,-1.62,1.04,3.04,.014)
    for sign in (-1,1):
     y=sign*1.49
     line('Montant de plateforme',STEEL,(.64,y,-1.63),(.64,y,-.14),.086)
     line('Echarpe de plateforme',STEEL,(1.61,y,-1.65),(.64,y,-.32),.077)
     rod('Garde-corps de conduite',STEEL,(1.64,y,-1.63),(1.64,y,-.64),.021)
     for h in (-1.29,-.96,-.64):
      rod('Lisse de conduite',STEEL,(.64,y,h),(1.64,y,h),.018)
      rod('Lisse de conduite',STEEL,(1.64,y,h),(1.64,sign*.44,h),.018)
     rod('Garde-corps de conduite',STEEL,(1.64,.44*sign,-1.63),(1.64,.44*sign,-.64),.021)
     box('Armoire de manoeuvre','#594e43',.75,sign*.98,-1.098,.26,.76,1.03)
     box('Porte de visite','#827364',.89,sign*.98,-1.098,.026,.705,.97)
     rod('Poignee armoire',INOX,(.918,sign*.73,-1.18),(.918,sign*.73,-1.01),.018)
     line('Console du siege',STEEL,(1.62,.29*sign,-1.46),(2.017,.29*sign,-.965),.043)
     line('Pied du siege',STEEL,(1.62,.29*sign,-1.62),(1.62,.29*sign,-.954),.047)
     line('Dossier du siege',STEEL,(2.019,.29*sign,-.966),(2.019,.29*sign,-.47),.036)
    box('Assise de conduite','#503426',1.79,0,-.947,.53,.64,.062)
    for h in (-.78,-.62,-.48):rod('Dossier du siege',STEEL,(2.019,-.29,h),(2.019,.29,h),.018)
    box('Pupitre','#594e43',.793,0,-1.003,.32,1.12,1.22)
    for y in (-.24,.24):
     rod('Levier de conduite',INOX,(.95,y,-.91),(1.23,y,-.565),.018)
     rod('Pommeau',BLACK,(1.23,y,-.565),(1.27,y,-.516),.039)
