from geometry import *
from shoes import bearing,caisson,axes,SEAT
g=Model('Fasteners')
bearing(g,0,0)
p=axes(0,0,0)
caisson(g,p(0,0,SEAT),p(0,0,3.82),True)
g.save()
