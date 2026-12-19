from scopes import group
"""Architectural geometry for the first and both second-floor levels."""
from math import ceil, cos, hypot, pi, sin

IRON = '#694c39'
DARK = '#49372e'
EDGE = '#8a6a50'
GOLD = '#dbaf60'
RED = '#923d34'
RED_DARK = '#6e302b'
TRIM = '#333335'
GLASS = '#819ea4'
GLASS_LIGHT = '#a3c3c5'
PAVING = ('#87817a', '#8e8880', '#958e85', '#827d77')
OAK = '#9f7956'
CREAM = '#ded3bd'
LIGHT = '#f8de9c'

FACES = ('Trocadero', 'Grenelle', 'Ecole Militaire', 'Paris')
NAMES = (
    'SEGUIN LALANDE TRESCA PONCELET BRESSE LAGRANGE BELANGER CUVIER LAPLACE DULONG CHASLES LAVOISIER AMPERE CHEVREUL FLACHAT NAVIER LEGENDRE CHAPTAL',
    'JAMIN GAY-LUSSAC FIZEAU SCHNEIDER LECHATELIER BERTHIER BARRAL DE-DION GOUIN JOUSSELIN BROCA BECQUEREL CORIOLIS CAIL TRIGER GIFFARD PERRIER STURM',
    'CAUCHY BELGRAND REGNAULT FRESNEL DE-PRONY VICAT EBELMEN COULOMB POINSOT FOUCAULT DELAUNAY MORIN HAUY COMBES THENARD ARAGO POISSON MONGE',
    'PETIET DAGUERRE WURTZ LE-VERRIER PERDONNET DELAMBRE MALUS BREGUET POLONCEAU DUMAS CLAPEYRON BORDA FOURIER BICHAT SAUVAGE PELOUZE CARNOT LAME',
)
# Each string describes a continuous stroke on a 3 x 5 grid read top to bottom.
FONT = {
    'A': ('c312e', '68'), 'B': ('c01576', '78bdc'),
    'C': ('2139de',), 'D': ('c015bdc',),
    'E': ('20ce', '68'), 'F': ('20c', '68'), 'G': ('2139db87',),
    'H': ('0c', '2e', '68'), 'I': ('02', '1d', 'ce'), 'J': ('02bc9',),
    'K': ('0c', '26e'), 'L': ('0ce',), 'M': ('c072e',), 'N': ('c0e2',),
    'O': ('15bd931',), 'P': ('c02586',), 'Q': ('15bd931', '7e'),
    'R': ('c02586', '6e'), 'S': ('2068ec',), 'T': ('02', '1d'),
    'U': ('09db2',), 'V': ('0d2',), 'W': ('0c7e2',),
    'X': ('0e', '2c'), 'Y': ('072', '7d'), 'Z': ('02ce',),
    '-': ('68',), '1': ('31d', 'ce'), '2': ('0286ce',),
    '5': ('2068ec',), '8': ('026ec802',), ' ': (),
}


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


class Side:
    """Local x reads left-to-right when viewed from outside; local y is inward."""

    def __init__(self, g, side, prefix):
        self.g = g
        self.side = side
        self.prefix = prefix

    def point(self, p):
        x, y, *z = p
        xy = ((x, -y), (y, x), (-x, y), (-y, -x))[self.side]
        return (*xy, *z)

    def box(self, name, color, p, size, angle=0):
        self.g.box(self.prefix + name, color, self.point(p), size,
                   self.side * pi / 2 - angle)

    def beam(self, name, color, a, b, width, depth=None):
        self.g.beam(self.prefix + name, color, self.point(a), self.point(b), width, depth)

    def rod(self, name, color, a, b, radius, sides=8):
        self.g.rod(self.prefix + name, color, self.point(a), self.point(b), radius, sides)

    def prism(self, name, color, xy, bottom, top):
        n = len(xy)
        vertices = [self.point((x, y, z)) for z in (bottom, top) for x, y in xy]
        faces = [(0, j + 1, j) for j in range(1, n - 1)]
        faces += [(n, n + j, n + j + 1) for j in range(1, n - 1)]
        for j in range(n):
            k = (j + 1) % n
            faces.extend(((j, k, k + n), (j, k + n, j + n)))
        self.g.mesh(self.prefix + name, color, vertices, [(a, c, b) for a, b, c in faces])

    def panel(self, name, color, corners, thickness=.04):
        a, b, c, d = corners
        u = tuple(y - x for x, y in zip(a, b))
        v = tuple(y - x for x, y in zip(a, d))
        normal = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        shift = [t * thickness / hypot(*normal) / 2 for t in normal]
        vertices = [self.point(tuple(t + sign * s for t, s in zip(p, shift)))
                    for sign in (-1, 1) for p in corners]
        faces = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7)]
        for j in range(4):
            k = (j + 1) % 4
            faces.extend(((j, k, k + 4), (j, k + 4, j + 4)))
        self.g.mesh(self.prefix + name, color, vertices, [(a, c, b) for a, b, c in faces])


def clip(poly, axis, limit, sign):
    result = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        da, db = (a[axis] - limit) * sign, (b[axis] - limit) * sign
        if da >= 0:
            result.append(a)
        if (da < 0 < db) or (db < 0 < da):
            result.append(lerp(a, b, da / (da - db)))
    return result


def subtract(poly, rect):
    x0, x1, y0, y1 = rect
    for axis, limit, sign in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        outside = clip(poly, axis, limit, -sign)
        if len(outside) >= 3:
            yield outside
        poly = clip(poly, axis, limit, sign)
        if len(poly) < 3:
            return


def slabs(s, name, poly, cuts, z, depth, color):
    polygons = [poly]
    for cut in cuts:
        polygons = [piece for p in polygons for piece in subtract(p, cut)]
    for p in polygons:
        area = sum(a[0]*b[1] - b[0]*a[1] for a, b in zip(p, p[1:] + p[:1]))
        if abs(area) > 1e-7:
            # Clipping may leave collinear vertices on a cap.
            clean = []
            for j, b in enumerate(p):
                a, c = p[j-1], p[(j+1) % len(p)]
                if abs((b[0]-a[0])*(c[1]-b[1]) - (b[1]-a[1])*(c[0]-b[0])) > 1e-8:
                    clean.append(b)
            s.prism(name, color, clean if area > 0 else clean[::-1], z-depth, z)


def band(s, name, outside, inside, cuts, z, depth, color):
    for i, (a, b, c, d) in enumerate(zip(outside, outside[1:], inside[1:], inside)):
        finish = color[i % len(color)] if isinstance(color, tuple) else color
        slabs(s, name, [a, b, c, d], cuts, z, depth, finish)


def label(s, text, x, y, z, height, color=GOLD, outward=True, max_width=99):
    advance = min(height * .70, max_width / len(text))
    direction = -1 if outward else 1

    def node(index, j):
        col, row = index % 3, index // 3
        offset = (j - (len(text)-1)/2) * advance + (col-1)*advance*.35
        return x + offset * direction, y, z + height * (.5 - row/4)

    for j, char in enumerate(text):
        seen=set()
        for stroke in FONT[char]:
            indices = [int(k, 16) for k in stroke]
            for a, b in zip(indices, indices[1:]):
                key=tuple(sorted((a,b)))
                if key in seen:continue
                seen.add(key)
                s.beam(text, color, node(a, j), node(b, j), height*.082, height*.065)


def rail(s, name, path, z, height=1.16, style='iron'):
    with group(s.g,"Rail",s.prefix+name):
     for a, b in zip(path, path[1:]):
         width = hypot(b[0]-a[0], b[1]-a[1])
         count = max(1, ceil(width / (1.47 if style == 'glass' else 1.65)))
         for i in range(count):
             p, q = lerp(a, b, i/count), lerp(a, b, (i+1)/count)
             s.beam(name+' coping', EDGE, (*p, z+height), (*q, z+height), .09, .065)
             s.beam(name+' shoe', DARK, (*p, z+.12), (*q, z+.12), .075, .065)
             if not hasattr(s,'standards'):s.standards=set()
             if (p,z,height) not in s.standards:
                 s.standards.add((p,z,height))
                 s.box(name+' base plate', DARK, (*p, z+.035), (.17, .17, .07))
                 s.beam(name+' standard', IRON, (*p, z+.05), (*p, z+height), .075)
             if style == 'glass':
                 t, u = lerp(p, q, .025), lerp(p, q, .975)
                 s.panel(name+' laminated screen', GLASS_LIGHT,
                         [(*t, z+.13), (*u, z+.13), (*u, z+height-.06), (*t, z+height-.06)], .025)
             else:
                 spacing = .245 if style == 'screen' else .20
                 pickets = max(2, ceil(width / count / spacing))
                 for j in range(1, pickets):
                     r = lerp(p, q, j/pickets)
                     s.beam(name+' picket', IRON, (*r, z+.13), (*r, z+height-.04), .026)
                 if style == 'screen':
                     for j in range(1, 7):
                         level = z + .17 + j*(height-.25)/7
                         s.beam(name+' screen wire', EDGE, (*p, level), (*q, level), .012)
                 else:
                     for low, high in ((.74,.98),(.98,.74)):
                         s.beam(name+' diagonal ornament', EDGE,
                                (*p, z+low), (*q, z+high), .028)
     s.beam(name+' end standard', IRON, (*path[-1], z), (*path[-1], z+height), .075)


def frieze(s, half, span, z, names=None):
    y = -half+.085
    depth = .70 if names else .68
    s.box('fascia plate', IRON, (0,y,z-depth/2+.025), (span,.17,depth))
    for h in (-depth+.075, .01, .102 if names else .095):
        s.box('fascia moulding', EDGE, (0,y-.035,z+h), (span,.23,.066))
    count = len(names) if names else 16
    pitch = span / count
    for i in range(count):
        x = -span/2 + (i+.5)*pitch
        if names:
            label(s, names[count-1-i], x, -half-.011, z-.30, .40, max_width=pitch-.38)
        else:
            for a, b in (((x-.25,y-.105,z-.35),(x,y-.105,z-.13)),
                         ((x,y-.105,z-.13),(x+.25,y-.105,z-.35)),
                         ((x+.25,y-.105,z-.35),(x,y-.105,z-.55)),
                         ((x,y-.105,z-.55),(x-.25,y-.105,z-.35))):
                s.beam('fascia lozenge', EDGE, a, b, .043)
        for h in (-.56,):
            a = (x-pitch/2+.08, -half+.003, z+h)
            s.rod('fascia rivet', EDGE, a, (a[0], a[1]-.043, a[2]), .033, 6)


def bench(s, x, y, z):
    for dx in (-.70,.70):
        s.box('bench end frame', DARK, (x+dx,y,z+.23), (.08,.57,.46))
    for dy in (-.21,-.075,.075,.21):
        s.box('bench seat slat', OAK, (x,y+dy,z+.48), (1.82,.105,.055))
    for h in (.72,.84):
        s.box('bench back slat', OAK, (x,y+.24,z+h), (1.82,.065,.078))
    for dx in (-.70,.70):
        s.box('bench back upright', DARK, (x+dx,y+.25,z+.66), (.055,.055,.43))


def viewer(s, x, y, z):
    s.rod('telescope plinth', DARK, (x,y,z), (x,y,z+.11), .20, 10)
    s.rod('telescope pedestal', IRON, (x,y,z+.11), (x,y,z+1.13), .074)
    s.rod('telescope housing', EDGE, (x,y+.22,z+1.20), (x,y-.24,z+1.35), .13, 10)
    s.rod('telescope objective', TRIM, (x,y-.24,z+1.35), (x,y-.27,z+1.36), .10, 10)


def lamppost(s, x, y, z):
    s.rod('lamp base', IRON, (x,y,z), (x,y,z+.23), .13)
    s.rod('lamp post', DARK, (x,y,z+.23), (x,y,z+2.15), .052)
    s.box('lantern glass', LIGHT, (x,y,z+2.29), (.22,.22,.30))
    for dx in (-.12,.12):
        for dy in (-.12,.12):
            s.box('lantern corner', DARK, (x+dx,y+dy,z+2.29), (.023,.023,.32))
    s.box('lantern cap', IRON, (x,y,z+2.46), (.32,.32,.07))


def chair(s, x, y, z, angle, color):
    def place(dx, dy, h):
        return x+dx*cos(angle)-dy*sin(angle), y+dx*sin(angle)+dy*cos(angle), z+h

    with group(s.g,"Chair","Dining chair"):
     s.box('chair pedestal', DARK, place(0,0,.22),(.085,.085,.44),angle)
     s.box('chair pedestal foot', DARK, place(0,0,.025),(.31,.31,.05),angle)
     s.box('chair cushion', color, place(0,0,.46), (.43,.43,.08), angle)
     s.box('chair back', color, place(0,.20,.69), (.42,.068,.39), angle)


def table(s, x, y, z, formal):
    with group(s.g,"Table","Dining table"):
     s.rod('table pedestal', DARK, (x,y,z+.08), (x,y,z+.74), .065)
     s.rod('table foot', DARK, (x,y,z), (x,y,z+.08), .25)
     s.rod('table top', CREAM if formal else OAK,
           (x,y,z+.73), (x,y,z+.79), .46, 12)
    for sign, angle in ((1,0),(-1,pi)):
        chair(s,x,y+sign*.72,z,angle,'#78554a' if formal else RED_DARK)
        if formal:
            s.rod('place setting', '#f6eee1', (x,y+sign*.23,z+.79),
                  (x,y+sign*.23,z+.812), .12, 10)
            s.rod('stem glass', GLASS_LIGHT, (x+.17,y+sign*.22,z+.79),
                  (x+.17,y+sign*.22,z+.91), .025, 6)


def counter(s, name, x, y, z, width, color, macarons=False):
    s.box(name+' cabinet', color, (x,y,z+.47), (width,.73,.94))
    s.box(name+' worktop', OAK, (x,y,z+.96), (width+.08,.84,.055))
    s.box(name+' display', GLASS, (x,y,z+1.195), (width-.17,.51,.42))
    for i in range(2):
        h = z+1.06+i*.15
        s.box(name+' shelf', CREAM, (x,y,h), (width-.22,.48,.024))
        for j in range(0,int((width-.32)/.18)+1,1 if macarons else 3):
            col = ('#b7798c','#d7b568','#8a9a70','#c38260')[j%4] if macarons else '#9a6948'
            s.rod(name+' display goods', col,
                  (x-width/2+.16+j*.18,y-.18,h+.012),
                  (x-width/2+.16+j*.18,y-.18,h+.067), .045, 6)


def pavilion(s, kind, z, length, outer, inner, height):
    """Faceted inward-leaning curtain wall, with open ground-floor entrances."""
    n = 18
    xs = [-length/2 + i*length/n for i in range(n+1)]
    base = [(x, inner + 1.35*(x/(length/2))**2, z+.05) for x in xs]
    crown = [(x*.97, y+.95, z+height+.42*(1-abs(x)/(length/2)))
             for x,y,_ in base]
    back = [(x*.97, outer+.45, top-.27) for x,_,top in crown]
    for i in range(n):
        a,b,c,d = base[i],base[i+1],crown[i+1],crown[i]
        s.panel('folded roof', RED if i%3 else RED_DARK, [d,c,back[i+1],back[i]], .20)
        s.beam('standing roof seam', RED_DARK, d, back[i], .075)
        s.beam('diagonal curtain mast', TRIM, a, d, .098)
        s.beam('top fascia', RED, d,c,.30,.20)
        s.beam('curtain transom', TRIM,lerp(a,d,.49),lerp(b,c,.49),.085)
        for low,high in ((0,.49),(.49,.94)):
            if low == 0 and i in (4, 13):
                continue
            s.panel('faceted glazing', GLASS if i%3 else '#709099',
                    [lerp(a,d,low),lerp(b,c,low),lerp(b,c,high),lerp(a,d,high)],.037)
        low_a,low_b = (xs[i],outer,z+.05),(xs[i+1],outer,z+.05)
        s.panel('city-side glazing', '#6e8790', [low_a,low_b,back[i+1],back[i]], .04)
        s.beam('city-side mullion', TRIM, low_a,back[i],.10)
        s.beam('ceiling light strip', LIGHT, (a[0],outer+1.2,z+height-.28),
               (b[0],outer+1.2,z+height-.28), .045)
    for i in (0,n):
        p = (xs[i],outer,z+.05)
        s.panel('folded red end wall',RED,[p,base[i],crown[i],back[i]],.18)
        s.beam('end wall cap',RED_DARK,crown[i],back[i],.15)
    s.box('interior finish', OAK, (0,(outer+inner)/2,z+.025), (length,inner-outer,.05))
    s.box('entry sign panel', RED_DARK, (0,inner+1.03,z+2.85),(7,.12,.55))
    for x in (-2.35,2.35):
        s.beam('sign support',TRIM,(x,inner+.35,z+2.85),(x,inner+1.02,z+2.85),.08)
    label(s,kind,0,inner+1.093,z+2.85,.31,CREAM,outward=False,max_width=6.5)
    if kind == 'MADAME BRASSERIE':
        for x in range(-15,16,3):
            for y in (outer+2.0,inner-2.0):
                table(s,x,y,z+.05,True)
        mezz = z+2.52
        s.box('brasserie dining mezzanine', OAK, (0,outer+1.35,mezz-.10),
              (length-2,2.70,.20))
        for x in (-17.5,-13.5,-7.5,-1.5,4.5,10.5,16.5):
            s.box('brasserie gallery column',TRIM,(x,outer+2.58,z+1.18),(.12,.12,2.33))
        for i in range(15):
            h=(mezz-z-.05)*(i+1)/15
            s.box('brasserie stair tread',OAK,(17.62,outer+6.32-i*.25,z+.05+h-.04),(1.04,.27,.08))
        for x in (17.14,18.10):
            for h in (-.06,1.04):
                s.beam('brasserie staircase',TRIM,(x,outer+6.42,z+.14+h),(x,outer+2.68,mezz+h),.09)
            for i in range(0,15,3):
                h=(mezz-z-.05)*(i+1)/15
                s.beam('stair baluster',TRIM,(x,outer+6.32-i*.25,z+h-.05),(x,outer+6.32-i*.25,z+h+1.06),.039)
        rail(s,'brasserie mezzanine guard',[(-length/2+1,outer+2.62),(17.02,outer+2.62)],
             mezz,1.04,'glass')
        for x in range(-16,17,4):
            table(s,x,outer+1.36,mezz,True)
        for x in (-11,0,11):
            counter(s,'service station',x,(outer+inner)/2,z+.05,2.3,RED_DARK)
    elif kind == 'PAVILLON FERRIE':
        for x in (-12,-8,-4,0,4,8,12):
            table(s,x,inner-2.4,z+.05,False)
        for x in (-12,-4,4,12):
            counter(s,'Ferrié café and shop',x,outer+1.7,z+.05,3.2,RED_DARK)
        mezz = z+2.80
        s.box('Ferrié exhibition mezzanine', TRIM,(0,outer+1.3,mezz-.10),(length-2,2.55,.20))
        for x in (-16,-8,0,8,16):
            s.box('Ferrié gallery column',TRIM,(x,outer+2.44,z+1.33),(.12,.12,2.57))
        for x in (-7,0,7):
            s.box('immersive projection screen', '#c7d6d3', (x,outer+.38,mezz+.90),(5.85,.10,1.8))
        rail(s,'Ferrié mezzanine guard',[(-length/2+1,outer+2.58),(length/2-1,outer+2.58)],mezz,1.02,'glass')
        for y in (outer+2.73,outer+3.79):
            s.beam('Ferrié stringer',IRON,(length/2-5.12,y,z+.025),(length/2-1.12,y,mezz-.14),.14)
        for j in range(16):
            h = (mezz-z)*(j+1)/16
            s.box('Ferrié mezzanine tread', OAK, (length/2-5+j*.25,outer+3.26,z+h-.05),(.25,1.2,.10))
        s.box('Ferrié mezzanine stair landing', OAK, (length/2-.78,outer+2.65,mezz-.08),(.85,1.30,.16))
    else:
        s.box('event stage', OAK, (length/2-3,(outer+inner)/2,z+.18),(4.7,inner-outer-1.1,.36))
        s.box('event backdrop', RED_DARK,(length/2-.8,(outer+inner)/2,z+1.65),(.16,inner-outer-1.3,2.65))
        for j in range(22):
            for row in range(5):
                chair(s,-16+j*1.23,outer+1.05+row*1.30,z+.05,pi/2,RED_DARK)


def first(g):
    z, half = 57.63, 35.345
    # The small transition segments at each end form the chamfered void corners.
    xs = [-16.55,-13.65] + [i*.65 for i in range(-20,21)] + [13.65,16.55]
    inner = [(x,-(16.55 if abs(x)>16 else 18.45-1.10*(x/13.65)**2)) for x in xs]
    rim = [(x*(1+1.62/16.55),y*(1+1.62/16.55)) for x,y in inner]
    outside = [(x/16.55*half,-half) for x in xs]
    cuts = [(-34.48,-19.48,-34.48,-19.48),(19.48,34.48,-34.48,-19.48)]
    for i, face in enumerate(FACES):
        s = Side(g,i,'First / '+face+' / ')
        band(s,'promenade deck',outside,rim,cuts,z,.36,PAVING)
        for j,(a,b,c,d) in enumerate(zip(rim,rim[1:],inner[1:],inner)):
            if 2 <= j < len(xs)-3:
                slab = [lerp(a,b,.025),lerp(a,b,.975),lerp(d,c,.975),lerp(d,c,.025)]
                slabs(s,'36 mm walk-on glass',slab,[],z,.036,
                      GLASS_LIGHT if j%5 else '#91b2b6')
                s.beam('glass bearing transom',TRIM,(*a,z-.06),(*d,z-.06),.038,.065)
                for along, across in ((.26,.28),(.68,.68)):
                    px,py = lerp(lerp(a,b,along),lerp(d,c,along),across)
                    s.box('ceramic frit fleck','#b8ccd0',(px,py,z+.001),(.026,.026,.002))
            else:
                slabs(s,'opaque corner threshold',[a,b,c,d],[],z,.30,PAVING[0])
        for a,b in zip(rim,rim[1:]):
            s.beam('continuous glass bearing apron',DARK,(*a,z-.072),(*b,z-.072),.065)
        rail(s,'central void',[inner[0], *inner[1:-1:2], inner[-1]],z,1.21,'glass')
        rail(s,'historic perimeter',[(-27.12,-half+.21),(27.12,-half+.21)],z)
        frieze(s,half,54.20,z,NAMES[i].split())
        for x in (-19,19):
            lamppost(s,x,-half+1.05,z)
        for x in (-18,-9,9,18):
            bench(s,x,-half+1.43,z)
        if i != 2:
            pavilion(s,{0:'MADAME BRASSERIE',1:'PAVILLON FERRIE',3:'PAVILLON EIFFEL'}[i],
                     z, 38 if i == 0 else 37, -32.25,-24.2,5.55 if i == 1 else 5.08)
        else:
            for x in (-19,-10,0,10,19):
                s.box('exhibition plinth',DARK,(x,-26.5,z+.49),(1.75,.55,.98))
                s.box('interpretive panel',CREAM,(x,-26.5,z+1.0),(1.70,.58,.06))
                viewer(s,x,-33.4,z)
        for sign in (-1,1):
            rail(s,'landing guard',[(sign*20.04,-33.98),(sign*20.04,-28.75)],z,1.12)


def stairs(s, x, z, upper):
    front, back, width, steps = -19.10, -12.65, 1.90, 23
    run = (back-front)/steps
    rise = (upper-z)/steps
    for j in range(steps):
        y, step_z = front+(j+.5)*run, z+(j+1)*rise
        s.box('stair tread', EDGE, (x,y,step_z-.04), (width,run,.08))
        s.box('stair riser', DARK, (x,y-run/2+.019,step_z-rise/2), (width,.038,rise))
        s.box('anti-slip nosing', TRIM, (x,y-run*.36,step_z+.007), (width-.12,.034,.014))
    for dx in (-width/2,width/2):
        p, q = (x+dx,front,z+.16), (x+dx,back,upper-.13)
        s.beam('stair stringer', IRON,p,q,.15,.25)
        s.beam('stair handrail', EDGE,(p[0],p[1],z+1.06),(q[0],q[1],upper+1.06),.068)
        for j in range(0,steps,2):
            y, h = front+j*run,z+j*rise
            s.beam('stair handrail standard',IRON,(x+dx,y,h+.05),(x+dx,y,h+1.06),.048)


def kiosk(s, name, x, y, z, width, depth, height=2.78):
    s.box(name+' roof', DARK, (x,y,z+height), (width+.20,depth+.20,.18))
    s.box(name+' plinth', '#72665d', (x,y,z+.045), (width,depth,.09))
    s.box(name+' back partition', '#655b52', (x,y+depth/2,z+height/2), (width,.12,height))
    s.box(name+' sign band', IRON, (x,y-depth/2,z+height-.24),(width,.14,.43))
    label(s,name,x,y-depth/2-.073,z+height-.24,.24,CREAM,max_width=width-.34)
    for sign in (-1,1):
        sx = x+sign*width/2
        s.box(name+' corner post', DARK,(sx,y-depth/2,z+height/2),(.12,.13,height))
        s.box(name+' showroom side window',GLASS,(sx,y,z+height/2),(.045,depth,height-.45))
        s.box(name+' showroom sill', EDGE,(sx,y,z+.34),(.085,depth,.12))
    s.box(name+' light trough', LIGHT,(x,y,z+height-.11),(width-.5,.08,.052))


def round_shop(s, z):
    x, y, radius = -8.4, -9.15, 2.45
    s.rod('round souvenir shop roof', DARK, (x,y,z+2.59),(x,y,z+2.72),radius+.10,18)
    for i in range(18):
        theta, next_theta = i*pi/9,(i+1)*pi/9
        a = (x+radius*cos(theta),y+radius*sin(theta))
        b = (x+radius*cos(next_theta),y+radius*sin(next_theta))
        s.beam('round kiosk mullion',IRON,(*a,z),(*a,z+2.6),.074)
        if i in (12,13,14):
            continue
        for low,high,color in ((.08,.85,IRON),(.85,2.33,GLASS),(2.33,2.59,EDGE)):
            s.panel('round shop enclosure',color,[(*a,z+low),(*b,z+low),(*b,z+high),(*a,z+high)])
    counter(s,'souvenir display',x,y+.75,z,2.8,IRON)


def dining_room(s, terrace, half_width):
    x, y, depth, height = 0, -8.74, 4.15, 2.92
    outer, inner = y-depth/2, y+depth/2
    z = terrace+3.65
    s.box('Jules Verne floor cassette',DARK,(0,y,z-.14),(2*half_width,depth,.28))
    for x in (-half_width+.12,half_width-.12):
        for radial in (outer+.15,inner-.15):
            s.box('restaurant gallery post',IRON,(x,radial,(z+terrace)/2),
                  (.17,.17,z-terrace))
    for radial in (outer+.15,inner-.15):
        s.box('restaurant gallery header',IRON,(0,radial,z-.27),
              (2*half_width,.19,.24))
    x=0
    s.box('Jules Verne storm grey carpet','#767b83',(x,y,z+.030),(2*half_width,depth,.06))
    s.box('Jules Verne cornice roof', DARK, (x,y,z+height), (2*half_width+.34,depth+.24,.20))
    for sign in (-1,1):
        s.box('Jules Verne inner wall', '#57585e',
              (sign*(half_width+.65)/2,inner,z+height/2),(half_width-.65,.13,height))
    s.box('Jules Verne doorway header','#57585e',(0,inner,z+height-.24),(1.3,.13,.48))
    for u in (-half_width,half_width):
        s.box('glazed dining room return',GLASS,(u,y,z+height/2),(.065,depth,height-.20))
    for j in range(12):
        a = -half_width+j*half_width/6
        b = a+half_width/6
        s.box('Jules Verne window jamb',IRON,(a,outer,z+height/2),(.09,.11,height))
        s.box('Jules Verne panoramic pane',GLASS,( (a+b)/2,outer,z+1.60),(b-a-.08,.042,2.20))
        s.box('Jules Verne bronze sill',EDGE,((a+b)/2,outer,z+.47),(b-a,.13,.09))
        s.box('Jules Verne spandrel',DARK,((a+b)/2,outer,z+.23),(b-a,.10,.40))
    for sign in (-1,1):
        bx = sign*(half_width+1.05)/2
        s.box('silver velvet banquette base','#92949b',(bx,inner-.46,z+.34),
              (half_width-1.05,.66,.59))
        s.box('silver velvet banquette back','#b2b0ad',(bx,inner-.16,z+.63),
              (half_width-1.05,.20,.60))
    for x in range(-int(half_width)+1,int(half_width),2):
        table(s,x,outer+1.37,z+.06,True)
        s.rod('pendant stem',DARK,(x,outer+1.37,z+2.44),(x,outer+1.37,z+height-.06),.018)
        s.rod('opal pendant',LIGHT,(x,outer+1.37,z+2.28),(x,outer+1.37,z+2.44),.13,10)
    s.box('Jules Verne nameplate', DARK,(0,outer-.08,z+2.72),(4.2,.095,.30))
    label(s,'LE JULES VERNE',0,outer-.135,z+2.72,.20,CREAM)


def second(g):
    z, upper = 115.73, 119.55
    half, upper_half, shaft = 20.48, 16.60, 3.50
    lower_cuts = [(-20.44,-11.94,-20.44,-11.94),(11.94,20.44,-20.44,-11.94)]
    for i, face in enumerate(FACES):
        s = Side(g,i,'Second lower / '+face+' / ')
        u = Side(g,i,'Second upper / '+face+' / ')
        pitch = [-1,-.83,-.66,-.5,-.33,-.17,0,.17,.33,.5,.66,.83,1]
        hole = [(x*shaft,-shaft) for x in pitch]
        lower_outline = [(x*half,-half) for x in pitch]
        upper_outline = [(x*upper_half,-upper_half) for x in pitch]
        stair_x = 8.8 if i in (0,2) else None
        cuts = lower_cuts + ([(7.78,9.82,-17.2,-12.65)] if stair_x else [])
        stair_notch=[(-2.06,2.05,-4.89,-3.42)] if i==3 else []
        band(s,'lower gallery deck',lower_outline,hole,lower_cuts+stair_notch,z,.45,PAVING)
        if i==3: cuts=cuts+[(-3,3,-4.88,-3.45)]
        band(u,'upper terrace deck',upper_outline,hole,cuts,upper,.34,PAVING[::-1])
        rail(s,'tall promenade screen',[(-half+.15,-half+.15),(half-.15,-half+.15)], z,2.18,'screen')
        frieze(s,half,2*half-.18,z)
        for a,b in ([(-shaft,-2.06),(2.05,shaft)] if i==3 else [(-shaft,shaft)]):
            rail(s,'transfer shaft guard',[(a,-shaft-.135),(b,-shaft-.135)],z,1.14)
        if stair_x:
            for start,end in ((-12.65,7.78),(9.82,12.65)):
                rail(u,'upper promenade',[ (start,-upper_half+.10),(end,-upper_half+.10)],upper)
            for edge in (7.78,9.82):
                rail(u,'stairwell return',[(edge,-upper_half+.10),(edge,-12.65)],upper)
            stairs(s,stair_x,z,upper)
        else:
            rail(u,'upper promenade',[(-12.65,-upper_half+.10),(12.65,-upper_half+.10)],upper)
        if i==3:
            rail(u,'maintenance guard',[(-3,-5),(3,-5)],upper)
            for x in (-3,3): rail(u,'maintenance opening return',[(x,-5),(x,-3.5)],upper)
        elif i==2:
            for a,b in ((-shaft,-2.28),(2.28,shaft)):
                rail(u,'shaft guard',[(a,-shaft-.135),(b,-shaft-.135)],upper,1.13)
            for x in (-2.28,0,2.28):
                u.box('summit lift portal jamb',IRON,(x,-3.68,upper+1.28),(.16,.30,2.56))
            for x in (-1.14,1.14):
                u.box('boarding bridge',IRON,(x,-2.79,upper-.11),(2.25,1.54,.22))
                for sign in (-1,1):
                    u.box('sliding door',GLASS,(x+sign*.52,-3.68,upper+1.18),(1.01,.08,2.36))
            u.box('summit lift portal lintel',IRON,(0,-3.68,upper+2.52),(4.72,.30,.22))
            label(u,'SOMMET',0,-3.831,upper+2.53,.16,CREAM)
        else:
            rail(u,'shaft guard',[(-shaft,-shaft-.135),(shaft,-shaft-.135)],upper,1.13)
        for x in (-11,-5,3,11):
            viewer(s,x,-19.84,z)
        for x in (-10,-2,11):
            bench(s,x,-18.50,z)
        for x in (-11.75,11.75):
            lamppost(s,x,-17.9,z)
            viewer(u,x,-15.98,upper)
            u.box('upper deck edge bearing', IRON,(x,-16.5,upper-.29),(.22,.21,.23))
            s.box('gallery roof support',IRON,(x,-15.90,(upper+z)/2),(.17,.17,upper-z-.28))
            for sign in (-1,1):
                s.beam('gallery paired knee brace',IRON,(x,-15.90,upper-.95),
                       (x+sign*.63,-15.90,upper-.35),.083)
        if i == 0:
            kiosk(s,'BUFFET',-4,-11.7,z,7,3.20)
            counter(s,'buffet',-4,-11.55,z+.09,5.5,IRON)
            kiosk(s,'MACARONS',4.4,-11.1,z,4.3,2.6)
            counter(s,'macaron bar',4.4,-11.35,z+.09,3.6,RED_DARK,True)
        elif i == 1:
            round_shop(s,z)
            kiosk(s,'BOUTIQUE',4.0,-11.4,z,6.0,3.1)
            for x in (2.2,5.6):
                counter(s,'boutique shelf',x,-10.7,z+.09,2.5,IRON)
        elif i == 2:
            kiosk(s,'BAR',-4.8,-11.7,z,4,2.75)
            counter(s,'drinks kiosk',-4.8,-11.6,z+.09,3.1,RED_DARK)
            for x in (-3,0,3):
                table(s,x,-8,z,False)
        else:
            kiosk(s,'SOUVENIRS',-4.9,-11.7,z,7,3.5)
            for x in (-7,-3):
                counter(s,'merchandise case',x,-11.2,z+.09,3,IRON)
        if i in (0,2,3):
            dining_room(u,upper,6.4 if i != 3 else 5.5)
        else:
            kiosk(u,'LA VERRIERE',0,-10.0,upper,10.0,4.2,2.68)
            for x in (-3.2,0,3.2):
                counter(u,'La Verrière model display',x,-9.9,upper+.09,2.35,IRON)
            for x in range(-4,5):
                u.beam('La Verrière glazing rib',IRON,(x,-12.1,upper+2.79),
                       (x,-7.9,upper+2.79),.045)


def build(g):
    """Emit both architectural assemblies to the supplied primitive builder."""
    first(g)
    second(g)
