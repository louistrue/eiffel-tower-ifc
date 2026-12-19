"""Author typed occurrences from generator roles, independent of display batches."""
from parts import plain
from collections import defaultdict,Counter
from pathlib import Path
from hashlib import sha256
import json,sys
from step import File,enum
from semantics import source,parents,check,catalog
from representation import local,profile,quantities,shape
from cabin_detail import moving
from relations import Connections

layers='Site Iron Arches Decks Summit Transport Steps Drives Fasteners Hydraulics Cornice'.split()

def digest(data):return sha256(str(data).encode()).hexdigest()[:32]

class Tower(File):
    def __init__(self,out,study):
        super().__init__(out)
        self.study=study
        self.types={}
        self.reps={}
        self.assemblies={}
        self.counts=Counter()
        self.classes=Counter()
        self.numbers=Counter()
        self.rel=defaultdict(list)
        self.evidence={}
        self.network=Connections(self)
        self.triangles=0

    def product(self,key,label,code,placement,layer,proof,material=None,geom=None,props=None):
        cls,typ,pre=code
        signature=(typ,pre,label,material,proof,geom[-1] if geom else (key if cls not in ('IfcDoor','IfcFurniture') else layer))
        token=digest(signature)
        if token not in self.types:
            rep=None
            spec=None
            if geom:
                v,t,color,spec,ident=geom
                if ident not in self.reps:
                    self.reps[ident]=self.add('IfcRepresentationMap',self.axes,self.geometry(v,t,color))
                rep=self.reps[ident]
            if proof not in self.evidence:
                self.evidence[proof]=self.pset(proof,'Eiffel_HistoricalEvidence',[
                  ('SourceRegister','IfcLabel',proof),('EvidenceStatus','IfcLabel','Interpretive reconstruction'),
                  ('DimensionBasis','IfcLabel','Model geometry, includes estimates'),
                  ('VerifiedAsBuilt','IfcBoolean',enum('F'))])
            psets=[self.evidence[proof]]
            opts=dict(PredefinedType=enum(pre),HasPropertySets=psets,Tag=token)
            if pre=='USERDEFINED':opts['ElementType']=label
            if typ=='IfcFurnitureType':opts['AssemblyPlace']=enum('NOTDEFINED')
            if typ=='IfcDoorType':opts['OperationType']=enum('DOUBLE_DOOR_SLIDING' if label.startswith('Cabin sliding pair') else 'NOTDEFINED')
            if typ=='IfcWindowType':opts['PartitioningType']=enum('NOTDEFINED')
            if spec:
                dims=[('ModelledRadius',float(spec[1])),('ModelledLength',float(spec[2]))] if spec[0]=='round' else list(zip(('LocalX','LocalY','LocalZ'),map(float,spec[1:4])))
                psets.append(self.pset(token,'Eiffel_Fabrication',[(n,'IfcLengthMeasure',d) for n,d in dims]))
            if pre=='ANCHORBOLT' and label=='Tirant ancre':opts.update(NominalDiameter=.138,NominalLength=7.348)
            if rep:opts['RepresentationMaps']=[rep]
            ty=self.root(typ,token,label+' | '+token[:10],**opts)
            if material and material!='Unspecified':
                mat=self.material(material,profile(cls,spec))
                self.rel['Material',mat].append(ty)
            self.types[token]=(ty,rep)
        ty,rep=self.types[token]
        attrs=dict(ObjectPlacement=placement,Representation=shape(self,rep),Tag=layer+'-'+key)
        if props:attrs.update(props)
        obj=self.root(cls,key,label,**attrs)
        self.rel['Type',ty].append(obj)
        if token not in self.numbers:self.rel['Source',proof].append(ty)
        self.numbers[token]+=1
        self.classes[cls,pre]+=1
        return obj

    def add_part(self,row):
        layer,zone,path,name,color,vertices,t,spec,ports=row
        if self.study=='Carriage' and not moving(layer,zone+' '+name):return
        if self.study=='Anchor-nuts' and name!='Ecrou hexagonal':return
        proof=source(layer,zone)
        code,mat=catalog[layer,name]
        loc,v,h=local(vertices,t,spec)
        z=min(p[2] for p in vertices)
        key=(self.study if self.study in ('Bearing','Press','Brasserie') else 'tower',layer,zone)
        parents_path=self.network.path(layer,zone,path,name,z)
        parent=None
        for kind,title,index,params in parents_path:
            key=(*key,kind,title,index)
            if key not in self.assemblies:
                props={}
                if kind=='Flight':
                    count,rise,run=params
                    props=dict(NumberOfRisers=count,NumberOfTreads=count,RiserHeight=rise,TreadLength=run)
                label=plain(title)+' '+str(index)
                assembly=self.product(digest(key),label,check('Ifc'+parents[kind]),self.origin,layer,proof,props=props)
                if kind=='Splice':self.network.faces[assembly]=parent
                self.assemblies[key]=assembly
                if kind=='Lift' and self.study!='Carriage':
                    z=115.73 if zone=='Duplex' else 0
                self.attach(assembly,parent,layer,z,zone)
                self.network.parent(assembly,layer,zone,kind,title,index)
            parent=self.assemblies[key]
        self.counts[key,name]+=1
        tag=digest((key,name,self.counts[key,name]))
        ident=(h,color)
        obj=self.product(tag,name,code,self.place(*loc),layer,proof,mat,(v,t,color,spec,ident))
        self.attach(obj,parent,layer,z,zone)
        self.network.part(obj,parent,layer,zone,name,ports,vertices)
        quantities(self,tag,obj,code[0],v,t,spec)
        self.triangles+=len(t)

    def attach(self,obj,parent,layer,z,zone):
        if parent:self.rel['Parent',parent].append(obj)
        else:
            target=self.site if layer=='Site' and not zone else self.level(z+.5)
            self.rel['Level',target].append(obj)

    def finish(self):
        self.network.finish()
        if self.study!='Carriage':
            for title,obj in self.network.lifts.items():
                heights=[276.13] if title.startswith('Duolift') else [57.63,115.73]
                for height in heights:
                    self.rel['Reference',self.level(height)].append(obj)
        if self.levels:self.relate('Aggregates','building',RelatingObject=self.building,RelatedObjects=list(self.levels.values()))
        for (kind,key),items in self.rel.items():
            rid=kind+str(key)
            if kind=='Type':self.relate('DefinesByType',rid,RelatedObjects=items,RelatingType=key)
            elif kind=='Parent':self.relate('Aggregates',rid,RelatingObject=key,RelatedObjects=items)
            elif kind=='Material':self.relate('AssociatesMaterial',rid,RelatedObjects=items,RelatingMaterial=key)
            elif kind=='Level':self.relate('ContainedInSpatialStructure',rid,RelatedElements=items,RelatingStructure=key)
            elif kind=='Reference':self.relate('ReferencedInSpatialStructure',rid,RelatedElements=items,RelatingStructure=key)
            elif kind=='Source':
                refs={'Plate VI':'06','Plate VII':'07','Lower lattice':'09'}
                link=('https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_'+refs[key]+'.jpg' if key in refs else
                    'https://github.com/louistrue/eiffel-tower-ifc/blob/v2.0.0/docs/'+('Sources/cars.md' if key=='Lift study' else 'REVIEW.md'))
                doc=self.add('IfcDocumentReference',link,key,key,'Context reference. Individual details are inferred.',None)
                self.relate('AssociatesDocument',rid,RelatedObjects=items,RelatingDocument=doc)
        self.out.write('ENDSEC;\nEND-ISO-10303-21;\n')
        print(self.study,self.count,'entities',sum(self.classes.values()),'products',len(self.types),'types',len(self.reps),'maps',self.triangles,'triangles',flush=True)

def export(dest):
    study=Path(dest).stem
    if study=='Eiffel':files=layers
    elif study=='Carriage':files=['Transport','Drives']
    elif study=='Anchor-nuts':files=['Fasteners']
    else:files=[study.replace('Summit-study','Summit')]
    with open(dest,'w',buffering=1048576) as out:
        f=Tower(out,study)
        for layer in files:
            with open(layer+'.parts') as inp:
                for line in inp:f.add_part(json.loads(line))
        f.finish()
        if study=='Eiffel':
            with open('classes.tsv','w') as log:
                print('Class','PredefinedType','Occurrences',sep='\t',file=log)
                for (c,p),n in sorted(f.classes.items()):print(c,p,n,sep='\t',file=log)
if __name__=='__main__':
    for dest in sys.argv[1:]:export(dest)
