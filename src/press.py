from hydraulics import *
from geometry import Model
g=Model('Hydraulics')
class DetailPlant(Plant):
 def point(self,p):return p
 def box(self,name,color,p,size):self.g.box(name,color,p,size)
a=DetailPlant(g,0)
a.press(1,EXITS[3:])
g.save()
