"""Semantic and cross-file invariants for the deterministic v2 STEP files."""
from pathlib import Path
import hashlib,sys,json,collections,re
root=Path(sys.argv[1] if len(sys.argv)>1 else 'build/Delivery')
reference=Path(__file__).resolve().parent/'checks/geometry.json'
results={}
tower={}
layers={}
def check(file):
    h=hashlib.sha256()
    products={}
    spatial=set()
    keys=set()
    owners={}
    typed={}
    kinds={}
    used=set()
    docs=set()
    mats=set()
    reps=set()
    seen=set()
    c=collections.Counter()
    port_hosts={}
    connected=set()
    def assign(m,i,j):
        assert i not in m,(i,j)
        m[i]=j
    for b in file.open('rb'):
        h.update(b)
        if not b.startswith(b'#'):continue
        raw=b.decode()
        ident,rest=raw.split('=',1)
        cls,args=rest.split('(',1)
        i=int(ident[1:])
        c[cls]+=1
        assert i not in seen
        seen.add(i)
        if cls.startswith('IFCREL'):
            ids=[int(k) for k in re.findall(r'#(\d+)',args)]
            if cls=='IFCRELDEFINESBYTYPE':
                for j in ids[:-1]:assign(typed,j,ids[-1])
            if cls=='IFCRELAGGREGATES':
                for j in ids[1:]:assign(owners,j,ids[0])
            if cls=='IFCRELCONTAINEDINSPATIALSTRUCTURE':
                for j in ids[:-1]:assign(owners,j,ids[-1])
            if cls=='IFCRELASSOCIATESDOCUMENT':docs.update(ids[:-1])
            if cls=='IFCRELASSOCIATESMATERIAL':mats.update(ids[:-1])
            if cls=='IFCRELNESTS':
                for j in ids[1:]:assign(port_hosts,j,ids[0])
            if cls=='IFCRELCONNECTSPORTS':
                assert len(ids)==2 and connected.isdisjoint(ids)
                connected.update(ids)
        elif cls in ('IFCPROJECT','IFCBUILDINGSTOREY','IFCSITE','IFCBUILDING'):
            spatial.add(i)
        elif cls.endswith('TYPE'):
            kinds[i]=cls
        elif match:=re.match(r"^'([^']+)',\$,'(?:[^']|'')*',\$,\$,#\d+,(\$|#\d+),'([A-Za-z]+)-([0-9a-f]{32})'",args):
            gid,rep,layer,key=match.groups()
            assert gid not in keys
            keys.add(gid)
            products[i]=cls
            if rep!='$':reps.add(i)
            if file.stem=='Eiffel':assign(tower,gid,(cls,layer,key))
            if file.parent.name=='Layers':
                assert file.stem==layer
                assign(layers,gid,(cls,layer,key))
    assert not c['IFCBUILDINGELEMENTPROXY']
    assert products and typed.keys()==products.keys()
    assert set(typed.values())==kinds.keys()==docs
    assert len(reps)==c['IFCMAPPEDITEM']==c['IFCPRODUCTDEFINITIONSHAPE']
    assert c['IFCDISTRIBUTIONPORT']==len(connected)==len(port_hosts) and connected==port_hosts.keys()
    for i,cls in products.items():
        assert kinds[typed[i]]==cls+'TYPE'
        j=i
        path=set()
        while j not in spatial:
            assert j not in path
            path.add(j)
            j=owners[j]
    return dict(sha256=h.hexdigest(),products=len(products),represented=len(reps),types=len(kinds),
        maps=c['IFCREPRESENTATIONMAP'],representedWithMaterial=sum(typed[i] in mats for i in reps),
        quantities=c['IFCELEMENTQUANTITY'],profiles=c['IFCMATERIALPROFILESET'],ports=len(connected),
        connections=c['IFCRELCONNECTSELEMENTS']+c['IFCRELCONNECTSWITHREALIZINGELEMENTS'],
        realizing=c['IFCRELCONNECTSWITHREALIZINGELEMENTS'],typeAssignments=c['IFCRELDEFINESBYTYPE'])
for file in sorted(root.rglob('*.ifc')):
    results[str(file.relative_to(root))]=check(file)
assert len(results)==18 and tower and tower==layers,(len(tower),len(layers))
print('Full model equals layer union by occurrence GlobalId, class and tag.',results['Eiffel.ifc'])
if '--record' in sys.argv:
    reference.write_text(json.dumps(results,indent=2)+'\n')
else:assert results==json.loads(reference.read_text())
