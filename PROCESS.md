# From historical sections to an inspectable tower

## Start with common dimensions

A digital tower can look convincing in silhouette while a lift passes straight through a beam. We worked from both ends of that problem. The [station table](src/tower.py) controls the taper. Short isolated studies of a bearing, a press, the brasserie and the summit let us review small connections at their own scale.

The [profile study by Weidman and Pinelis](https://imechanica.org/sites/default/files/Eiffel_Equation_Weidman_2004.pdf#page=3) informed the 29 bays. We adjusted the lower stations to the selected support and floor elevations. [Eiffel’s account](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=70) supplied the arrangement of the presses, sheaves and accumulators. We used modern operator descriptions and photographs to interpret the parts that changed over time. See the [reference register](docs/MODEL.md).

## Divide the work at physical interfaces

Louis directed the reconstruction with Codex. Four parallel modeling agents worked on the site, occupied decks, summit and hydraulic galleries. The integration pass authored the structural frame, ornaments, connecting stairs, fasteners, drive machinery and rope paths, then reconciled the modules against the same datums.

| Interface | Agreement between parts |
|---|---|
| Foundations → iron | Four bearings per pillar, 13 m square pitch, bearing tops at 6.50 m. |
| Iron → visitor decks | Corner recesses follow the leg envelopes at 57.63 and 115.73 m. |
| Press → inclined lift | Rotate the gallery frame a quarter-turn during export and join the six rope ends under each of two pillars. |
| Shaft → summit | Chords meet at ±5.05 m in plan and 269 m elevation. The lifts continue to the observation floor. |

Each generator calls the same [geometry routines](src/geometry.py). Beams, rods, box sections and custom polyhedra become closed triangle meshes. The writer groups them by location, part and finish. A browser selection therefore identifies an assembly, which can contain a row of rivets. Stable keys depend on generation order.

## Review what leaves the writer

We reopened the IFC with IFC-Lite and rendered the decoded triangles. The outside view exposed mirrored lettering. An isolated cabin showed a transverse beam piercing the glazing. A section through the summit showed the traction drive beneath the intended stop. We corrected the sign orientation, moved the supports, extended the guides and provided openings at the landing. The signed-volume audit caught four inward-facing valve wheels.

The [review register](docs/REVIEW.md) separates those fixes from assumptions that would require original installation drawings or a measured survey. The [checks](checks/) preserve actual export and browser results.

## Explore the source

- [Iron and arches](src/tower.py), [built-up shoes](src/shoes.py), [fasteners](src/fasteners.py) and [cornice](src/cornice.py)
- [Site](src/site.py), [visitor decks](src/decks.py), [stairs](src/steps.py) and [summit](src/summit.py)
- [Hydraulics](src/hydraulics.py), [cars](src/cars.py) and [drives](src/drives.py)
- [IFC writer](src/writer.mjs), [WASM decoder](src/decode.mjs), [renderer](src/render.py), [explorer](src/inspect.js) and [selection export](src/split.js)

For another editable study at a different scale, visit [Manhattan IFC](https://github.com/louistrue/manhattan-ifc).
