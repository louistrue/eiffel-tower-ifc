"""Trim the ground finish around the inclined masonry plinths."""
from math import sqrt
from decks import subtract

def paving_piece(g,skin,name,color,x,y,w,h,low,high):
    corners=[(x+i*w/2,y+j*h/2) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    pieces=[corners]
    # Transform into the local radial and transverse axes. At the bedding
    # level use the largest cross-section through the thickness of the slab.
    for sx in (-1,1):
        for sy in (-1,1):
            if sx*x+w/2<40 or sy*y+h/2<40:
                continue
            c,s=sx/sqrt(2),sy/sqrt(2)
            def inward(q):
                a,b=q
                return (a*c+b*s,b*c-a*s)
            def outward(q):
                a,b=q
                return (a*c-b*s,b*c+a*s)
            parts=[[inward(p) for p in poly] for poly in pieces]
            for a in (44.9,57.9):
                for b in (44.9,57.9):
                    if abs(x-sx*a)>7.5+w/2 or abs(y-sy*b)>7.5+h/2:
                        continue
                    u,v=inward((sx*a,sy*b))
                    r=3.72-(low+.45)*.205
                    bounds=(u+2.62-.33*high-r,u+2.62-.33*low+r,v-r,v+r)
                    clipped=[]
                    for poly in parts:
                        if (max(t[0] for t in poly)<=bounds[0] or min(t[0] for t in poly)>=bounds[1]
                            or max(t[1] for t in poly)<=bounds[2] or min(t[1] for t in poly)>=bounds[3]):
                            clipped.append(poly)
                        else:
                            clipped.extend(subtract(poly,bounds))
                    parts=clipped
            if sx!=sy and abs(x-sx*51.4)<w/2+2 and abs(y-sy*51.4)<h/2+2:
                # Vertical return ropes rise through two floor slots per hydraulic pillar.
                u,v=inward((sx*51.4,sy*51.4))
                for offset in (-1.35,1.35):
                    slot=(u-.54,u-.36,v+offset-.18,v+offset+.18)
                    parts=[piece for poly in parts for piece in subtract(poly,slot)]
            pieces=[[outward(p) for p in poly] for poly in parts]
    for poly in pieces:
        clean=[]
        for j,b in enumerate(poly):
            a,d=poly[j-1],poly[(j+1)%len(poly)]
            if abs((b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]))>1e-7:
                clean.append(b)
        if len(clean)>=3:
            skin(g,name,color,[[(a,b,z) for a,b in clean] for z in (low,high)])
