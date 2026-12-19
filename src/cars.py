from geometry import *
def cabin(g,p,z,angle,red):
 def box(n,c,u,v,h,a,b,d):
  g.box(n,c,add(p(z,u,v),(0,0,h)),(.70*a,b,d),angle)
 glass='#91b2b6';rubber='#333735';brass='#bc9768'
 for f in range(2):
  h=f*2.22
  box('Plancher cabine',red,-2.04,0,h,3.42,3.95,.15)
  box('Revetement de sol',rubber,-2.04,0,h+.09,3.29,3.78,.03)
  box('Plafond cabine',red,-2.04,0,h+2.09,3.42,3.95,.14)
  for v in (-1.92,1.92):
   box('Allege',red,-2.04,v,h+.28,3.42,.09,.49)
   for j in range(5):
    box('Montant lateral',red,-3.72+j*.84,v,h+1.15,.067,.10,1.88)
    if j<4:box('Vitrage lateral',glass,-3.30+j*.84,v,h+1.26,.79,.022,1.52)
   box('Main courante interieure',brass,-2.04,v*.931,h+.95,3.15,.042,.042)
   for u in (-3.5,-2.04,-.58):
    box('Patte de fixation',rubber,u,v*.965,h+.95,.043,.15,.042)
  for u in (-3.72,-.36):
   for v in (-1.91,-1.26,-.65,0,.65,1.26,1.91):
    box('Cadre de baie',red,u,v,h+1.09,.076,.062,2.03)
   for sign in (-1,1):
    for j,v in enumerate((.325,.955,1.59)):
     box('Panneau coulissant' if j==0 else 'Baie',glass,u,v*sign,h+1.23,.026,.59,1.56)
     box('Plinthe',red,u,v*sign,h+.28,.076,.62,.42)
    box('Poignee',brass,u+.035,.09*sign,h+.97,.047,.035,.48)
  for v in (-1,1):
   box('Eclairage', '#f6dfa7',-2.04,v,h+2.015,2.62,.115,.055)
  box('Boite a boutons',rubber,-3.63,-.83,h+1.19,.16,.20,.63)
  for j in range(4):box('Bouton',brass,-3.545,-.83,h+1.03+j*.105,.032,.046,.046)
