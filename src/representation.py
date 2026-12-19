"""Canonical part coordinates. Never use colour or a role alone to match geometry."""
from geometry import sub,cross
from step import enum
from hashlib import sha256

def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def local(vertices,triangles,spec):
    if spec:
        origin,z,x=spec[4:]
        axes=(x,cross(z,x),z)
        v=[tuple(round(dot(sub(p,origin),a),8)+0. for a in axes) for p in vertices]
    else:
        origin=vertices[0]
        z=x=None
        v=[tuple(round(c-o,8)+0. for c,o in zip(p,origin)) for p in vertices]
    digest=sha256(repr((v,triangles)).encode()).hexdigest()
    return (origin,z,x),v,digest

def profile(cls,spec):
    if cls not in ('IfcMember','IfcBeam','IfcColumn') or not spec:return
    return ('Rectangle',round(spec[1],8),round(spec[2],8)) if spec[0]=='rectangle' else ('Circle',round(spec[1],8))

def quantities(f,key,obj,cls,v,t,spec):
    if cls not in ('IfcMember','IfcColumn','IfcBeam','IfcSlab','IfcPlate','IfcRailing'):return
    quantities=[]
    if cls!='IfcRailing':
        volume=sum(dot(v[a],cross(v[b],v[c])) for a,b,c in t)/6.
        assert volume>0,(key,volume)
        quantities.append(f.add('IfcQuantityVolume','NetVolume',None,None,volume,None))
    if spec and cls in ('IfcMember','IfcBeam','IfcColumn','IfcRailing'):
        length=spec[3] if spec[0]=='rectangle' else spec[2]
        quantities.append(f.add('IfcQuantityLength','Length',None,None,float(length),None))
    if quantities:
        q=f.root('IfcElementQuantity',key,'Qto_'+cls[3:]+'BaseQuantities',MethodOfMeasurement='Reconstructed mesh, per occurrence',Quantities=quantities)
        f.relate('DefinesByProperties',key,RelatedObjects=[obj],RelatingPropertyDefinition=q)

def shape(f,rep):
    if rep is None:return
    item=f.add('IfcMappedItem',rep,f.identity)
    sr=f.add('IfcShapeRepresentation',f.body,'Body','MappedRepresentation',[item])
    return f.add('IfcProductDefinitionShape',None,None,[sr])
