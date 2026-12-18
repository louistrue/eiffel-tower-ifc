"""Eiffel Tower parvis and gardens, in the tower's local metre coordinates."""
from math import atan2, ceil, cos, hypot, pi, sin
from random import Random

STONE = ("#c6b6a0", "#c3b19a", "#cabbab", "#bfae96", "#c8b89f")
IRON = "#45443d"
BRONZE = "#83613e"
ROOF = "#69655a"
GRAVEL = "#c2af91"
KERB = "#a3967d"
SOIL = "#78694d"
PAVERS = ("#bbb1a1", "#bbb1a1", "#b8ae9e", "#bcb2a2", "#b9afa0")


def box(g, label, color, x, y, z, dx, dy, dz, angle=0):
    g.box(label, color, (x, y, z), (dx, dy, dz), angle=angle)


def strip(g, label, color, a, b, z, width, height):
    dx, dy = b[0] - a[0], b[1] - a[1]
    box(g, label, color, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2,
        z, hypot(dx, dy), width, height, atan2(dy, dx))


def skin(g, label, color, rings):
    """Cap and connect equal-size CCW convex rings ordered bottom to top."""
    n = len(rings[0])
    vertices = [v for ring in rings for v in ring]
    triangles = [(0, i + 1, i) for i in range(1, n - 1)]
    for level in range(len(rings) - 1):
        start = level * n
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            triangles.extend(((a, b, b + n), (a, b + n, a + n)))
    last = (len(rings) - 1) * n
    triangles.extend((last, last + i, last + i + 1) for i in range(1, n - 1))
    g.mesh(label, color, vertices, triangles)


def round_ring(x, y, z, rx, ry, sides=10, phase=0):
    return [(x + rx * cos(phase + 2 * pi * i / sides),
             y + ry * sin(phase + 2 * pi * i / sides), z)
            for i in range(sides)]


def block_ring(x, y, z, half):
    c = min(half * .23, .42)
    return [(x + u, y + v, z) for u, v in (
        (-half + c, -half), (half - c, -half), (half, -half + c),
        (half, half - c), (half - c, half), (-half + c, half),
        (-half, half - c), (-half, -half + c))]


def footing(g, rng, label, x, y):
    for index, (bottom, top, lower, upper) in enumerate((
        (-.45, .23, 4.05, 4.05), (.23, .47, 4.05, 3.89),
        (.47, .76, 3.89, 3.72), (.76, 1.04, 3.69, 3.61),
        (5.70, 5.98, 2.83, 2.82), (5.98, 6.13, 2.92, 2.88),
        (6.13, 6.40, 2.88, 2.65), (6.40, 6.50, 2.38, 2.38),
    )):
        color = BRONZE if index == 7 else STONE[index % len(STONE)]
        skin(g, f"{label} moulding {index}", color,
             [block_ring(x, y, bottom, lower), block_ring(x, y, top, upper)])
    skin(g, label + " battered masonry core", "#9f907e",
         [block_ring(x, y, 1.03, 3.61), block_ring(x, y, 5.71, 2.83)])
    for row in range(7):
        course = 4.66 / 7
        z = 1.04 + course * row
        lower = 3.61 - (.78 / 7) * row
        upper = lower - .78 / 7
        for side, count in enumerate((4, 1, 4, 1, 4, 1, 4, 1)):
            # Each stone follows the batter and has a recessed vertical joint.
            cuts = [0] + [j / count + (.055 if row % 2 else -.025)
                           for j in range(1, count)] + [1]
            for left, right in zip(cuts, cuts[1:]):
                rings = []
                for dz, half in ((.014, lower), (course - .017, upper)):
                    outline = block_ring(x, y, z + dz, half)
                    ax, ay, zz = outline[side]
                    bx, by, _ = outline[(side + 1) % 8]
                    length = hypot(bx - ax, by - ay)
                    nx, ny = (by - ay) / length, (ax - bx) / length
                    l, r = left + .019 / length, right - .019 / length
                    rings.append([(ax + t * (bx - ax) + nx * offset,
                                   ay + t * (by - ay) + ny * offset, zz)
                                  for t, offset in ((l, .032), (r, .032),
                                                    (r, -.045), (l, -.045))])
                skin(g, label + " cut ashlar", rng.choice(STONE), rings)


def portal(g, label, x, y, sy, stairs):
    """Portal coordinates are local to the inward flank of each pillar."""
    angle = 0 if sy < 0 else pi
    tx, ty = cos(angle), sin(angle)
    fx, fy = 0, -sy

    def point(u, v, z):
        return x + tx * u + fx * v, y + ty * u + fy * v, z

    def part(name, color, u, v, z, w, d, h):
        g.box(label + " " + name, color, point(u, v, z), (w, d, h), angle=angle)

    part("entrance threshold", "#aaa08e", 0, 6.3, .08, 5.2, 6.7, .16)
    for side in (-1, 1):
        part("recess side wall", STONE[0], side * 2.38, 4, 1.68, .33, 6.5, 3.36)
        part("portal pier", STONE[2], side * 2.34, 7.4, 1.4, .78, .86, 2.8)
        for z in (.21, .44, 2.32, 2.72):
            part("pier band", STONE[1], side * 2.34, 7.4, z, .86, .94, .12)
        for z in (.8, 1.36, 1.92):
            part("pier bed joint", "#a89a85", side * 2.34, 7.85, z, .76, .035, .022)

    # Flat-topped façade with a real segmental soffit opening.
    n = 17
    for j in range(n):
        parts = []
        for depth in (7.83, 7.01):
            for k, outer in ((j, False), (j + 1, False), (j + 1, True), (j, True)):
                u = -1.95 + 3.9 * k / n
                z = 2.51 + .92 * (1 - (u / 1.95)**2)**.5
                if outer:
                    u *= 1.19
                    z += .40
                parts.append(point(u, depth, z))
        # Face order and extrusion follow the local basis.
        triangles = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6)]
        for i in range(4):
            k = (i + 1) % 4
            triangles.extend(((i, i + 4, k + 4), (i, k + 4, k)))
        g.mesh(label + " arch voussoir", STONE[(j + 2) % len(STONE)], parts, [(a, c, b) for a, b, c in triangles])

    part("entablature fascia", STONE[0], 0, 7.39, 4.02, 5.38, .86, .42)
    part("projecting cornice", STONE[2], 0, 7.39, 4.30, 5.60, 1.06, .16)
    part("visitor wayfinding panel", "#3e4745", 0, 7.94, 4.03, 3.65, .022, .28)
    part("canopy", ROOF, 0, 5.15 if stairs else 4.03, 3.51, 4.52, 3.5 if stairs else 5.75, .16)
    for side in (-1, 1):
        part("door jamb", IRON, side * 1.84, 1.7, 1.53, .11, .13, 2.74)
    for z in (() if stairs else (.18, 2.83)):
        part("door track", IRON, 0, 1.7, z, 3.8, .15, .10)
    if stairs:
        for i in range(12):
            part("granite lower stair", STONE[1], 0, 4.6 - i * .31,
                 .16 + .085 * (i + 1), 3.4, .31, .17 * (i + 1))
        for side in (-1, 1):
            g.rod(label + " stair handrail", IRON, point(side * 1.6, 4.6, 1.2),
                  point(side * 1.6, 1.19, 3.07), .034)
    else:
        for side in (-1, 1):
            part("recessed glazing", "#5e7472", side * 1.35, 1.7, 1.52, .9, .05, 2.6)
            part("glazing mullion", IRON, side * .90, 1.73, 1.52, .07, .10, 2.6)
    for side in (-1, 1):
        part("portal wall light", "#f4d9a1", side * 2.30, 7.88, 2.21, .18, .15, .28)


def stanchion(g, x, y):
    g.rod("queue post foot", "#59594e", (x, y, .008), (x, y, .045), .14, 8)
    g.rod("queue stanchion", IRON, (x, y, .04), (x, y, 1.04), .038, 8)
    box(g, "stanchion belt housing", "#767466", x, y, 1.02, .10, .10, .10)


def queue(g, label, x, y, sy, rows=5):
    tx, ty = -sy, 0
    fx, fy = 0, -sy

    def point(u, v):
        return x + u * tx + v * fx, y + u * ty + v * fy

    for row in range(rows + 1):
        v = 12 + row * 1.55
        points = [point(-5 + 2.5 * i, v) for i in range(5)]
        for a in points:
            stanchion(g, *a)
        for a, b in zip(points, points[1:]):
            strip(g, label + " queue belt", "#4d4940", a, b, .975, .024, .052)
        if row:
            end = -5 if row % 2 else 5
            strip(g, label + " alternating return", "#4d4940",
                  point(end, v - 1.55), point(end, v), .975, .024, .052)
    mx, my = point(5.7, 13)
    box(g, label + " queue marker foot", IRON, mx, my, .05, .56, .40, .10)
    box(g, label + " wayfinding totem", "#364345", mx, my, 1.20, .55, .13, 2.3)
    box(g, label + " wayfinding header", "#c1a375", mx, my, 2.12, .57, .15, .27)


def paving(g, rng):
    box(g, "site earth", "#9c967b", 0, 0, -.54, 211, 181, .94)
    box(g, "parvis paving bedding", "#a79c8c", 0, 0, -.06, 128, 154, .096)
    # Running-bond slabs grouped by finish in the exporter through color.
    for row in range(55):
        y = -75.6 + 2.8 * row
        bounds = [-64] + list(range(-61 + 3 * (row % 2), 64, 6)) + [64]
        for left, right in zip(bounds, bounds[1:]):
            width = right - left
            if width < .025:
                continue
            x = (left + right) / 2
            color = rng.choice(PAVERS)
            if abs(x) < 8 or abs(y) < 1.1:
                color = ("#c1b6a3", "#c4baa7")[row % 2]
            box(g, "parvis stone slab", color, x, y, -.012, width - .020, 2.78, .024)
    for sign in (-1, 1):
        for x in (8.0, 63.85):
            box(g, "longitudinal stone inlay", KERB, sign * x, 0, .003, .12, 154, .024)
        for i in range(-36, 37, 3):
            y = i * 2
            box(g, "cast drainage grate", "#66635a", sign * 62, y, .009, .23, .73, .022)
            for j in range(6):
                box(g, "drain slot", "#353832", sign * 62, y + .11 * (j - 2.5),
                    .022, .17, .035, .008)
    g.rod("axis centre plaque", "#75654f", (0, 0, .003), (0, 0, .025), .44, 24)
    g.rod("axis centre plaque bronze insert", "#ad9470", (0, 0, .025), (0, 0, .032), .35, 24)
    for y, name in ((-83.5, "Avenue Gustave Eiffel"), (83.5, "Quai Branly forecourt")):
        box(g, name, "#797a72", 0, y, -.095, 211, 12, .11)
        box(g, name + " limestone kerb", "#b8af99", 0, y * .926, -.005, 211, .27, .16)
        for x in range(-99, 100, 6):
            box(g, name + " road dash", "#cbc3aa", x, y, -.037, 2.8, .092, .006)


def bench(g, x, y, angle):
    def part(name, color, dx, dy, z, w, d, h):
        box(g, name, color, x + dx * cos(angle) - dy * sin(angle),
            y + dx * sin(angle) + dy * cos(angle), z, w, d, h, angle)

    for u in (-.78, .78):
        part("bench cast end", IRON, u, 0, .255, .09, .39, .49)
        part("bench back bracket", IRON, u, .20, .68, .09, .07, .52)
        part("bench armrest", IRON, u, 0, .71, .075, .43, .062)
    for i in range(5):
        part("bench oak seat slat", "#86664a", 0, (i - 2) * .085, .48, 1.9, .071, .055)
    for i in range(4):
        part("bench oak back slat", "#94714d", 0, .21, .61 + .078 * i, 1.9, .063, .066)


def lamp(g, x, y):
    for lo, hi, r in ((0, .20, .29), (.2, .46, .17), (.46, 1.07, .105),
                       (1.07, 4.12, .053), (4.01, 4.15, .12), (4.15, 4.26, .18)):
        g.rod("Paris lamp cast-iron pole", IRON, (x, y, lo), (x, y, hi), r, 10)
    skin(g, "lantern opal glazing", "#e7d7ab",
         [round_ring(x, y, 4.26, .17, .17, 6),
          round_ring(x, y, 4.68, .25, .25, 6)])
    for i in range(6):
        a = pi * i / 3
        g.rod("lantern frame", IRON, (x + .17*cos(a), y + .17*sin(a), 4.26),
              (x + .25*cos(a), y + .25*sin(a), 4.68), .017, 6)
    skin(g, "lantern cap", IRON, [round_ring(x, y, 4.68, .28, .28, 6),
                                   round_ring(x, y, 4.92, .035, .035, 6)])
    g.rod("lantern finial", IRON, (x, y, 4.91), (x, y, 5.00), .036, 8)


def kiosk(g, label, x, y, angle, wide=6.5):
    def part(name, color, u, v, z, w, d, h):
        box(g, label + " " + name, color, x + u * cos(angle) - v * sin(angle),
            y + u * sin(angle) + v * cos(angle), z, w, d, h, angle)

    part("foundation", KERB, 0, 0, .09, wide + .24, 3.54, .18)
    part("lower painted panels", "#5d6052", 0, 0, .66, wide, 3.32, 1.03)
    part("rear wall", "#626457", 0, 1.58, 1.9, wide, .16, 1.50)
    part("canopy fascia", "#474941", 0, -.08, 2.86, wide + .62, 4.28, .27)
    for side in (-1, 1):
        part("side glazing", "#768581", side * (wide / 2 - .08), 0, 1.91, .1, 3.18, 1.43)
        part("corner upright", IRON, side * (wide / 2 - .08), -1.57, 1.91, .14, .16, 1.53)
    for i in range(4):
        u = wide * ((i + .5) / 4 - .5)
        part("service glazing", "#697e7b", u, -1.59, 1.9, wide / 4 - .12, .08, 1.4)
        part("brass transaction sill", "#ac936b", u, -1.72, 1.15, wide / 4 - .15, .35, .07)
    part("header sign", "#a68d62", 0, -2.23, 2.86, wide * .66, .032, .16)


def paved_path(g, points):
    for a, b in zip(points, points[1:]):
        strip(g, "garden gravel walk", GRAVEL, a, b, .022, 2.9, .045)
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = hypot(dx, dy)
        for side in (-1, 1):
            ox, oy = -dy / length * 1.44 * side, dx / length * 1.44 * side
            strip(g, "garden stone edge", KERB, (a[0] + ox, a[1] + oy),
                  (b[0] + ox, b[1] + oy), .037, .11, .08)
    for x, y in points[1:-1]:
        g.rod("gravel walk bend", GRAVEL, (x, y, -.002), (x, y, .044), 1.42, 14)


def pond(g, rng, x, y, rx, ry):
    radii = [rng.uniform(.91, 1.08) for _ in range(28)]

    def ring(z, scale):
        return [(x + scale * r * rx * cos(i * pi / 14),
                 y + scale * r * ry * sin(i * pi / 14), z)
                for i, r in enumerate(radii)]

    # Triangulate the irregular water outline around a common centre.
    bottom = ring(.029, 1)
    top = ring(.065, 1)
    n = len(top)
    vertices = bottom + top + [(x, y, .029), (x, y, .065)]
    faces = []
    for a in range(n):
        b = (a + 1) % n
        faces.extend(((2 * n, b, a), (2 * n + 1, a + n, b + n),
                      (a, b, b + n), (a, b + n, a + n)))
    g.mesh("garden pond water", "#45655c", vertices, faces)
    edge = ring(.12, 1.015)
    for a, b in zip(edge, edge[1:] + edge[:1]):
        strip(g, "pond rough stone coping", rng.choice(("#807d64", "#918970", "#a4987c")),
              a, b, .103, .46, .17)
    for i in range(18):
        angle = rng.random() * 2 * pi
        r = rng.uniform(.14, .82)
        px, py = x + r * rx * cos(angle), y + r * ry * sin(angle)
        strip(g, "pond reflected ripple", rng.choice(("#58766a", "#648074")),
              (px, py), (px + rng.uniform(.4, 1.5), py + .07), .067, .028, .003)
    for i in range(39):
        angle = rng.uniform(.15, pi * .88) + (pi if i % 2 else 0)
        distance = rng.uniform(.94, 1.07)
        px, py = x + distance * rx * cos(angle), y + distance * ry * sin(angle)
        g.rod("waterside iris", "#687a42", (px, py, .05),
              (px + rng.uniform(-.16, .16), py + .11, rng.uniform(.31, .74)), .022, 5)


def crown(g, rng, label, x, y, z, radius, height, colors, compact=False):
    rings = []
    phase = rng.random() * pi
    sides = 6 if compact else 9
    jitter = [rng.uniform(.83, 1.15) for _ in range(sides)]
    profile = ((-.50, .42), (.05, 1), (.53, .25)) if compact else (
        (-.50, .34), (-.21, .88), (.12, 1), (.40, .63), (.53, .22))
    for elevation, scale in profile:
        rings.append([(x + scale * r * radius * cos(phase + i * 2 * pi / sides),
                       y + scale * r * radius * sin(phase + i * 2 * pi / sides),
                       z + height * elevation)
                      for i, r in enumerate(jitter)])
    # The jittered ring can be concave. Triangulate each cap around its centre.
    n = len(jitter)
    vertices = [p for ring in rings for p in ring]
    bottom, top = len(vertices), len(vertices) + 1
    vertices.extend(((x, y, rings[0][0][2]), (x, y, rings[-1][0][2])))
    faces = []
    for i in range(n):
        j = (i + 1) % n
        faces.extend(((bottom, j, i), (top, top - n - 1 + i, top - n - 1 + j)))
        for layer in range(len(rings) - 1):
            a, b = layer * n + i, layer * n + j
            faces.extend(((a, b, b + n), (a, b + n, a + n)))
    g.mesh(label, rng.choice(colors), vertices, faces)


def tree(g, rng, x, y, h, species):
    leafy = {
        "plane": ("#506139", "#657345", "#747d4d"),
        "chestnut": ("#485d37", "#5d703f", "#667747"),
        "willow": ("#6e7940", "#7e884e", "#899359"),
        "cedar": ("#465a48", "#516951", "#526653"),
    }[species]
    base = (x, y, .02)
    fork = (x + .07 * h / 10, y - .10 * h / 10, .48 * h)
    twig = (x - .02 * h / 10, y + .12 * h / 10, .81 * h)
    g.rod(species + " trunk", "#63513e", base, fork, h * .023, 10)
    g.rod(species + " leader", "#75614b", fork, twig, h * .013, 8)
    crown(g, rng, species + " crown", x, y, .84 * h, .196 * h, .32 * h, leafy)
    phase = rng.random() * 2 * pi
    for i in range(6):
        angle = phase + i * pi / 3
        radius = rng.uniform(.11, .19) * h
        px, py = x + radius * cos(angle), y + radius * sin(angle)
        z = rng.uniform(.63, .81) * h
        g.rod(species + " branch", "#725d46", fork, (px, py, z), .007 * h, 6)
        crown(g, rng, species + " foliage", px, py, z + .07 * h,
              rng.uniform(.11, .16) * h, h * (.40 if species == "willow" else .27), leafy)


def garden(g, rng, side):
    label = "east" if side > 0 else "west"
    box(g, label + " planted garden ground", "#788258", side * 84.7, 0, -.035, 41.6, 154, .07)
    pond(g, rng, side * 84, 9, 10, 20)
    paved_path(g, [(side * a, b) for a, b in (
        (66, -71), (73, -66), (75, -52), (72, -40), (70, -26),
        (72, -16), (71, -4), (70, 10), (71, 23), (74, 33),
        (79, 42), (76, 54), (68, 65), (65, 71))])
    paved_path(g, [(side * a, b) for a, b in (
        (72, -16), (83, -15), (94, -13), (98, -3), (99, 14),
        (97, 27), (90, 35), (79, 42))])
    for x, y in ((79, -23), (98, -33), (98, 39), (83, 55), (71, -58)):
        bench(g, side * x, y, pi / 2)
    for x, y in ((75, -46), (70, -19), (70, 30), (79, 46), (98, 18), (71, 62)):
        lamp(g, side * x, y)
    for x, y, h, species in (
        (95, -57, 11, "plane"), (85, -66, 13, "chestnut"), (100, -42, 10, "chestnut"),
        (82, -43, 11, "cedar"), (91, -31, 12, "plane"), (79, -29, 8, "chestnut"),
        (91, -18, 10, "willow"), (95, 1, 9, "willow"), (95, 19, 10, "willow"),
        (89, 33, 11, "plane"), (101, 45, 12, "chestnut"), (89, 48, 11, "cedar"),
        (82, 57, 19.8 if side < 0 else 13, "plane"), (94, 62, 12, "chestnut"),
        (99, 70, 10, "cedar"), (70, 71, 11, "chestnut")
    ):
        tree(g, rng, side * x, y, h, species)
    for i in range(100):
        y = -70 + 140 * i / 99
        x = side * rng.uniform(100.4, 104.6)
        crown(g, rng, label + " perimeter shrub", x, y, .45, rng.uniform(.40, 1.0),
              rng.uniform(.45, 1.1), ("#626c40", "#758052", "#5e6b43", "#818958"), compact=True)
    for centre in ((81, -36), (90, 43), (80, 64)):
        for i in range(18):
            a = rng.uniform(0, 2 * pi)
            r = rng.uniform(.2, 3.7)
            x, y = side * (centre[0] + cos(a) * r), centre[1] + sin(a) * r
            crown(g, rng, "mixed perennial bed", x, y, .25, .27, .43,
                  ("#838951", "#566744", "#99806b", "#abb189"), compact=True)

    bx, by = side * 76.5, 29.7
    for lo, hi, rx, ry, color in ((.02, .37, 4.7, 3.1, "#8a816c"),
                                   (.37, .53, 4.15, 2.8, KERB)):
        skin(g, label + " belvedere platform", color,
             [round_ring(bx, by, lo, rx, ry, 16), round_ring(bx, by, hi, rx, ry, 16)])
    rail = [(bx + 3.95 * cos(i * pi / 12), by + 2.63 * sin(i * pi / 12))
            for i in range(11, 25)]
    for x, y in rail:
        g.rod("belvedere baluster", IRON, (x, y, .49), (x, y, 1.43), .024, 6)
    for a, b in zip(rail, rail[1:]):
        strip(g, "belvedere rail", IRON, a, b, 1.42, .061, .054)
    for i in range(3):
        box(g, "belvedere entrance step", KERB, bx, by + 3.24 - i * .27,
            .075 + i * .075, 1.8, .35, .15 + i * .15)


def perimeter(g):
    # Opaque exporter: use slim glass edges and bright top lines to imply glazing.
    for y in (-75.7, 75.7):
        spans = [(-103, -18), (-10, 103)] if y < 0 else [(-103, -5), (5, 103)]
        for left, right in spans:
            count = ceil((right - left) / 3.0)
            for i in range(count):
                a = left + (right - left) * i / count
                b = left + (right - left) * (i + 1) / count
                box(g, "glazed perimeter limestone sill", STONE[1], (a+b)/2, y, .14,
                    b-a-.02, .32, .28)
                box(g, "glazed perimeter glass top edge", "#95a5a1", (a+b)/2, y, 3.0,
                    b-a-.018, .021, .029)
                box(g, "glazed perimeter glass edge", "#a3aca7", a, y, 1.63, .021, .019, 2.74)
                box(g, "glazing base shoe", IRON, a, y, .48, .12, .18, .52)
    for side in (-1, 1):
        x = side * 105
        spans = [(-75.7, -55), (-48, 75.7)] if side > 0 else [(-75.7, 53), (61, 75.7)]
        for start, end in spans:
            strip(g, "garden weathering steel top rail", "#795740", (x, start), (x, end),
                  3.21, .074, .06)
            strip(g, "garden weathering steel base rail", "#795740", (x, start), (x, end),
                  .22, .09, .09)
            count = ceil((end - start) / .62)
            for j in range(count + 1):
                y = start + (end - start) * j / count
                g.beam("splayed Corten garden fin", "#795740", (x, y, .22),
                       (x, y + (.12 if j % 2 else -.12), 3.18), .040, .09)


def landmarks(g, rng):
    x, y = -90, 47
    box(g, "historic chimney stone foundation", KERB, x, y, .30, 1.92, 1.92, .60)
    for i in range(24):
        z = .61 + .22 * i
        w = 1.46 - .021 * i
        box(g, "historic chimney mortar course", "#ae9482", x, y, z, w, w, .22)
        for j in range(3):
            u = (j - 1) * w / 3
            for sign in (-1, 1):
                v = sign * (w / 2 + .014)
                color = rng.choice(("#875744", "#92604d", "#aa7157"))
                box(g, "historic chimney brick", color, x + u, y + v, z, w / 3 - .019, .032, .192)
                box(g, "historic chimney brick", color, x + v, y + u, z, .032, w / 3 - .019, .192)
    for z, w in ((5.85, 1.20), (6.04, 1.39), (6.20, 1.33)):
        box(g, "historic chimney masonry crown", "#895d48", x, y, z, w, w, .17)
    box(g, "historic chimney dark flue", "#3f3b33", x, y, 6.289, .78, .78, .01)

    # Rocky terrace and cascade at the western pond.
    x, y = -83, 28
    for i in range(27):
        px, py = x + rng.uniform(-3.3, 3.3), y + rng.uniform(-.9, 2.5)
        if abs(px - x) < 1.05 and py < y + .9:
            continue
        h = rng.uniform(.39, 1.5)
        r = rng.uniform(.42, 1.05)
        phase = rng.random() * pi
        skin(g, "western grotto limestone boulder", rng.choice(("#8d856d", "#a39a81", "#777864")),
             [round_ring(px, py, .03, r, .8*r, 7, phase),
              round_ring(px + .13, py + .1, h, .63*r, .59*r, 7, phase)])
    for j in range(4):
        box(g, "grotto cascade ledge", "#85836c", x, y - .53*j, .69 - .16*j,
            1.52 - .12*j, .67, .19)
        box(g, "grotto cascade flow", "#759f92", x, y - .53*j - .24, .789 - .16*j,
            1.08 - .12*j, .26, .019)

    x, y = 43.8, 35.1
    for size, z, h in ((1.54, .12, .24), (1.29, .29, .10), (.83, 1.33, 1.98), (1.06, 2.42, .20)):
        box(g, "Gustave Eiffel bust stone pedestal", STONE[2], x, y, z, size, size, h)
    box(g, "Gustave Eiffel pedestal plaque", "#866838", x, y - .424, 1.84, .51, .018, .30)
    skin(g, "Bourdelle bust bronze shoulders", "#a78144",
         [round_ring(x, y, 2.50, .26, .19), round_ring(x, y, 2.64, .47, .25),
          round_ring(x, y, 2.88, .22, .16), round_ring(x, y, 3.02, .107, .105)])
    skin(g, "Bourdelle bust bronze head", "#b28d4c",
         [round_ring(x, y - .046, 2.97, .12, .13),
          round_ring(x, y - .028, 3.16, .153, .131),
          round_ring(x, y, 3.34, .146, .146),
          round_ring(x, y, 3.44, .067, .078)])
    box(g, "Bourdelle bust bronze nose", "#a98144", x, y - .148, 3.24, .054, .078, .084)


def build(g):
    """Emit the parvis and garden solids through the showcase geometry API."""
    rng = Random(1889)
    paving(g, rng)
    for name, sx, sy in (("North", 1, 1), ("East", 1, -1),
                         ("South", -1, -1), ("West", -1, 1)):
        x, y = sx * 51.4, sy * 51.4
        label = name + " pillar"
        for dx in (-6.5, 6.5):
            for dy in (-6.5, 6.5):
                footing(g, rng, label + " footing", x + dx, y + dy)
                substructure(g, label, x+dx, y+dy, sx, sy, dx, dy)
        portal(g, label, x, y, sy, name == "South")
        queue(g, label, x, y, sy, 4 if name in ("South", "North") else 6)
    for x in (-59, 59):
        for y in (-69, -16, 0, 16, 69):
            lamp(g, x, y)
        for y in (-20, -12, 12, 20):
            bench(g, x, y, pi / 2 if x < 0 else -pi / 2)
    for x, y in ((-57, -19), (-57, 19), (57, -19), (57, 19), (18, 70), (-18, -70)):
        g.rod("parvis cast waste bin", "#555a50", (x, y, .02), (x, y, .88), .24, 12)
        g.rod("parvis waste bin rim", IRON, (x, y, .86), (x, y, .91), .256, 12)
        g.rod("parvis waste bin opening", "#353832", (x, y, .907), (x, y, .913), .18, 12)
    kiosk(g, "West pillar visitor information", -31, 49, 0)
    kiosk(g, "South tickets", -35, -57, pi)
    kiosk(g, "Entrance 1 screening shelter", -14, -71.6, pi, 7.1)
    kiosk(g, "Entrance 2 screening shelter", 100.6, -46.2, pi, 6.2)
    paved_path(g, [(105, -51.5), (97, -51.5), (87, -54), (75, -52)])
    paved_path(g, [(-105, 57), (-94, 57), (-86, 55), (-76, 54)])
    for y in (-77.8, 77.8):
        for x in range(-32, 33, 4):
            if (y < 0 and -18 < x < -10) or (y > 0 and abs(x) < 5):
                continue
            g.rod("perimeter limestone bollard", STONE[1], (x, y, -.005),
                  (x, y, .66), .24, 10)
    for side in (-1, 1):
        garden(g, rng, side)
    perimeter(g)
    landmarks(g, rng)

def substructure(g, label, x, y, sx, sy, dx, dy):
    # Local u runs outwards along the pillar bisector. The hydraulic rooms
    # require an explicit transfer over the outer two gallery crossings.
    angle=pi/4 if sx==sy else -pi/4
    def mass(name,c,u,v,z,a,b,h):
        g.box(label+' '+name,c,(x+cos(angle)*u-sin(angle)*v,y+sin(angle)*u+cos(angle)*v,z),(a,b,h),angle)
    crossing=sx!=sy and dx*sx>0 and dy*sy>0
    if crossing:
        for side in (-1,1):
            mass('gallery side footing','#736c60',0,side*6.87,-5.8,10,2.1,2)
            mass('gallery abutment','#867461',0,side*6.64,-2.75,9.8,1.6,4.1)
        for i in range(9):
            mass('gallery transfer girder','#554538',i-4,0,-.57,.42,13.94,.24)
        return
    mass('bed concrete','#79766b',0,0,-5.8,10,5,2)
    for j in range(7):
        for k in range(4):
            mass('foundation masonry',STONE[(j+k)%3],(k-1.5)*2.5,0,-4.80+(j+.5)*4.35/7,2.491,4.99,4.35/7-.004)
    if sy>0:
        for sign in (-1,1):
            mass('caisson skirt','#514739',0,sign*2.52,-5.73,10.08,.04,2.14)
            mass('caisson end','#514739',sign*5.02,0,-5.73,.04,5,2.14)
            for k in range(11):
                mass('caisson angle stiffener','#705948',k-5,sign*2.57,-5.73,.085,.08,2.14)
