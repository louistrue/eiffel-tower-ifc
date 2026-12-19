from scopes import group
"""Lower pillar box lattice, based on the description accompanying plate IX."""
from geometry import add, sub, mul, unit, cross, dist, lerp, prism
from math import radians, tan

def box_lattice(g,name,color,A,B,face):
    with group(g,"Lattice",name):
     axis=unit(sub(B,A))
     across=unit(cross(face,axis))
     normal=cross(axis,across)
     pitch=.72/tan(radians(43))
     count=max(1,round(dist(A,B)/pitch))
     def point(t,u,v):
         return add(lerp(A,B,t),add(mul(across,u),mul(normal,v)))
     # Four angle chords. Both leaves are rectangular extrusions with
     # non-overlapping interiors. Vertical faces have double lacing.
     for i in (-1,1):
         for j in (-1,1):
             for u,v,w,d in ((.36,.395,.08,.01),(.395,.355,.01,.07)):
                 vertices=[point(t,i*u+x*w/2,j*v+y*d/2)
                           for t in (0,1) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]
                 g.mesh(name+' / L80',color,vertices,prism(4))
     for j in (-1,1):
         for index in range(count):
             a=index/count
             b=(index+1)/count
             for i in (-1,1):
                 v=j*(.39+.012*i)
                 g.beam(name+' / treillis double',color,point(a,.36*i,v),point(b,-.36*i,v),.045,.026)
             i=(-1)**index
             g.beam(name+' / treillis simple',color,point(a,j*.39,.36*i),point(b,j*.39,-.36*i),.045,.026)

def base_girder(g,A,B,E,F,face,height,color):
    """Double-wall foot girder, plate X. Heights measured in the developed face."""
    across=unit(sub(E,A))
    up=cross(face,across)
    h=height/abs(sum(x*y for x,y in zip(up,sub(B,A))))
    def p(t,z,d):
        return add(lerp(lerp(A,B,h*z),lerp(E,F,h*z),t),mul(face,d))
    bays=round(dist(E,A)/height*1.65)
    for side in (-1,1):
        d=.35*side
        for z in (0,1):
            g.beam('Semelle 200 x 9',color,p(0,z,d),p(1,z,d),.009,.2)
            g.beam('Corniere de semelle',color,p(0,z,d-.04*side),p(1,z,d-.04*side),.08,.012)
        for i in range(bays):
            for s in (-1,1):
                v=d+.025*s
                g.beam('Treillis de pied 70',color,p(i/bays,(1-s)/2,v),p((i+1)/bays,(1+s)/2,v),.07,.035)
    for z in (0,1):
        for i in range(bays*2):
            a=i/(2*bays)
            b=(i+1)/(2*bays)
            g.beam('Entretoise de parois',color,p(a,z,-.35),p(a,z,.35),.033,.007)
            g.beam('Treillis en N',color,p(a,z,-.35),p(b,z,.35),.045,.015)
    return lerp(A,B,h),lerp(E,F,h)
