import re,glob,collections,json
def ids(path):
 with open(path) as f:
  guids=[]; layers=collections.Counter();nodes=set();refs=set();represented=0;styled=0
  for l in f:
   if not l.startswith('#'):continue
   k,line=l.split('=',1)
   assert k not in nodes;nodes.add(k)
   if line.startswith(('IFCMEMBER(','IFCBUILDINGELEMENTPROXY(')):
    guids.append(line.split("'")[1]);layers[line.split("',$,'")[-1].split("'")[0]]+=1
   if line.startswith('IFCTRIANGULATEDFACESET('):represented+=1
   if line.startswith('IFCSTYLEDITEM('):styled+=1
   if not line.startswith('IFCCARTESIANPOINTLIST3D('):refs.update(re.findall(r'#\d+',re.sub("'[^']*'","",line)))
  assert not refs-nodes,(path,refs-nodes)
  assert len(set(guids))==len(guids)==represented==styled
  print(path,len(nodes),len(guids),dict(layers))
  return set(guids)
full=ids('Eiffel.ifc'); union=set()
for path in sorted(glob.glob('Layers/*.ifc')):
 s=ids(path);assert not s&union;union.update(s)
assert full==union
print('GlobalId partition verified',len(full))
if __import__('os').path.isfile('Nuts.ifc'):ids('Nuts.ifc')
