"""Emit every primitive in the same frame and precision as the full model."""
from geometry import *
import tower,runpy,hashlib
seen={}
duplicates=[]
class Scan:
 beam=Model.beam;solid=Model.solid;rod=Model.rod;box=Model.box
 def segments(self,name,c,v,n,closed):
  if closed:v=v+v[:n]
  for i in range(0,len(v)-n,n):self.mesh(name,c,v[i:i+2*n],prism(n))
 def mesh(self,name,c,v,t):
  if name=='Filetage helicoidal' and len(v)>6:return self.segments(name,c,v,3,False)
  if self.layer=='Hydraulics':v=[(y,-x,z) for x,y,z in v]
  vertices=[tuple(round(a,5) for a in p) for p in v]
  key=hashlib.sha256(repr(sorted(vertices)).encode()).digest()
  label=(self.layer,self.zone,name)
  if key in seen:duplicates.append((*seen[key],*label))
  seen[key]=label
  print(self.layer,self.zone,name,sep='|',file=names)
  print(len(v),len(t),*(a for p in vertices for a in p),*(i for tri in t for i in tri),file=f)
with open('shapes.dat','w') as f,open('labels.dat','w') as names:
 for layer in 'Iron Arches Fasteners Site Decks Summit Transport Drives Steps Hydraulics Cornice'.split():
  s=Scan();s.layer=layer;s.zone=''
  (getattr(tower,layer.lower()) if layer in ('Iron','Arches','Transport') else runpy.run_path(layer.lower()+'.py')['build'])(s)

with open('duplicates.tsv','w') as f:
 print('layer A','zone A','shape A','layer B','zone B','shape B',sep='\t',file=f)
 for row in duplicates:print(*row,sep='\t',file=f)
print(len(duplicates),'coincident vertex sets')
