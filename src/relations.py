from collections import defaultdict
from step import enum
from cabin_detail import moving

class Connections:
    def __init__(self,f):
        self.f=f
        self.groups=defaultdict(list)
        self.sets=defaultdict(lambda:defaultdict(list))
        self.kind={}
        self.pipes=defaultdict(list)
        self.pumps={}
        self.bearings={}
        self.chords={}
        self.ports=defaultdict(list)
        self.lifts={}
        self.faces={}
        self.bogies=defaultdict(list)

    def path(self,layer,zone,path,name,z):
        def wrap(kind,label):return [(kind,label,1,())]+path
        if layer=='Iron':return wrap('Panel',zone+' | Panel')
        if layer=='Arches':return wrap('Arch',zone)
        if layer=='Hydraulics' and name.startswith('Pompe Worthington /'):return wrap('Pump','Worthington duplex pump')
        if layer=='Transport' and zone in ('Pile 1','Pile 2','Pile 4'):
            return wrap('Lift',{'Pile 1':'North electric lift','Pile 2':'West hydraulic lift','Pile 4':'East hydraulic lift'}[zone])
        if layer=='Transport' and zone=='Duplex' and name in ('Ascenseur','Bandeau'):
            return wrap('Lift','Duolift '+('A' if z<200 else 'B'))
        if layer=='Drives' and zone.startswith('Sud /'):return wrap('Lift',zone)
        if layer=='Drives' and moving(layer,'Ouest '+name) and zone in ('Nord','Est','Ouest'):
            return wrap('Assembly',zone+' | Moving underframe')
        if layer=='Fasteners' and 'Joint' in zone:return wrap('Assembly',zone)
        if layer=='Site' and zone and name.startswith(('footing','caisson','foundation','bed concrete')):
            return wrap('Foundation',zone+' | Foundation')
        if path:return path
        if zone=='Bearing study':return wrap('Assembly','Chord fragment')
        if layer in ('Decks','Summit','Hydraulics','Cornice','Site','Drives','Transport','Steps'):
            if layer=='Site' and not zone:zone='Esplanade and gardens'
            return wrap('Assembly',(zone or layer)+' | '+max((a,b) for a,b in [(-100,'Basement'),(0,'Esplanade'),(57,'First'),(115,'Second'),(276,'Summit'),(291,'Broadcast')] if a<=z+.2)[1])
        return path

    def parent(self,obj,layer,zone,kind,title,index):
        self.kind[obj]=kind
        if kind=='Pump':self.pumps[zone]=obj
        if kind=='Bearing' and 'Sabot' in zone:self.bearings[zone[1],int(zone[-1])]=obj
        if kind=='Chord' and zone.endswith(' / 01'):self.chords[zone[1],index]=obj
        if kind=='Lift':self.lifts[title]=obj
        if (kind=='Panel' and int(zone[-2:])<=11) or (kind=='Bearing' and zone.startswith('P')):self.groups['Pillar '+zone[1]].append(obj)
        if kind=='Assembly' and title.endswith('Moving underframe'):self.bogies[zone].append(obj)
        if kind=='Lift' or layer=='Hydraulics' and kind in ('Pump','Assembly'):
            self.groups[self.system(zone)].append(obj)

    def system(self,zone):
        for a,b in [('Pile 1','North'),('Pile 2','West'),('Pile 4','East'),('Est','East'),('Nord','North'),('Ouest','West'),('Duplex','Duolift')]:
            if a in zone:return b+' transport'
        return zone+' transport'

    def part(self,obj,parent,layer,zone,name,ports,vertices):
        if self.kind.get(parent) in ('Anchor','Splice','Crossing','Face'):
            self.sets[parent][name].append(obj)
        if layer=='Drives' and zone in ('Est','Nord','Ouest','Duplex / traction'):
            self.groups[self.system(zone)].append(obj)
        if layer=='Hydraulics' and ports and name.startswith(('Refoulement','Aspiration','Alimentation','Retour vers','Collecteur','Conduite')):
            self.pipes[zone].append((obj,name,ports))
        if layer=='Hydraulics' and name.startswith('Coupleur hydraulique'):
            self.pipes[zone].append((obj,'Distributor',[]))

    def join(self,a,b,via=None):
        if via:
            self.f.relate('ConnectsWithRealizingElements',a+'/'+b,RelatingElement=a,RelatedElement=b,RealizingElements=via,ConnectionType='Modelled fastening')
        else:self.f.relate('ConnectsElements',a+'/'+b,RelatingElement=a,RelatedElement=b)

    def port(self,host,point,flow):
        key=str(host)+'/'+str(len(self.ports[host]))
        port=self.f.root('IfcDistributionPort',key,'Water | '+key,ObjectPlacement=self.f.place(point),
                  FlowDirection=enum(flow),PredefinedType=enum('PIPE'),SystemType=enum('USERDEFINED'),ObjectType='Hydraulic water')
        self.ports[host].append(port)
        return port

    def finish(self):
        for key,b in self.bearings.items():
            if key in self.chords:self.join(b,self.chords[key])
        for parent,parts in self.sets.items():
            def one(n):
                assert len(parts[n])==1,(parent,n,parts[n])
                return parts[n][0]
            if self.kind[parent]=='Anchor' and parts.get('Tirant ancre'):
                bolt=one('Tirant ancre')
                self.join(one('Plaque basse de retenue'),one('Etrier forge 20 mm'),[bolt,one('Ecrou de fond'),one('Ecrou hexagonal'),one('Rondelle acier 100 mm')])
                self.join(bolt,one('Filetage helicoidal'))
            if self.kind[parent]=='Crossing':
                a,b=parts['Gousset octogonal']
                self.join(a,b,[one('Axe de croisement')])
            if self.kind[parent]=='Splice':
                joint=one('Eclisse d about')
                face=self.sets[self.faces[parent]]
                for j,n in enumerate(('Tole gauche 18.5','Tole droite 18.5')):
                    row=[r for i,r in enumerate(parts['Rivet d eclisse']) if (i%4)//2==j]
                    assert len(row)==8
                    self.join(face[n][0],joint,row)
            if self.kind[parent]=='Face':
                for j,n in enumerate(['Tole gauche 18.5','Tole droite 18.5']):
                    self.join(one(n),parts['Corniere L100'][1-j],parts['Rivet de rive'][j::2])
        for zone,items in self.pipes.items():
            connections={}
            distributor=next(obj for obj,name,p in items if name=='Distributor')
            header=next(obj for obj,name,p in items if name.startswith('Collecteur'))
            ret=next(obj for obj,name,p in items if name.startswith('Retour vers'))
            for obj,name,points in items:
                targets=()
                if name.startswith('Refoulement'):targets=(self.pumps[zone],header)
                if name.startswith('Aspiration'):targets=(ret,self.pumps[zone])
                if name.startswith('Conduite'):targets=(header,distributor)
                if name.startswith('Alimentation'):targets=(distributor,)
                if name.startswith('Retour vers'):targets=(None,distributor)
                for j,host in enumerate(targets):
                    if host is None:continue
                    # Junctions inferred from authored routes. No flow simulation.
                    a,b=(obj,host) if j else (host,obj)
                    p=self.port(a,points[j],'SOURCEANDSINK')
                    q=self.port(b,points[j],'SOURCEANDSINK')
                    self.f.relate('ConnectsPorts',p+'/'+q,RelatingPort=p,RelatedPort=q)
            sys=self.f.root('IfcDistributionSystem',zone,zone+' water circuit',ObjectType='Hydraulic water',PredefinedType=enum('USERDEFINED'))
            self.f.relate('AssignsToGroup',zone,RelatedObjects=[self.pumps[zone]]+[a for a,_,_ in items],RelatingGroup=sys)
        for host,ports in self.ports.items():self.f.relate('Nests',str(host),RelatingObject=host,RelatedObjects=ports)
        for group,ids in self.groups.items():
            sys=self.f.root('IfcBuiltSystem',group,group,PredefinedType=enum('LOADBEARING' if group.startswith('Pillar') else 'TRANSPORT'))
            self.f.relate('AssignsToGroup',group,RelatedObjects=ids,RelatingGroup=sys)
