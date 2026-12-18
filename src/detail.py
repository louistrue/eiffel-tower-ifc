from geometry import *
from shoes import bearing,caisson
g=Model('Fasteners');bearing(g,0,0)
caisson(g,(0,0,7.53),(-.63,-.63,9.1));g.save()
