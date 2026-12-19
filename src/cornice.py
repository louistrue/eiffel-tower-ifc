from tower import *
def build(g):
 for k in range(4):
  g.zone='Facade %d'%(k+1)
  def line(x,y,z):return rot(x,-y,z,k)
  for half,low,high,num in [(35.345,50.48,56.93,18),(20.48,110.74,115.05,12)]:
   g.zone='Facade %d / Etage %d'%(k+1,1 if num==18 else 2)
   L=27.1 if num==18 else 19.45
   for j in range(num):
    x=(2*(j+.5)/num-1)*L
    g.box('Panneau de rive',('#795841','#805f48','#775741')[j%3],line(x,half-.36,(low+high)/2),((2*L/num-.026,.23,high-low) if k%2==0 else (.23,2*L/num-.026,high-low)))
   for j in range(num+1):
    x=(2*j/num-1)*L
    g.beam('Console verticale',base,line(x,half-.14,low+.12),line(x,half-.14,high),.3,.38)
    g.beam('Corbeau',edge,line(x,half-.22,high-2.45),line(x,half+.33,high-.22),.33,.35)
    for d in (-.12,.12):
     for i in range(15):
      def spiral(t):
       r=.34*(1-t*.72);return line(x+d,half+.15+r*cos(t*7.5),high-.51+r*sin(t*7.5))
      g.beam('Volute de console',edge,spiral(i/15),spiral((i+1)/15),.076)
    g.beam('Contrefiche',dark,line(x,half-.31,high-.28),line(x,half-2.4,low+.15),.27)
   for z,w in [(low,.46),(low+.53,.19),(high-1.3,.12),(high-.21,.34)]:
    g.beam('Moulure',edge,line(-L,half-.14,z),line(L,half-.14,z),w,w)
  # Radial deck beams spanning the setback to the inner glazed ring
  g.zone='Facade %d / Etage 1'%(k+1)
  for j in range(-8,9):
   x=j*2.02
   y=18.45-1.10*(x/13.65)**2
   g.beam('Solive radiale',base,line(x,34.95,56.93),line(x,y,56.93),.28,.61)
   g.beam('Jambe de force',dark,line(x,19.2,50.65),line(x,y,56.85),.28,.31)
   if j<8:g.beam('Chevetre',base,line(x,y,57.33),line(x+2.02,18.45-1.10*((x+2.02)/13.65)**2,57.33),.32,.48)
  g.zone='Facade %d / Etage 2'%(k+1)
  for j in range(-5,6):
   x=j*1.85
   g.beam('Solive transfert',base,line(x,19.42,114.87),line(x,3.52,114.87),.27,.64)
   g.beam('Lien oblique',dark,line(x,10.85,111),line(x,3.6,114.78),.23)
