"""Fives-Lille hydraulic lifts in the East and West pillar basements."""
from math import cos, pi, sin, tau

from geometry import add, cross, frame, mul, sub, unit
from tower import rot

CAST = '#314640'
IRON = '#485754'
STEEL = '#a5aeb0'
ROPE = '#788489'
BRONZE = '#ae854a'
SUPPLY = '#4d6b62'
RETURN = '#56687a'
RED = '#913e34'
STONE = '#958879'
FLOOR = '#77716a'
TIMBER = '#635045'
FLOOR_Z = -7.15
AXLE_Z = -4.65
PITCH = 1.50
ROPE_RADIUS = .014
EXITS = (-1.45, -1.35, -1.25, 1.25, 1.35, 1.45)


class Plant:
    def __init__(self, g, k):
        self.g = g
        self.k = k

    def point(self, p):
        u, v, z = p
        return rot(51.4 + .7071 * (u - v), 51.4 + .7071 * (u + v), z, self.k)

    def box(self, name, color, p, size):
        self.g.box(name, color, self.point(p), size, pi / 4 + self.k * pi / 2)

    def beam(self, name, color, a, b, width, depth=None):
        self.g.beam(name, color, self.point(a), self.point(b), width, depth)

    def rod(self, name, color, a, b, radius, sides=12):
        self.g.rod(name, color, self.point(a), self.point(b), radius, sides)

    def ring(self, name, color, center, axial, radial, profile, sides=40):
        """Revolve a closed axial/radial section about its bearing axis."""
        points = []
        side = cross(axial, radial)
        for i in range(sides):
            angle = tau * i / sides
            direction = add(mul(radial, cos(angle)), mul(side, sin(angle)))
            for offset, radius in profile:
                points.append(self.point(add(center, add(mul(axial, offset), mul(direction, radius)))))
        triangles = []
        count = len(profile)
        for i in range(sides):
            for j in range(count):
                a = i * count + j
                b = ((i + 1) % sides) * count + j
                c = ((i + 1) % sides) * count + (j + 1) % count
                d = i * count + (j + 1) % count
                triangles.extend(((a, d, c), (a, c, b)))
        if hasattr(self.g, 'segments'):
            self.g.segments(name,color,points,count,True)
        else:
            self.g.mesh(name, color, points, triangles)

    def tube(self, name, color, points, radius, sides=10):
        """Sweep a continuous skin with mitered joins and capped ends."""
        vertices = []
        directions = [
            unit(sub(points[min(i + 1, len(points) - 1)], points[max(0, i - 1)]))
            for i in range(len(points))
        ]
        choices = ((0, 1, 0), (0, 0, 1), (1, 0, 0), unit((1, 1, 1)))
        reference = max(choices, key=lambda axis: min(
            sum(component * component for component in cross(axis, d)) for d in directions
        ))
        for p, direction in zip(points, directions):
            u = unit(cross(direction, reference))
            v = cross(direction, u)
            for j in range(sides):
                angle = tau * j / sides
                vertices.append(self.point(add(p, add(mul(u, radius * cos(angle)),
                                                      mul(v, radius * sin(angle))))))
        triangles = []
        for i in range(len(points) - 1):
            for j in range(sides):
                a = i * sides + j
                b = i * sides + (j + 1) % sides
                triangles.extend(((a, b, b + sides), (a, b + sides, a + sides)))
        end = len(vertices) - sides
        for i in range(1, sides - 1):
            triangles.extend(((0, i + 1, i), (end, end + i, end + i + 1)))
        if hasattr(self.g, 'segments'):
            self.g.segments(name,color,vertices,sides,False)
        else:
            self.g.ports=(self.point(points[0]),self.point(points[-1]))
            self.g.mesh(name, color, vertices, triangles)
            self.g.ports=None

    def flange(self, name, color, p, axis, radius, count=10):
        direction = unit(axis)
        u, v = frame((0, 0, 0), direction)
        self.rod(name, color, add(p, mul(direction, -.058)), add(p, mul(direction, .058)), radius, 24)
        for j in range(count):
            angle = tau * j / count
            q = add(p, add(mul(u, radius * .79 * cos(angle)), mul(v, radius * .79 * sin(angle))))
            self.rod('Rondelles', IRON, add(q, mul(direction, -.075)), add(q, mul(direction, .075)), .035, 10)
            self.rod('Boulons et écrous hexagonaux', STEEL,
                     add(q, mul(direction, -.094)), add(q, mul(direction, .094)), .027, 6)

    def base(self, p, width, depth):
        x, y, z = p
        self.box('Socles maçonnés', STONE, p, (width, depth, .25))
        self.box('Semelles de fixation', IRON, (x, y, z + .158), (width * .94, depth * .94, .066))
        for i in (-1, 1):
            for j in (-1, 1):
                a, b = x + i * width * .37, y + j * depth * .37
                self.rod('Goujons d’ancrage', STEEL, (a, b, z + .17), (a, b, z + .265), .044, 6)

    def pit(self):
        self.box('Radier et galeries', FLOOR, (14, 0, FLOOR_Z - .19), (32.4, 11.6, .38))
        # Staggered masonry courses, with no cover over the galleries.
        for row in range(10):
            z = FLOOR_Z + .325 + row * .65
            for side in (-1, 1):
                y = side * 5.57
                cuts = [-2.2] + [x + .8 * (row % 2) for x in range(0, 30, 2)] + [30.2]
                for a, b in zip(cuts, cuts[1:]):
                    self.box('Assises de pierre', STONE, ((a + b) / 2, y, z), (b - a - .025, .46, .650))
                for j in range(6):
                    self.box('Murs de tête', STONE, (-1.97 if side < 0 else 29.97,
                                                     (j - 2.5) * 1.78, z), (.46, 1.75, .650))
        for j in range(20):
            for side in (-1, 1):
                self.box('Dalles de circulation', '#8b8276', (j * 1.48, side * 4.88, FLOOR_Z + .043),
                         (1.45, .75, .086))
        self.box('Massif entre galeries', STONE, (22.5, 0, FLOOR_Z + .78), (14.4, 3.15, 1.56))

    def sheave(self, center, name, phase):
        x, y, z = center
        # The three independently rotating rims on each spindle have narrow V grooves.
        self.ring(name, IRON, center, (0, 1, 0), (0, 0, 1),
                  [(-.037, 1.38), (.037, 1.38), (.037, 1.54), (.023, 1.54),
                   (.010, 1.484), (-.010, 1.484), (-.023, 1.54), (-.037, 1.54)], 36)
        self.rod('Moyeux de poulies', CAST, (x, y - .047, z), (x, y + .047, z), .255, 20)
        self.rod('Bagues de palier', BRONZE, (x, y - .049, z), (x, y + .049, z), .159, 16)
        for j in range(8):
            angle = tau * j / 8 + phase
            self.beam('Rayons des poulies', IRON, (x + .18 * cos(angle), y, z + .18 * sin(angle)),
                      (x + 1.41 * cos(angle), y, z + 1.41 * sin(angle)), .064, .08)

    def bearing(self, x, y, z, half, name):
        self.rod('Arbres de poulies', STEEL, (x, y - half - .17, z), (x, y + half + .17, z), .114, 14)
        for side in (-1, 1):
            v = y + side * half
            self.box(name, CAST, (x, v, z - .24), (.50, .27, .25))
            self.rod('Chapeaux des paliers', CAST, (x, v - .15, z), (x, v + .15, z), .208, 16)
            for dx in (-.21, .21):
                self.rod('Vis de chapeau', STEEL, (x + dx, v, z - .18), (x + dx, v, z - .04), .035, 6)

    def press(self, side, exits):
        y = side * 3.08
        z = AXLE_Z
        front, rear, carriage = 13.8, 3.95, 26.5
        self.rod('Chemises acier des presses', CAST, (rear, y, z), (front, y, z), .23, 28)
        for x in (rear, 7.22, 10.51, front):
            self.flange('Brides du cylindre', CAST, (x, y, z), (1, 0, 0), .347)
        self.rod('Plongeurs en acier Ø402 mm', STEEL, (front, y, z), (carriage, y, z), .201, 28)
        self.rod('Presse-étoupe', BRONZE, (front - .12, y, z), (front + .28, y, z), .252, 24)
        self.flange('Culasses et têtes des plongeurs', CAST, (carriage - .25, y, z), (1, 0, 0), .35)

        for x in (5.4, 9.7, 13.55, 16.5, 19.6, 22.7):
            self.base((x, y, FLOOR_Z + .125), .74, 1.07)
            self.beam('Chevalets de presse', CAST, (x, y - .37, FLOOR_Z + .30),
                      (x, y, z - .46), .17)
            self.beam('Chevalets de presse', CAST, (x, y + .37, FLOOR_Z + .30),
                      (x, y, z - .46), .17)
            self.rod('Vis de réglage', STEEL, (x, y, z - .65), (x, y, z - .21), .066, 12)
            self.ring('Mains garnies et bagues de guidage', BRONZE, (x, y, z),
                      (1, 0, 0), (0, 1, 0),
                      [(-.115, .203), (.115, .203), (.115, .262), (-.115, .262)], 24)

        track_z = FLOOR_Z + .36
        for lateral in (-.54, .54):
            for dx, width, height in ((0, .16, .048), (.055, .063, .11), (.13, .117, .047)):
                self.box('Rails de roulement', IRON, (21.5, y + lateral, track_z + dx), (14.4, width, height))
            for i in range(26):
                self.box('Traverses et attaches', TIMBER, (14.52 + i * .55, y + lateral, FLOOR_Z + .12),
                         (.23, .79, .24))
        self.box('Châssis du chariot mobile', CAST, (25.04, y, z - .31), (3.52, 1.43, .29))
        for x in (23.63, 26.5):
            self.rod('Essieux des galets', STEEL, (x, y - .81, track_z + .48), (x, y + .81, track_z + .48), .085)
            for lateral in (-.54, .54):
                cy = y + lateral
                self.rod('Galets à boudin', IRON, (x, cy - .12, track_z + .48),
                         (x, cy + .12, track_z + .48), .33, 22)
                self.rod('Moyeux des galets', STEEL, (x, cy - .145, track_z + .48),
                         (x, cy + .145, track_z + .48), .142)
                self.beam('Flasques du chariot', CAST, (x, cy, track_z + .57), (x, cy, z - .26), .23)
        for x in (14.55, 28.8):
            for lateral in (-.54, .54):
                self.box('Butées de course', CAST, (x, y + lateral, track_z + .26), (.29, .24, .38))

        # Four longitudinal reaches in each direction, alternating moving and fixed rims.
        # Staggered shaft stations expose the overlapping sheaves in side elevation.
        stations = (26.50, 2.95, 26.50, 2.95, 24.82, 1.47, 24.82, 1.05)
        banks = [y + side * d for d in (-.45, -.45, -.15, -.15, .15, .15, .45)]
        for x, label in ((26.50, 'Paliers mobiles'), (24.82, 'Paliers mobiles'),
                         (2.95, 'Paliers fixes'), (1.47, 'Paliers fixes')):
            self.bearing(x, y, z, .66, label)
            if label == 'Paliers fixes':
                self.base((x, y, FLOOR_Z + .125), 1.1, 1.7)
                for lateral in (-.64, .64):
                    self.beam('Montants des poulies fixes', CAST, (x, y + lateral, FLOOR_Z + .31),
                              (x, y + lateral, z - .25), .19)
                    self.beam('Contrefiches', IRON, (x + .45, y + lateral, FLOOR_Z + .31),
                              (x, y + lateral, z - .27), .13)

        self.base((1.05, sum(exits) / 3, FLOOR_Z + .125), 1.06, 1.09)
        # Crosshead and two uprights secure the dead-end tensioners.
        for lateral in (-.69,.69):
            self.beam('Potelet de tension', CAST, (2.95,y+lateral,z-.21), (2.95,y+lateral,z+1.71), .115)
        self.beam('Traverse des tendeurs', CAST, (2.95,y-.75,z+1.65), (2.95,y+.75,z+1.65), .14)
        self.beam('Fixation des tendeurs', IRON, (2.95,y-.54*side,z+1.50), (2.95,y-.32*side,z+1.50), .19)
        self.bearing(1.05, sum(exits) / 3, z, .35, 'Paliers de renvoi')
        for v in (sum(exits) / 3 - .34, sum(exits) / 3 + .34):
            self.beam('Montants de renvoi', CAST, (1.05, v, FLOOR_Z + .31), (1.05, v, z - .24), .16)

        for index, exit_v in enumerate(exits):
            track = (index - 1) * .10
            anchor = (3.83, banks[0] + track, z + PITCH)
            self.rod('Tendeurs hydrauliques de brins morts', CAST,
                     (anchor[0] - .74, anchor[1], anchor[2]), anchor, .048)
            self.rod('Chapes et tiges filetées des tendeurs', STEEL,
                     (anchor[0] - .94, anchor[1], anchor[2]), (anchor[0] + .095, anchor[1], anchor[2]), .025, 8)
            route = [anchor]
            for i, (x, v) in enumerate(zip(stations, [b + track for b in banks] + [exit_v])):
                moving = i % 2 == 0
                phase = pi / 2 if moving else -pi / 2
                sweep = pi / 2 if i == 7 else pi
                radius = PITCH
                self.sheave((x, v, z), 'Poulies mobiles Ø3 m' if moving else
                            ('Poulies de renvoi Ø3 m' if i == 7 else 'Poulies fixes Ø3 m'),
                            i * .19)
                segments = 36 if i != 7 else 18
                for j in range(segments + 1):
                    angle = phase - sweep * j / segments
                    route.append((x + radius * cos(angle), v, z + radius * sin(angle)))
            route[-1] = (-.45, exit_v, z)
            route.append((-.45, exit_v, 6.5))
            self.tube('Câble acier Ø28 mm %d' % (EXITS.index(exit_v) + 1), ROPE, route, ROPE_RADIUS, 8)

    def accumulator(self, x, y, low=False):
        piston_r = .55 if low else .35
        body_r = .65 if low else .447
        weight_r = 1.75 if low else 1.09
        label = 'Basse pression' if low else 'Haute pression'
        bottom = FLOOR_Z + .40
        gland = -4.58 if low else -3.68
        cap = -2.33 if low else -1.03
        self.base((x, y, FLOOR_Z + .125), 2 * weight_r + .18, 2 * weight_r + .18)
        self.rod(label + ' / Corps de presse Armstrong', CAST, (x, y, bottom), (x, y, gland), body_r, 32)
        self.flange(label + ' / Bride de presse', CAST, (x, y, bottom + .19), (0, 0, 1), body_r + .12, 12)
        self.flange(label + ' / Presse-étoupe', BRONZE, (x, y, gland), (0, 0, 1), body_r + .12, 12)
        self.rod(label + ' / Plongeur', STEEL, (x, y, gland), (x, y, cap), piston_r, 32)
        inner = body_r + .20
        # The hanging ballast surrounds the press body and hangs from the top plate.
        self.ring(label + ' / Caisse annulaire de lest', IRON, (x, y, cap),
                  (0, 0, 1), (1, 0, 0),
                  [(-1.48, inner), (-.30, inner), (-.30, weight_r), (-1.48, weight_r)], 48)
        self.rod(label + ' / Plateau supérieur', CAST, (x, y, cap - .12), (x, y, cap), weight_r + .04, 40)
        self.rod(label + ' / Écrou de tête', STEEL, (x, y, cap), (x, y, cap + .17), .20 if low else .145, 8)
        for i in range(12):
            angle = i * tau / 12
            u, v = cos(angle), sin(angle)
            a, b = x + (weight_r - .07) * u, y + (weight_r - .07) * v
            self.rod(label + ' / Tirants de suspension', STEEL, (a, b, cap - 1.54), (a, b, cap + .05), .022, 8)
            self.rod('Écrous de tirants', STEEL, (a, b, cap - .03), (a, b, cap + .095), .041, 6)
            if i % 2 == 0:
                self.beam(label + ' / Nervures de plateau', CAST, (x + .20 * u, y + .20 * v, cap + .05),
                          (a, b, cap + .05), .085)
        for angle in (0, pi):
            a = x + (weight_r + .11) * cos(angle)
            self.beam(label + ' / Guides verticaux', CAST, (a, y, bottom - .1), (a, y, cap + .32), .13)
            self.box(label + ' / Sabots de guidage', BRONZE, (a, y, cap - .64), (.22, .25, .24))
            self.box('Sommiers amortisseurs en bois', TIMBER, (a, y, bottom - .02), (.38, .48, .19))

    def valve(self, x, y, z, color):
        self.rod('Corps de soupape', color, (x, y - .23, z), (x, y + .23, z), .166, 18)
        for dy in (-.20, .20):
            self.flange('Brides de soupape', color, (x, y + dy, z), (0, 1, 0), .213, 6)
        self.rod('Chapeau de soupape', CAST, (x, y, z), (x, y, z + .28), .118, 16)
        self.rod('Tige des volants', BRONZE, (x, y, z + .24), (x, y, z + .64), .033, 10)
        self.ring('Volants de manœuvre', RED, (x, y, z + .62), (0, 0, 1), (1, 0, 0),
                  [(.022, .21), (.022, .248), (-.022, .248), (-.022, .21)], 28)
        for i in range(4):
            angle = i * pi / 2
            self.beam('Branches des volants', RED, (x, y, z + .62),
                      (x + .227 * cos(angle), y + .227 * sin(angle), z + .62), .028)

    def waterworks(self):
        self.accumulator(8.7, -1.43)
        self.accumulator(8.7, 1.43)
        self.accumulator(12.0, 0, low=True)
        z = -6.39
        self.tube('Collecteur haute pression', SUPPLY, [(8.7, -1.43, z), (8.7, -.1, z),
                  (8.7, .1, z), (8.7, 1.43, z)], .098)
        self.tube('Conduite vers le distributeur', SUPPLY, [(8.7, 0, z), (6.5, 0, z), (6.24, 0, z + .24),
                  (6.24, 0, -5.57), (5.54, 0, -5.57)], .112)
        self.tube('Retour vers le réservoir de récupération', RETURN,
                  [(12, 0, z), (12, 0, -6.76), (11.8, 0, -6.93), (5.68, 0, -6.93),
                   (5.42, 0, -6.71), (5.42, 0, -5.93)], .135)
        for side in (-1, 1):
            self.tube('Alimentation des presses', SUPPLY,
                      [(5.42, 0, -5.57), (5.42, side * 2.68, -5.57),
                       (5.42, side * 3.08, -5.27), (5.25, side * 3.08, -5.02),
                       (4.23, side * 3.08, -5.02), (3.95, side * 3.08, -4.65)], .085)
            self.valve(5.42, side * 1.58, -5.57, SUPPLY)
            self.flange('Joints de canalisation', SUPPLY, (5.42, side * .52, -5.57), (0, 1, 0), .172, 8)
            self.flange('Joints de canalisation', SUPPLY, (5.42, side * 2.41, -5.57), (0, 1, 0), .160, 8)
            for y in (side * .67, side * 2.34):
                self.beam('Consoles de collecteur', CAST, (5.42, y, FLOOR_Z + .13),
                          (5.42, y, -5.68), .12)
        self.base((5.42, 0, FLOOR_Z + .125), 1.09, 1.16)
        self.rod('Coupleur hydraulique et distributeur', CAST, (5.42, 0, -6.56), (5.42, 0, -5.51), .255, 22)
        self.flange('Couvercle du distributeur', BRONZE, (5.42, 0, -5.48), (0, 0, 1), .30)
        self.rod('Servomoteur de distribution', CAST, (5.42, 0, -5.46), (5.42, 0, -5.04), .143, 20)
        self.rod('Tige du servomoteur', STEEL, (5.42, 0, -5.04), (5.42, 0, -4.81), .036)
        self.beam('Levier de distribution', CAST, (5.42, -.12, -4.82), (5.42, .49, -4.74), .054)

        # Worthington duplex pump with adjacent steam and water cylinders.
        pump = 6.65
        self.base((pump, 0, FLOOR_Z + .125), 1.95, 1.17)
        for y in (-.33, .33):
            for a, b, radius in ((5.88, 6.28, .238), (6.86, 7.38, .18)):
                self.rod('Pompe Worthington / Cylindres', CAST, (a, y, -6.45), (b, y, -6.45), radius, 20)
                for x in (a, b):
                    self.flange('Pompe Worthington / Couvercles', IRON, (x, y, -6.45), (1, 0, 0), radius + .054, 6)
            self.rod('Pompe Worthington / Tige de piston', STEEL, (6.28, y, -6.45), (6.86, y, -6.45), .048)
            for dz in (-.115, .115):
                self.beam('Pompe Worthington / Glissières', CAST, (6.26, y, -6.45 + dz),
                          (6.89, y, -6.45 + dz), .044)
            self.tube('Refoulement de pompe', SUPPLY, [(7.12, y, -6.30), (7.12, y, -6.10),
                      (7.3, y, -5.98), (8.4, y, -5.98), (8.7, y, -6.18), (8.7, y, z)], .056)
            self.tube('Aspiration de pompe', RETURN, [(7.13, 0, -6.93), (7.13, y, -6.93), (7.13, y, -6.57)], .063)


def build(g):
    """Append both open-top hydraulic pits and their cable runs to a Model."""
    old_zone = g.zone
    try:
        for k, pillar in ((0, 'Est'), (2, 'Ouest')):
            g.zone = 'Pilier ' + pillar + ' / Fives-Lille'
            plant = Plant(g, k)
            plant.pit()
            plant.press(-1, EXITS[:3])
            plant.press(1, EXITS[3:])
            plant.waterworks()
    finally:
        g.zone = old_zone
