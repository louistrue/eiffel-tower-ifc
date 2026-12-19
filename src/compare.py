"""Compare IFC-Lite readbacks from both releases by oriented triangle, independently of entity order."""
import numpy as np, struct,sys,subprocess,os,tempfile
from pathlib import Path
from scipy.spatial import cKDTree

def read(file,folder):
    target=folder/'decoded.bin'
    (folder/'Eiffel.ifc').unlink(missing_ok=True)
    (folder/'Eiffel.ifc').symlink_to(file.resolve())
    subprocess.run(['node',str(Path('decode.mjs').absolute()),'Eiffel.ifc'],cwd=folder,check=True,
                    env={**os.environ,'COMPARISON':'1'},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    data=target.read_bytes()
    out=[]
    pos=0
    while pos<len(data):
        n,m,i=struct.unpack_from('<3I',data,pos)
        pos+=28
        v=np.frombuffer(data,'<f4',n,pos).reshape(-1,3)
        pos+=4*n
        t=np.frombuffer(data,'<u4',m,pos).reshape(-1,3)
        pos+=4*m
        out.append(v[t])
    return np.concatenate(out)

def compare(a,b):
    assert a.shape==b.shape,(a.shape,b.shape)
    # Cyclic permutations preserve winding. Match the complete oriented triple.
    tree=cKDTree(b.mean(axis=1,dtype='d'))
    used=np.zeros(len(b),bool)
    worst=0.
    for start in range(0,len(a),50000):
        q=a[start:start+50000]
        dist,i=tree.query(q.mean(axis=1,dtype='d'))
        d=np.abs(q-b[i]).max(axis=(1,2))
        ids,first=np.unique(i,return_index=True)
        ok=first[(d[first]<.00005)&~used[ids]]
        used[i[ok]]=True
        if len(ok):worst=max(worst,d[ok].max())
        retry=np.ones(len(q),bool)
        retry[ok]=False
        for tri in q[retry]:
            candidates=tree.query_ball_point(tri.mean(axis=0,dtype='d'),.0001)
            best,j=min(((np.abs(tri-np.roll(b[k],r,axis=0)).max(),k)
                        for k in candidates if not used[k] for r in range(3)),default=(np.inf,-1))
            assert best<.00005,(best,tri,j)
            used[j]=True
            worst=max(worst,best)
    assert used.all()
    return worst
with tempfile.TemporaryDirectory() as d:
    for file in [Path('Eiffel.ifc'),*sorted(Path('Layers').glob('*.ifc')),*sorted(Path('Details').glob('*.ifc'))]:
        a,b=[read(p,Path(d)) for p in [Path(sys.argv[1])/file.name,file]]
        print(file,len(a),float(compare(a,b))*1000,flush=True)
