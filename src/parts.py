"""Preserve fabrication identities before display batching. Coordinates are in metres."""
import collections, runpy, json, unicodedata
from geometry import Model, dist, frame, sub, unit
import tower

def plain(value):
    return unicodedata.normalize('NFKD',value.replace('Ø','D').replace('’',"'")).encode('ascii','ignore').decode().strip()

class Parts(Model):
    def __init__(self,layer,stream,detail=False):
        super().__init__(layer)
        self.out=stream
        self.detail=detail
        self.path=()
        self.serial=collections.Counter()
        self.spec=None
        self.previous=None
        self.pending=[]
        self.ports=None

    def rod(self,n,c,a,b,radius,sides=8):
        self.spec=('round',radius,dist(a,b),sides,a,unit(sub(b,a)),frame(a,b)[0])
        super().rod(n,c,a,b,radius,sides)
        self.spec=None

    def beam(self,n,c,p1,p2,width,depth=None):
        self.spec=('rectangle',width,depth or width,dist(p1,p2),p1,unit(sub(p2,p1)),frame(p1,p2)[0])
        super().beam(n,c,p1,p2,width,depth)
        self.spec=None

    def box(self,name,color,center,size,angle=0):
        from math import cos,sin
        self.spec=('rectangle',*size,sub(center,(0,0,size[2]/2)),(0,0,1),(cos(angle),sin(angle),0))
        super().box(name,color,center,size,angle)
        self.spec=None

    def flush(self):
        if not self.pending:return
        row=self.pending
        if self.layer=='Hydraulics' and not self.detail:
            rot=lambda p:(p[1],-p[0],p[2])
            row[5]=list(map(rot,row[5]))
            if row[7]:row[7]=(*row[7][:4],*map(rot,row[7][4:]))
            if row[8]:row[8]=list(map(rot,row[8]))
        print(json.dumps(row,separators=(',',':'),allow_nan=False),file=self.out)
        self.pending=[]

    def mesh(self,n,c,v,t):
        layer=self.layer
        zone,name=plain(self.zone),plain(n)
        if layer=='Decks' and ' / ' in name:zone,name=name.rsplit(' / ',1)
        if layer=='Site' and ' pillar ' in name:zone,name=name.split(' pillar ',1);zone+=' pillar'
        # These are tessellation sectors or strokes of a single physical piece.
        spans={'Ecrou hexagonal':6,'Ecrou de fond':6,'Etrier forge 20 mm':26,
               'Rondelle acier 100 mm':20,'Plaque basse de retenue':16,
               'Sabot en fonte / semelle percee':48,'Volute':12,'Palmettes':4,
               'Volute de console':15,'Angle roule':8,'Galet de chassis bandage':32,
               'Membrure cintree':2}
        span=spans.get(name,2 if name.endswith(' / L80') else 1)
        if layer=='Decks' and name.isupper():span=10000
        key=(layer,zone,self.path,name,c)
        if key!=self.previous or self.num>=span:
            self.flush()
            self.pending=[*key,[],[],self.spec if span==1 else None,self.ports]
            self.previous=key
            self.num=0
        off=len(self.pending[5])
        self.pending[5].extend(v)
        self.pending[6].extend((i+off,j+off,k+off) for i,j,k in t)
        self.num+=1

def generate(layer,stream,detail=False):
    g=Parts(layer,stream,detail)
    if detail=='Bearing':
        from shoes import bearing,caisson,axes,SEAT
        g.zone='Bearing study'
        bearing(g,0,0)
        p=axes(0,0,0)
        caisson(g,p(0,0,SEAT),p(0,0,3.82),True)
    elif detail=='Press':
        from hydraulics import Plant,EXITS
        class Local(Plant):
            def point(self,p):return p
            def box(self,name,color,p,size):self.g.box(name,color,p,size)
        g.zone='Press study'
        Local(g,0).press(1,EXITS[3:])
    elif detail=='Brasserie':
        from decks import Side,pavilion,frieze,NAMES
        s=Side(g,0,'Trocadero / ')
        pavilion(s,'MADAME BRASSERIE',57.63,38,-32.25,-24.2,5.08)
        frieze(s,35.345,54.20,57.63,NAMES[0].split())
    else:
        (getattr(tower,layer.lower()) if layer in ('Iron','Arches','Transport') else runpy.run_path(layer.lower()+'.py')['build'])(g)
    g.flush()
