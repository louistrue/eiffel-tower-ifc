"""Use Open CASCADE through IfcOpenShell to check world bounds against IFC-Lite."""
import ifcopenshell as ifc,ifcopenshell.geom as geom
from model_index import index
import numpy as np,struct
catalog=index('Eiffel.ifc')
f=ifc.open('Eiffel.ifc')
settings=geom.settings()
settings.set('use-world-coords',True)
samples={}
# Include first and last occurrence of every represented class, enum and layer combination.
with open('decoded.bin','rb') as buf:
    while row:=buf.read(28):
        n,m,i=struct.unpack_from('<3I',row)
        layer,name,cls,pre,ty=catalog[i]
        v=np.frombuffer(buf.read(4*n),'<f4').reshape(-1,3)[:,[0,2,1]]
        v[:,1]*=-1
        buf.seek(4*m,1)
        item=i,np.array([v.min(0),v.max(0)])
        samples.setdefault((layer,cls,pre,0),item)
        samples[layer,cls,pre,1]=item
worst=0
for i,expected in dict(samples.values()).items():
    shape=geom.create_shape(settings,f[i])
    verts=np.asarray(shape.geometry.verts).reshape(-1,3)
    actual=np.array([verts.min(0),verts.max(0)])
    error=abs(actual-expected).max()
    assert error<.00005,(i,error,actual,expected)
    worst=max(worst,error)
print('Open CASCADE and IFC-Lite',len(dict(samples.values())),'sampled world bounds. Largest difference in mm',worst*1000)
