"""Identify all moving west-carriage parts independently of mesh indices."""
from cabin_detail import moving
from tower import RUN
from collections import Counter
count=Counter()
with open('travel.dat','w') as f:
 print(RUN,file=f)
 for line in open('labels.dat'):
  layer,zone,part=line.rstrip().split('|')
  code=1 if moving(layer,zone+' '+part) else 2 if (zone,part)==('Ouest','Cable porteur') else 0
  print(code,file=f)
  if code==1:count[part]+=1
assert count['Plancher porteur']==2 and count['Essieu']==4 and count['Douille de cable']==6
print('West carriage sweep:',sum(count.values()),'moving solids at floor elevations 19.85 to 30.85 m')
