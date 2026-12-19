from collections import Counter
names=[l.strip().split('|') for l in open('labels.dat')]
parent=list(range(len(names)))
def root(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
counts=Counter();deep=Counter();touch=Counter();mx={}
for l in open('pairs.tsv'):
 a,b,d=l.split();i=int(a);j=int(b);d=float(d)
 parent[root(i)]=root(j)
 x,y=sorted((names[i],names[j]))
 k=x[0]+' / '+y[0];counts[k]+=1
 if d<=.0001:touch[k]+=1
 if d>.05:
  t=k+' | '+x[2]+' / '+y[2];deep[t]+=1;mx[t]=max(mx.get(t,0),d)
sizes=Counter(root(i) for i in range(len(names)))
main=sizes.most_common(1)[0][0]
loose=Counter(x[0]+' | '+x[2] for i,x in enumerate(names) if root(i)!=main)
print(len(names),len(sizes),sizes.most_common(4),sum(loose.values()),loose.most_common(15))
with open('contacts.tsv','w') as f:
 print('pair','contacts incl. intersections','within 0.1 mm','over 50 mm',sep='\t',file=f)
 for k in sorted(counts):print(k,counts[k],touch[k],sum(v for t,v in deep.items() if t.split(' | ')[0]==k),sep='\t',file=f)
with open('deep.tsv','w') as f:
 for k,v in deep.most_common():print(v,round(mx[k],5),k,sep='\t',file=f)
with open('disconnected.tsv','w') as f:
 for k,v in loose.most_common():print(v,k,sep='\t',file=f)

# Keep the actual instance and a spatial locator for high-priority interfaces.
# Depth alone misses a thin wire passing entirely through a slab.
def interface(x,y):
 layers={x[0],y[0]}
 if layers=={'Drives'} and {x[2],y[2]} in ({'Cabine','Suspente'},{'Cabine','Entretoise'},{'Support des guides de lest','Cables de traction'}):return 'reeving and car'
 if layers=={'Site','Transport'} and x[2].endswith(('door track','canopy','inclined ashlar bed')):return 'plant versus entrance'
 if layers=={'Decks','Steps'} and 'lower gallery deck' in x[2]:return 'maintenance stair'
 if layers=={'Hydraulics','Site'} and 'Câble' in x[2]+y[2]:return 'rope penetrations'
 if layers=={'Drives','Site'} and x[2] not in ('Jambe de force de quai',):return 'machine versus site'
 if layers=={'Drives','Steps'}:return 'access stairs'
 if layers=={'Transport','Drives'}:
  if y[2] in ('Marche','Limon','Balustre','Main courante','Palier','Palier haut','Debarque'):return 'south stairs'
  if y[2]=='Cable' and x[2].startswith(('Galet','Essieu','Longeron')):return 'bogie ropes'
 if layers=={'Arches','Site'}:return 'arch foundations'
 if layers=={'Iron','Transport'} and y[2] not in ('Support rails','Ancrage','Debarque'):return 'lift versus frame'
 if layers=={'Iron','Site'}:return 'steel versus masonry'
 if layers=={'Iron','Drives'} and x[2] not in ('Passerelle de station','Protection de quai','Montant de quai','Traverse des paliers'):return 'drive versus frame'
records=[];wanted=set()
for l in open('pairs.tsv'):
 a,b,d=l.split();i=int(a);j=int(b)
 x,y=sorted((names[i],names[j]))
 kind=interface(x,y)
 if kind and float(d)>.0001:
  records.append((kind,i,j,d))
  wanted.update([i,j])
bounds={}
for i,line in enumerate(open('shapes.dat')):
 if i in wanted:
  parts=line.split();v=list(map(float,parts[2:2+3*int(parts[0])]))
  bounds[i]=[(min(v[k::3]),max(v[k::3])) for k in range(3)]
with open('interfaces.tsv','w') as f:
 print('group','first','second','depth m','box overlap centre X Y Z (m)',sep='\t',file=f)
 for kind,i,j,d in sorted(records):
  xyz=[(max(a,c)+min(b,e))/2 for (a,b),(c,e) in zip(bounds[i],bounds[j])]
  print(kind,' | '.join(names[i]),' | '.join(names[j]),d,' '.join('%.3f'%t for t in xyz),sep='\t',file=f)
print('Interfaces for review',Counter(k for k,*_ in records))
travel=Counter()
with open('travel.tsv','w') as f:
 print('moving part','stationary part','swept overlap m',sep='\t',file=f)
 for line in open('travel-pairs.tsv'):
  a,b,d=line.split()
  x,y=names[int(a)],names[int(b)]
  travel[(x[2],y[2])]+=1
  print(' | '.join(x),' | '.join(y),d,sep='\t',file=f)
print('West carriage swept overlaps above 0.1 mm',travel)
# Retain the diagnostics before returning an unsuccessful build.
if loose or records or travel or len(open('duplicates.tsv').readlines())>1:
 print('Review required: disconnected pieces, repeated geometry or interface conflicts')
