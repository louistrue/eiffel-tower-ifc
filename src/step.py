"""Small deterministic IFC4X3_ADD2 writer. Attribute positions come from EXPRESS."""
import math,uuid
from functools import lru_cache
import ifcopenshell as ifc
schema=ifc.ifcopenshell_wrapper.schema_by_name('IFC4X3_ADD2')

def guid(key):
    return ifc.guid.compress(uuid.uuid5(uuid.NAMESPACE_URL,'https://github.com/louistrue/eiffel-tower-ifc/v2/'+key).hex)

class Raw(str):pass
def enum(v):return Raw('.'+v+'.')
def value(v):
    if v is None:return '$'
    if isinstance(v,Raw):return v
    if isinstance(v,str):
        assert v.isascii() and '\n' not in v and len(v)<256,v
        return "'"+v.replace("'","''")+"'"
    if isinstance(v,float):
        assert math.isfinite(v)
        return ('%.10f'%v).rstrip('0')
    if isinstance(v,int):return str(v)
    return '('+','.join(map(value,v))+')'

@lru_cache(None)
def fields(cls):
    d=schema.declaration_by_name(cls)
    assert not d.is_abstract()
    return tuple(a.name() for a in d.all_attributes()),frozenset(a.name() for a in d.all_attributes() if not a.optional())

class File:
    def __init__(self,out):
        self.out=out
        self.count=0
        self.seen=set()
        out.write("""ISO-10303-21;
HEADER;
FILE_DESCRIPTION(('Eiffel Tower semantic reconstruction'),'2;1');
FILE_NAME('Eiffel.ifc','2026-12-19T00:00:00',('Eiffel study'),('louistrue'),'Eiffel semantic writer','IFC-Lite geometry pipeline','');
FILE_SCHEMA(('IFC4X3_ADD2'));
ENDSEC;
DATA;
""")
        self.zero=self.add('IfcCartesianPoint',(0.,0.,0.))
        self.axes=self.add('IfcAxis2Placement3D',self.zero,None,None)
        self.origin=self.add('IfcLocalPlacement',None,self.axes)
        self.identity=self.add('IfcCartesianTransformationOperator3D',None,None,self.zero,1.,None)
        ctx=self.add('IfcGeometricRepresentationContext',None,'Model',3,.000001,self.axes,None)
        self.body=self.add('IfcGeometricRepresentationSubContext','Body','Model',*[Raw('*')]*4,ctx,None,enum('MODEL_VIEW'),None)
        units=[self.add('IfcSIUnit',Raw('*'),enum(a+'UNIT'),None,enum(b)) for a,b in
               [('LENGTH','METRE'),('AREA','SQUARE_METRE'),('VOLUME','CUBIC_METRE'),('PLANEANGLE','RADIAN')]]
        self.project=self.root('IfcProject','project','Eiffel Tower | Interpretive reconstruction',
                               RepresentationContexts=[ctx],UnitsInContext=self.add('IfcUnitAssignment',units))
        self.site=self.root('IfcSite','site','Champ de Mars',ObjectPlacement=self.origin,CompositionType=enum('ELEMENT'))
        self.building=self.root('IfcBuilding','tower','Tour Eiffel',ObjectPlacement=self.origin,CompositionType=enum('ELEMENT'))
        self.relate('Aggregates','project',RelatingObject=self.project,RelatedObjects=[self.site])
        self.relate('Aggregates','site',RelatingObject=self.site,RelatedObjects=[self.building])
        self.levels={}
        self.styles={}
        self.directions={}
        self.materials={}

    def add(self,cls,*args):
        self.count+=1
        ref=Raw('#'+str(self.count))
        self.out.write(ref+'='+cls.upper()+value(args)+';\n')
        return ref

    def root(self,cls,key,name=None,**attrs):
        names,required=fields(cls)
        gid=guid(cls+'/'+key)
        assert gid not in self.seen,(cls,key)
        self.seen.add(gid)
        attrs.update(GlobalId=gid,Name=name)
        assert attrs.keys()<=set(names) and required<=attrs.keys(),(cls,attrs.keys()-set(names),required-attrs.keys())
        return self.add(cls,*(attrs.get(k) for k in names))

    def relate(self,kind,key,**attrs):
        return self.root('IfcRel'+kind,key,**attrs)

    def direction(self,v):
        k=tuple(round(float(x),10) for x in v)
        if k not in self.directions:self.directions[k]=self.add('IfcDirection',k)
        return self.directions[k]

    def place(self,o,z=None,x=None,parent=None):
        pt=self.add('IfcCartesianPoint',list(map(float,o)))
        axis=self.add('IfcAxis2Placement3D',pt,self.direction(z) if z else None,self.direction(x) if x else None)
        return self.add('IfcLocalPlacement',parent or self.origin,axis)

    def level(self,z):
        h,name=max((e for e in [(-8.,'Machinery'),(0.,'Esplanade'),(57.63,'First floor'),(115.73,'Second floor'),(276.13,'Summit')] if e[0]<=max(-8,z)))
        if h not in self.levels:
            self.levels[h]=self.root('IfcBuildingStorey',name,name,ObjectPlacement=self.place((0,0,h)),Elevation=h,CompositionType=enum('ELEMENT'))
        return self.levels[h]

    def geometry(self,v,t,color):
        pts=self.add('IfcCartesianPointList3D',v,None)
        faces=self.add('IfcTriangulatedFaceSet',pts,None,enum('T'),[(a+1,b+1,c+1) for a,b,c in t],None)
        if color not in self.styles:
            rgb=self.add('IfcColourRgb',None,*[int(color[i:i+2],16)/255 for i in (1,3,5)])
            alpha=.56 if color in ('#819ea4','#a3c3c5','#91b2b6','#709099','#6e8790') else 0.
            shade=self.add('IfcSurfaceStyleShading',rgb,alpha)
            self.styles[color]=self.add('IfcSurfaceStyle',color,enum('BOTH'),[shade])
        self.add('IfcStyledItem',faces,[self.styles[color]],None)
        return self.add('IfcShapeRepresentation',self.body,'Body','Tessellation',[faces])

    def pset(self,key,name,props):
        items=[self.add('IfcPropertySingleValue',n,None,Raw(t.upper()+'('+value(v)+')'),None) for n,t,v in props]
        return self.root('IfcPropertySet',key+'/'+name,name,HasProperties=items)

    def material(self,mat,spec):
        if mat not in self.materials:
            self.materials[mat]=self.add('IfcMaterial',mat,'Reconstruction hypothesis. No certified grade.',None)
        m=self.materials[mat]
        if not spec:return m
        key=(mat,spec)
        if key not in self.materials:
            kind,*dims=spec
            profile=self.add('Ifc'+kind+'ProfileDef',enum('AREA'),None,None,*dims)
            p=self.add('IfcMaterialProfile',None,None,m,profile,None,None)
            self.materials[key]=self.add('IfcMaterialProfileSet',mat,None,[p],None)
        return self.materials[key]
