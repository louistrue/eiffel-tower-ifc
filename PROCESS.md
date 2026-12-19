# From historical sections to an inspectable tower

## Start with common dimensions

A digital tower can look convincing in silhouette while a lift passes straight through a beam. We worked from both ends of that problem. The [station table](src/tower.py) controls the taper. Short isolated studies of a bearing, a press, the brasserie and the summit let us review small connections at their own scale.

The [profile study by Weidman and Pinelis](https://imechanica.org/sites/default/files/Eiffel_Equation_Weidman_2004.pdf#page=3) informed the 29 bays. We adjusted the lower stations to the selected support and floor elevations. [Eiffel’s account](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=70) supplied the arrangement of the presses, sheaves and accumulators. We used modern operator descriptions and photographs to interpret the parts that changed over time. See the [reference register](docs/MODEL.md).

## Divide the work at physical interfaces

Louis directed the reconstruction with Codex. Four parallel modeling agents worked on the site, occupied decks, summit and hydraulic galleries. The integration pass authored the structural frame, ornaments, connecting stairs, fasteners, drive machinery and rope paths, then reconciled the modules against the same datums.

| Interface | Agreement between parts |
|---|---|
| Foundations → iron | Four bearings per pillar, 13 m square pitch, centres of inclined bearing planes at 6.50 m. |
| Iron → visitor decks | Corner recesses follow the leg envelopes at 57.63 and 115.73 m. |
| Press → inclined lift | Rotate the gallery frame a quarter-turn during export and join the six rope ends under each of two pillars. |
| Shaft → summit | Chords meet at ±5.05 m in plan and 268.373 m elevation. The lifts continue to the observation floor. |

Each generator calls the same [geometry routines](src/geometry.py). The original finish groups made an entire row of identical rivets a single selection. In v2 the collector records the physical part, enclosing assembly and source role before display batching. The [role catalogue](src/catalog.tsv) distinguishes a guide from a brace even when they share a finish. The [semantic model guide](SEMANTICS.md) shows how to traverse the exported relationships.

## Review what leaves the writer

We reopened the IFC with IFC-Lite and rendered the decoded triangles. The outside view exposed mirrored lettering. An isolated cabin showed a transverse beam piercing the glazing. A section through the summit showed the traction drive beneath the intended stop. We corrected the sign orientation, moved the supports, extended the guides and provided openings at the landing. The signed-volume audit caught four inward-facing valve wheels.

The [review register](docs/REVIEW.md) separates those fixes from assumptions that would require original installation drawings or a measured survey. The [checks](checks/) preserve actual export and browser results.

## Recheck the connections in section

In the first edition the bearing rods ran vertically under a horizontal base, the arch springing missed the relationship to the pillar and short struts under the third floor ended in space. Comparing the sectional views with the plates exposed all three errors. The revised bearing uses a local frame normal to the inclined chord. The arch returns have their own stone seats and transverse ties. The crown braces now share their end nodes with the panel frame. [Junction tests](src/junctions.py) exercise those relationships each time the model is built.

The [contact scan](src/contacts.cpp) checks solid pairs after spatial filtering. Concave pieces use a conservative envelope, so openings in them can register as contact. A graph of touching parts caught a small break below the antenna and loose objects inside the public rooms. We also inspected the lift runs, relocated the south guide paths, separated the return ropes from the cars and trimmed the stair and deck openings. These offsets are inferred from available room. The whole-tower scan uses the cars in their displayed positions. The [west carriage check](src/travel.py) adds a separate continuous translation test over the straight lower track between floor elevations of 19.85 and 30.85 m. For each moving part, it projects the convex hull of both endpoint positions against stationary geometry using the original faces, extrusion faces and edge cross products. It uses a 0.1 mm reporting tolerance. The changing length of the six carrier ropes is excluded. This test covers the ascent in the film. It cannot establish clearances at other positions, at the station stops or during a change in inclination.

Read [layer counts](checks/contacts.tsv) alongside [overlaps over 50 mm](checks/deep.tsv) and the [selected interface list](checks/interfaces.tsv). A rail bracket meeting a girder and a cable piercing a slab can both register as overlaps. The groups include embedded anchors, intersecting structural connections and simplified fit-outs. Unresolved joint penetrations remain. We have no fabrication details to establish the exact coping of every section or the placement of every fastener.

## Explore the source

- [Iron and arches](src/tower.py), [built-up shoes](src/shoes.py), [fasteners](src/fasteners.py) and [cornice](src/cornice.py)
- [Site](src/site.py), [visitor decks](src/decks.py), [stairs](src/steps.py) and [summit](src/summit.py)
- [Hydraulics](src/hydraulics.py), [cars](src/cars.py) and [drives](src/drives.py)
- [IFC author](src/author.py), [connections](src/relations.py), [WASM decoder](src/decode.mjs), [renderer](src/render.py), [explorer](src/inspect.js) and [selection export](src/split.js)

For another editable study at a different scale, visit [Manhattan IFC](https://github.com/louistrue/manhattan-ifc).
