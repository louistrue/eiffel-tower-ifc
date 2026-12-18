"""Fingerprint geometry without depending on IFC header times or spatial GUIDs."""
from pathlib import Path
import hashlib,sys,json
root=Path(sys.argv[1] if len(sys.argv)>1 else 'build/Delivery')
reference=Path('checks/geometry.json')
results={}
for f in sorted(root.rglob('*.ifc')):
    h=hashlib.sha256()
    counts=[0,0,0]
    with f.open('rb') as data:
        for line in data:
            for i,t in enumerate(((b'IFCMEMBER',b'IFCBUILDINGELEMENTPROXY'),(b'IFCCARTESIANPOINTLIST3D',),(b'IFCTRIANGULATEDFACESET',))):
                if line.partition(b'=')[2].partition(b'(')[0] in t:
                    counts[i]+=1
                    h.update(line)
    assert counts[0]>0 and len(set(counts))==1,(f,counts)
    results[str(f.relative_to(root))]=dict(products=counts[0],sha256=h.hexdigest())
if '--record' in sys.argv:
    reference.write_text(json.dumps(results,indent=2)+'\n')
else:
    expected=json.loads(reference.read_text())
    assert expected==results,[k for k in expected.keys()|results.keys() if results.get(k)!=expected.get(k)]
    print(f'All {len(results)} IFC files match the original product, coordinate and triangle records.')
