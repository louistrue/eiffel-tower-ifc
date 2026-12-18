"""Eiffel Tower summit, in metres with Z up."""
from math import atan2, cos, dist, pi, sin

IRON = "#87694e"
EDGE = "#9b8062"
DARK = "#594a3b"
DECK = "#6e6860"
ZINC = "#a29e90"
PANEL = "#bab6a7"
RED = "#a84d38"
WOOD = "#63412c"


def _outline(half, cut):
    return [(-half + cut, -half), (half - cut, -half), (half, -half + cut),
            (half, half - cut), (half - cut, half), (-half + cut, half),
            (-half, half - cut), (-half, -half + cut)]


def _pairs(points):
    return zip(points, points[1:] + points[:1])


def _loft(g, name, color, bottom, top, low, high):
    """Closed convex solid, with both input outlines counterclockwise."""
    count = len(bottom)
    vertices = [(x, y, low) for x, y in bottom] + [(x, y, high) for x, y in top]
    triangles = []
    for i in range(1, count - 1):
        triangles.extend(((0, i + 1, i), (count, count + i, count + i + 1)))
    for i in range(count):
        j = (i + 1) % count
        triangles.extend(((i, j, j + count), (i, j + count, i + count)))
    g.mesh(name, color, vertices, triangles)


def _plate(g, name, color, outline, low, high):
    _loft(g, name, color, outline, outline, low, high)


def _at(a, b, fraction, z):
    return (a[0] + (b[0] - a[0]) * fraction, a[1] + (b[1] - a[1]) * fraction, z)


def _band(g, name, color, a, b, low, high, depth):
    angle = atan2(b[1] - a[1], b[0] - a[0])
    g.box(name, color, _at(a, b, .5, (low + high) / 2),
          (dist(a, b), depth, high - low), angle)


def _shaft_member(g, name, color, a, b, width, depth=None):
    """Trim the incoming member ends flush with the z=269 shaft seam."""
    if a[2] != 269 or b[2] == 269:
        g.beam(name, color, a, b, width, depth)
        return
    angle = atan2(b[1] - a[1], b[0] - a[0])
    c, s = cos(angle), sin(angle)
    run = (depth or width) * dist(a, b) / (b[2] - a[2])
    offsets = [(c * u - s * v, s * u + c * v) for u, v in (
        (-run / 2, -width / 2), (run / 2, -width / 2),
        (run / 2, width / 2), (-run / 2, width / 2),
    )]
    bottom = [(a[0] + x, a[1] + y) for x, y in offsets]
    top = [(b[0] + x, b[1] + y) for x, y in offsets]
    _loft(g, name, color, bottom, top, a[2], b[2])


def _frame(g, name, levels, width):
    """Four-face braced frame with square sections given as (z, half-width)."""
    signs = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    rings = [[(x * half, y * half, z) for x, y in signs] for z, half in levels]
    for low, high in zip(rings, rings[1:]):
        for i, (a, b) in enumerate(_pairs(low)):
            j = (i + 1) % 4
            _shaft_member(g, name + " chord", IRON, a, high[i], width)
            ledger_width = width * .65
            if a[2] == 269:
                _band(g, name + " ledger", EDGE, a[:2], b[:2], 269, 269 + ledger_width, ledger_width)
            else:
                g.beam(name + " ledger", EDGE, a, b, ledger_width)
            _shaft_member(g, name + " diagonal", IRON, a, high[j], width * .47)
            _shaft_member(g, name + " counter-diagonal", DARK, b, high[i], width * .40)
    for a, b in _pairs(rings[-1]):
        g.beam(name + " crown ledger", EDGE, a, b, width * .65)


def _guards(g, name, outline, z, height, pitch, screened=False):
    for a, b in _pairs(outline):
        divisions = max(1, round(dist(a, b) / pitch))
        for i in range(divisions):
            t = i / divisions
            g.beam(name + " stanchion", IRON, _at(a, b, t, z),
                   _at(a, b, t, z + height), .052)
        for level in (.13, height * .52, height):
            g.beam(name + " rail", EDGE, (*a, z + level), (*b, z + level), .055)
        if screened:
            wires = max(1, round(dist(a, b) / .17))
            for i in range(wires):
                t = (i + .5) / wires
                g.beam(name + " screen vertical", DARK, _at(a, b, t, z + .12),
                       _at(a, b, t, z + height), .012)
            for fraction in (.23, .38, .65, .80):
                g.beam(name + " screen horizontal", DARK, (*a, z + height * fraction),
                       (*b, z + height * fraction), .012)


def _support(g, outline):
    # The first ring shares the incoming shaft's four chord centrelines.
    _frame(g, "Summit shaft", [(269, 5.05), (271.1, 5.08), (273.3, 5.13),
                              (275.88, 5.21)], .28)
    for x in (-1, 1):
        for y in (-1, 1):
            for end_x, end_y in ((7.90, 6.43), (6.43, 7.90)):
                path = [(x * 5.05, y * 5.05, 269)]
                for t in (.27, .52, .76, 1):
                    flare = t ** 1.55
                    path.append((x * (5.05 + (end_x - 5.05) * flare),
                                 y * (5.05 + (end_y - 5.05) * flare), 269 + 6.88 * t))
                for a, b in zip(path, path[1:]):
                    _shaft_member(g, "Flared deck bracket", EDGE, a, b, .23, .35)
                g.beam("Deck bracket inner web", IRON, path[1],
                       (x * 5.21, y * 5.21, 275.88), .13)
    for a, b in _pairs(outline):
        for i in range(5):
            p = _at(a, b, (i + .5) / 5, 275.89)
            inner = (p[0] * .59, p[1] * .59, 274.48)
            g.beam("Underside radial truss", DARK, inner, p, .14)
            g.beam("Deck radial joist", IRON, (inner[0], inner[1], p[2]), p, .14)


def _observation_room(g, outline):
    z = 276.13
    # Leave a 5 m square opening for the incoming pair of lifts.
    for a, b in _pairs(outline):
        i = (max(-2.5, min(2.5, a[0])), max(-2.5, min(2.5, a[1])))
        j = (max(-2.5, min(2.5, b[0])), max(-2.5, min(2.5, b[1])))
        polygon = [a, b, j, i] if i != j else [a, b, i]
        from decks import subtract
        for part in subtract(polygon,(2.55,3.70,-1.95,2.04)):
            _plate(g, "Enclosed observation floor", DECK, part, z - .25, z)
        _band(g, "Deep summit fascia", IRON, a, b, z - .38, z + 1.03, .20)
        _band(g, "Window sill", EDGE, a, b, z + 1.03, z + 1.16, .26)
        _band(g, "Window head and cornice", EDGE, a, b, z + 2.34, 278.91, .24)
        divisions = max(2, round(dist(a, b) / 1.05))
        for i in range(divisions):
            t = i / divisions
            g.beam("Observation window mullion", IRON, _at(a, b, t, z + 1.12),
                   _at(a, b, t, z + 2.40), .095)
            _band(g,"Observation glazing","#91b2b6",_at(a,b,t,0)[:2],_at(a,b,(i+1)/divisions,0)[:2],z+1.12,z+2.40,.019)
            angle = atan2(b[1] - a[1], b[0] - a[0])
            g.box("Fascia inset panel", EDGE, _at(a, b, (i + .5) / divisions, z + .31),
                  (dist(a, b) / divisions - .11, .29, .66), angle)
    for x in (-2.5, 0, 2.5):
        for y in (-2.5, 2.5):
            g.beam("Summit lift jamb", DARK, (x, y, 269.24), (x, y, 278.45), .12)
    for x in (-1.24, 1.24):
        for side in (-1,1):
            g.box("Lift landing sill", ZINC, (x, side*2.29, z - .07), (2.37, .42, .14))
        for y in (-2.29, 2.29):
            g.box("Lift door leaf", "#847b69", (x, y, z + 1.07), (1.78, .11, 2.14))
        for y in (-2.25, 2.25):
            g.box("Lift top crosshead", IRON, (x, y, 278.44), (2.42, .25, .20))
    for x in (-2.55, 2.55):
        g.box("Lift enclosure side", "#918577", (x, 0, z + 1.17), (.10, 4.95, 2.34))
    g.box("Champagne bar front", DARK, (-5.52, 1.1, z + .52), (.64, 2.05, 1.04))
    g.box("Champagne bar counter", WOOD, (-5.52, 1.1, z + 1.08), (.78, 2.18, .11))


def _terrace(g, outline):
    z = 279.11
    # Full-width side slabs stop at the stairwell edges.
    south = [(-8, -6.48), (-6.48, -8), (6.48, -8), (8, -6.48), (8, 0), (-8, 0)]
    _plate(g, "Open summit terrace", DECK, south, 278.87, z)
    north_west = [(-8, 0), (2.8, 0), (2.8, 8), (-6.48, 8), (-8, 6.48)]
    north_east = [(4.1, 0), (8, 0), (8, 6.48), (6.48, 8), (4.1, 8)]
    from decks import subtract
    for part in subtract(north_west,(-2.45,2.45,.81,2.27)):
        _plate(g, "Open summit terrace", DECK, part, 278.87, z)
    for x in (-2.52,2.52):
        g.box("Machine room wall",IRON,(x,1.57,280.47),(.14,2.09,2.72))
    for x in (-1.88,-.63,.63,1.88):
        g.box("Machine room access panel",DARK,(x,2.6,280.47),(1.23,.10,2.72))
        for j in range(10):
            g.box("Cooling louvre",EDGE,(x,2.68,280.7+.09*j),(.88,.105,.042))
    _plate(g, "Open summit terrace", DECK, north_east, 278.87, z)
    _plate(g, "Stair top landing", DECK, [(2.8, 5.92), (4.1, 5.92), (4.1, 8), (2.8, 8)], 278.87, z)
    _plate(g, "Stair lower edge landing", DECK, [(2.8, 0), (4.1, 0), (4.1, 1.03), (2.8, 1.03)], 278.87, z)
    _guards(g, "Outdoor visitor screen", outline, z, 1.85, 1.02, True)
    for a, b in _pairs(outline):
        _band(g, "Terrace perimeter edge", EDGE, a, b, 278.83, z + .11, .19)
    for i in range(17):
        tread_z = 276.13 + (z - 276.13) * (i + 1) / 17
        g.box("Summit stair tread", ZINC, (3.45, 1.17 + .28 * i, tread_z - .045),
              (1.18, .29, .09))
    for x in (2.83, 4.07):
        g.beam("Summit stair stringer", DARK, (x, 1.03, 276.13), (x, 5.92, z - .085), .09, .15)
        g.beam("Summit stair handrail", IRON, (x, 1.03, 277.13), (x, 5.92, z + 1), .045)
        g.beam("Stairwell landing guard", IRON, (x, 1.03, z + 1), (x, 5.92, z + 1), .05)
        for y in (1.03, 2.25, 3.48, 4.70, 5.92):
            g.beam("Stairwell stanchion", IRON, (x, y, z), (x, y, z + 1), .05)


def _office(g):
    z = 279.11
    # The exhibit opens toward the south visitor walk through display windows.
    for x in (-2.72, 2.72):
        g.box("Office side partition", "#9e8b73", (x, -1.27, z + 1.23), (.15, 3.40, 2.46))
    g.box("Office rear partition", "#b2a087", (0, .42, z + 1.23), (5.44, .16, 2.46))
    g.box("Office wood floor", WOOD, (0, -1.27, z + .032), (5.3, 3.30, .064))
    g.box("Office carpet", "#814635", (0, -1.27, z + .07), (3.47, 2.42, .015))
    g.box("Office display sill", IRON, (0, -3.0, z + .42), (5.44, .16, .84))
    g.box("Office display lintel", IRON, (0, -3.0, z + 2.39), (5.44, .20, .22))
    for x in (-2.67, -.89, .89, 2.67):
        g.box("Office display window frame", IRON, (x, -3.0, z + 1.57), (.09, .17, 1.50))
    g.box("Office ceiling", "#8b7964", (0, -1.27, z + 2.52), (5.58, 3.58, .15))
    g.box("Writing desk top", WOOD, (-.80, -1.15, z + .78), (1.64, .73, .10))
    for x in (-1.49, -.11):
        for y in (-1.41, -.89):
            g.box("Writing desk leg", WOOD, (x, y, z + .38), (.10, .10, .76))
    g.box("Desk papers", "#dfd2a4", (-1.03, -1.12, z + .837), (.38, .29, .014), .18)
    g.box("Office cabinet", WOOD, (1.96, -.03, z + .79), (.87, .51, 1.58))
    for x in (1.75, 2.16):
        g.box("Cabinet door inset", "#7c5336", (x, -.294, z + .79), (.35, .024, 1.40))
    g.box("Edison phonograph case", WOOD, (-.31, -1.16, z + .875), (.39, .26, .09))
    g.rod("Phonograph cylinder", "#3d3731", (-.43, -1.16, z + .96),
          (-.19, -1.16, z + .96), .052, 12)
    horn = [(.039, -.002), (.055, .058), (.101, .105)]
    for (r1, h1), (r2, h2) in zip(horn, horn[1:]):
        rings = [[(-.38 + r * cos(i * pi / 6), -1.14 + r * sin(i * pi / 6))
                  for i in range(12)] for r in (r1, r2)]
        _loft(g, "Phonograph horn", "#a78b52", *rings, z + 1.00 + h1, z + 1.00 + h2)
    g.box("Exhibit wall wood dado", WOOD, (0, .323, z + .42), (5.30, .045, .78))
    for x in (-2.05, -.95, .15, 1.25):
        g.box("Office wall picture frame", WOOD, (x, .315, z + 1.65), (.44, .07, .57))
        g.box("Office framed print", "#aaa086", (x, .272, z + 1.65), (.35, .022, .48))
    for x, y, angle in ((-1.1, -.36, pi), (1.0, -1.98, -.62)):
        g.box("Upholstered chair seat", "#754332", (x, y, z + .44), (.52, .50, .11), angle)
        p = (x - .21 * sin(angle), y + .21 * cos(angle))
        g.box("Upholstered chair back", WOOD, (*p, z + .78), (.51, .10, .67), angle)
        for dx in (-.20, .20):
            for dy in (-.19, .19):
                p = (x + dx * cos(angle) - dy * sin(angle), y + dx * sin(angle) + dy * cos(angle))
                g.box("Chair leg", WOOD, (*p, z + .23), (.055, .055, .38), angle)
    for name, x, y, height, clothes in (
        ("Gustave Eiffel", -1.10, -.37, 1.28, "#393430"),
        ("Claire Eiffel", .22, -.36, 1.63, "#574357"),
        ("Thomas Edison", 1.15, -1.83, 1.26, "#514b43"),
    ):
        bottom = z + (.44 if height < 1.4 else .10)
        g.box(name + " garment", clothes, (x, y, (bottom + z + height - .13) / 2),
              (.38, .26, z + height - .13 - bottom))
        g.rod(name + " head", "#c29a7d", (x, y, z + height - .14),
              (x, y, z + height + .06), .094)
    for x in (-6.2, 6.2):
        g.rod("Viewing scope pedestal", DARK, (x, -5.2, z), (x, -5.2, z + 1.16), .075)
        g.rod("Viewing scope", ZINC, (x, -5.05, z + 1.18), (x, -5.53, z + 1.27), .122)


def _equipment(g):
    for z, half, cut in ((281.98, 6.86, 1.2), (286.64, 6.31, 1.16),
                         (290.85, 3.72, .74), (296.42, 2.72, .51),
                         (300.62, 1.68, .32), (310.4, 1.32, .25),
                         (322.9, 1.90, .36)):
        outline = _outline(half, cut)
        _plate(g, "Broadcast maintenance platform", DARK, outline, z - .17, z)
        _guards(g, "Maintenance platform", outline, z, .98, .88)
    for z, size, height in ((282.0, 8.7, 1.72), (283.72, 7.15, 2.81), (286.64, 4.72, 2.22)):
        _plate(g, "Summit equipment housing", "#786b59", _outline(size / 2, .72), z, z + height)
    _frame(g, "Upper iron crown", [(286.48, 4.56), (288.8, 3.14), (291.5, 2.06),
                                   (294.1, 1.57), (297.0, 1.30), (300.62, 1.04)], .145)
    _frame(g, "Broadcast mast", [(300.62, 1.04), (303.1, .95), (305.5, .91),
                                 (308, .89), (310.4, .86)], .116)
    for turn in range(4):
        u, v = round(cos(turn * pi / 2)), round(sin(turn * pi / 2))
        for z, radius in ((282.35, 5.85), (286.98, 5.42), (290.87, 3.12), (296.58, 1.99)):
            for offset in (-1.12, 0, 1.06):
                x, y = radius * u - offset * v, radius * v + offset * u
                size = 1.42 if offset == 0 else .84
                g.rod("Aerial equipment mount", DARK, (x, y, z - .38), (x, y, z + size + .20), .040)
                g.box("Directional broadcast panel", PANEL, (x + .12 * u, y + .12 * v, z + size / 2),
                      (.17, .33, size), turn * pi / 2)
                g.beam("Aerial equipment outrigger", IRON, (x - .5 * u, y - .5 * v, z),
                       (x, y, z), .065)
        for z, radius, side in ((285.72, 5.49, -2.44), (288.04, 4.92, 2.42), (292.05, 2.7, .66)):
            x, y = radius * u - side * v, radius * v + side * u
            deck = 281.98 if z < 286 else 286.64 if z < 290 else 290.85
            foot = (x-.24*u,y-.24*v,deck)
            top = (*foot[:2],z)
            g.rod("Dish stanchion", DARK, foot, top, .05)
            g.rod("Dish mounting foot", IRON, foot, (*foot[:2],deck+.09), .18, 12)
            g.beam("Dish bracket", IRON, (foot[0]-.42*u,foot[1]-.42*v,deck), (*foot[:2],deck+.77), .065)
            g.rod("Microwave dish mount", DARK, (x - .25 * u, y - .25 * v, z),
                  (x, y, z), .076)
            g.rod("Microwave dish face", ZINC, (x, y, z), (x + .12 * u, y + .12 * v, z), .32, 12)
        for z in (301.22, 303.17, 305.12, 307.07, 309.02):
            g.beam("Mast panel bearer", IRON, (.93*u-.98*v,.93*v+.98*u,z),(.93*u+.98*v,.93*v-.98*u,z),.09)
            g.box("Mast broadcast panel", "#a39c89", (.99 * u, .99 * v, z),
                  (.18, .38, 1.39), turn * pi / 2)
        g.rod("Peripheral whip aerial", ZINC, (5.91 * u - 1.8 * v, 5.91 * v + 1.8 * u, 286.64),
              (5.91 * u - 1.8 * v, 5.91 * v + 1.8 * u, 291.55), .024)
        g.rod("Obstruction light standard", DARK,(1.58*u,1.58*v,322.9),(1.58*u,1.58*v,323.45),.048)
        g.box("Aviation obstruction light", RED, (1.58 * u, 1.58 * v, 323.48), (.21, .21, .31))

    g.rod("Upper television antenna core", DARK, (0, 0, 309.95), (0, 0, 323.16), .36, 12)
    for i in range(12):
        z = 310.66 + i * 1.04
        for x, y in ((-.29, 0), (.29, 0), (0, -.29), (0, .29)):
            g.box("Upper television antenna radome", PANEL, (x, y, z),
                  (.20 if x else .42, .20 if y else .42, .87))
    g.rod("DAB+ mast adapter", DARK, (0, 0, 322.89), (0, 0, 324.06), .22, 12)
    g.rod("DAB+ flange", ZINC, (0, 0, 323.82), (0, 0, 324.17), .31, 12)
    for low, high, radius, color in ((324.0, 324.37, .22, ZINC), (324.37, 325.25, .16, PANEL),
                                    (325.25, 329.61, .12, "#d1cfc4"), (329.61, 330.0, .076, ZINC)):
        g.rod("2022 TDF DAB+ aerial", color, (0, 0, low), (0, 0, high), radius, 12)


def build(g):
    """Append the summit to the caller's geometry sink."""
    outline = _outline(8, 1.52)
    _support(g, outline)
    _observation_room(g, outline)
    _terrace(g, outline)
    _office(g)
    _equipment(g)
