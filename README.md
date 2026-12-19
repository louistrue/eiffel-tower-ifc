# La Tour Eiffel · Paris

[![From the esplanade, looking up through the riveted arches and the opening in the first floor](docs/Views/Parvis.png)](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)

**[▶ Eiffel Tower · 57-second film · 1080p MP4](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel-Film.mp4)**　Follow the cables from the hydraulic press into the inclined lift, then ride up through the ironwork. The lift motion illustrates the mechanism.

**[Explore in 3D ↗](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)**　·　**[Download the IFC ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel.ifc)**　·　**[Offline edition ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel-offline.zip)**　·　[Gallery](https://louistrue.github.io/eiffel-tower-ifc/)　·　[All 11 layers](https://github.com/louistrue/eiffel-tower-ifc/releases/tag/v1.0.0)

I directed this 330 m reconstruction through a T3 Code thread. I set the brief, asked to see the work in progress and sent the agents back through the assembled model for a correction pass. **I wrote no code.** The Codex agents wrote the generators, IFC tools and explorer. The model views come from geometry read back from the IFC. I’ve paired them with period drawings so you can see where the agents followed the record and where they had to interpret it.

The tower was the second of two studies I directed this way. [Manhattan in IFC](https://github.com/louistrue/manhattan-ifc) took IFC-Lite to city scale. In Paris I wanted the view from across the gardens to hold up all the way down to the exposed thread on an anchor rod.

## How we built it in T3 Code

**44 minutes** from the first brief to the checked tower on 18 December 2026. Three agents started with different parts of the structure. My request to follow the lift mechanism down to its fasteners brought in a fourth.

| Codex model | Responsibility | Uncached input | Cached input | Output |
| --- | --- | ---: | ---: | ---: |
| **GPT-6.3 Astra** | Built the iron frame, stairs and connections, assembled the tower and checked the IFC | 278,388 | 22,169,729 | 61,631 |
| **GPT-6.2 Sol** | Modeled the site, visitor decks, summit and hydraulic machinery in four delegated runs | 221,515 | 3,280,419 | 56,869 |
| **Total tokens** | | **499,903** | **25,450,148** | **118,500** |

*98% of input was cached as the agents reused context. T3 recorded tokens across overlapping runs, including reasoning in output. Time and tokens cover modeling and checks. Publishing took another 7 minutes.*

## From the drawing board to the esplanade

| 1887 elevation | IFC elevation |
| --- | --- |
| [![Eiffel office plate I with a frontal elevation, platform heights and the original summit](docs/Sources/eiffel-plate-i-elevation.jpg)](docs/Sources/eiffel-plate-i-elevation.jpg) | [![Frontal model elevation with the modern summit and underground machine galleries](docs/Views/Elevation.png)](docs/Views/Elevation.png) |
| The Eiffel office drawing shows the stepped profile, crossed bracing and original summit. [Plate I, fig. 1, public domain](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_01.jpg) | The four pillars narrow to a single shaft above the second floor. The visitor floors and the antenna that takes the model to 330 m reflect the modern tower. [Whole-tower render](docs/Views/Paris.png) |

Astra set out the ironwork with the 29-panel sequence published by Weidman and Pinelis and adjusted the lower stations to the chosen support and floor heights. Those dimensions gave the site, visitor-deck and summit agents common points to build to. You can see where that coordination mattered at the visitor floors, where the corners of the deck have to clear the inclined legs. [Panel table](https://imechanica.org/sites/default/files/Eiffel_Equation_Weidman_2004.pdf#page=3) · [Dimensioned model elevation](docs/Elevation.svg) · [How the parts meet](PROCESS.md)

[![Model close-up looking through the openwork arch and two layers of lattice](docs/Views/Arc.png)](docs/Views/Arc.png)

The elevation gives the overall shape of the arch. A contemporary frontal photograph helped the agent read the openwork within it and see the paired diagonals below the first floor. In the IFC those pieces have depth and are modeled separately, which is why you can look through them from the plaza. The deck itself has a real central opening, with the glass-floor band set around it. [Frontal photograph by Benh Lieu Song](https://commons.wikimedia.org/wiki/File:Tour_Eiffel_Wikimedia_Commons.jpg) · [First-floor render](docs/Views/Premier.png) · [Sources and dimensions](docs/MODEL.md)

## What holds one leg down?

| Bearing section through masonry | Isolated bearing from the IFC |
| --- | --- |
| [![Original section showing the lower chord and two anchors embedded in masonry](docs/Sources/eiffel-plate-vi-bearing.jpg)](docs/Sources/eiffel-plate-vi-bearing.jpg) | [![IFC close-up of the sloping girder, reinforcing ribs, bearing and projecting anchor rods](docs/Views/Joint.png)](docs/Views/Joint.png) |
| The section follows the two long anchors from the foot of the chord into the masonry. [Eiffel office, plate VI, figs. 1–2, public domain](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_06.jpg) | The detail IFC removes the surrounding masonry and shortens the chord so the ribs, shims and cast shoe are visible. [Bearing IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Bearing.ifc) |

When I asked for nuts and bolts, the agent went back to the technical description of the supports. The revised tower had 16 hollow cast shoes with shims, steel counter-shoes and two principal anchor rods per shoe. The agent added seams and cover strips to the lower chord plates and modeled the exposed threads as helices. An audit of the isolated bearing caught triangles facing inward on those threads. The agent corrected the winding before folding the details back into the whole tower. Rivet spacing and thread pitches are representative. [Technical description](https://www.merveilles-du-monde.com/Tour-Eiffel/Description-de-la-tour-Eiffel.php) · [Thread close-up](docs/Views/Filetage.png) · [Anchor-nut IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Anchor-nuts.ifc)

## A lift that starts underground

[![Eiffel’s original longitudinal and plan drawings of one Fives-Lille press](docs/Sources/eiffel-fig-7-press.jpg)](docs/Sources/eiffel-fig-7-press.jpg)

*Fives-Lille press, shown in longitudinal section above and plan below. Trace the long plunger between the moving carriage on the left and the fixed sheaves on the right. Gustave Eiffel, La Tour Eiffel en 1900 (published 1902), printed p. 52, fig. 7, public domain. The scan is cropped and rotated for reading.* [Original page](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=72) · [Scan record](https://commons.wikimedia.org/wiki/File:La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf)

[![Full-length IFC render of one hydraulic press, its supports and the two sheave banks](docs/Views/Press.png)](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)

*The same mechanism in the model, viewed from the opposite side. The fixed sheaves sit to the left and the moving carriage to the right. The model freezes the piston mid-stroke, with its supports and rope paths exposed.* [Inspect the press in 3D](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)

I wanted to follow the lift from its machinery to the passenger car. The fourth agent built the east and west galleries from Eiffel’s account, which describes a 402 mm plunger, 3 m sheaves and three ropes per press. The moving block changes the length of eight rope parts, so one metre of carriage travel takes up or releases eight metres of rope in the idealized arrangement. The tower integration carried six ropes up each hydraulic pillar and checked all twelve handoffs from the basement into the inclined runs. Gallery lengths, sheave offsets and pipe routes are adapted to the modeled space. [Machinery sources and assumptions](docs/Sources/hydraulics.md) · [Hydraulics IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Hydraulics.ifc)

When I asked to see work in progress, a close-up showed the return sheaves lacked a support. The agent added a footing and a frame for the cable tensioners, then reopened all 44 products in the isolated press IFC. [Moving carriage detail](docs/Views/Wheel.png) · [Ropes around the sheave banks](docs/Views/Mouflage.png)

## Where the drawing ends and the correction pass begins

| Historic double-deck vehicle | The model’s inclined car |
| --- | --- |
| [![Original drawing with two passenger cabins, shown as a half section and half exterior elevation](docs/Sources/eiffel-fig-9-cabin.jpg)](docs/Sources/eiffel-fig-9-cabin.jpg) | [![Glazed red double-deck cabin on its inclined rail](docs/Views/Cabine.png)](docs/Views/Cabine.png) |
| Two stacked passenger compartments sit inside a separate running frame. [Eiffel, printed p. 54, fig. 9, public domain](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=74) | The red car is a modern interpretation of that arrangement. The passenger floors are level and the wheelsets follow the inclined guides. [Head sheaves](docs/Views/Renvoi.png) |

The first exterior views exposed mirrored lettering on the restaurant sign and the frieze of 72 names. Once I had seen enough updates, I asked the agents to go through the assembly for missing details and errors. The inclined car went from a solid shell to an interior with glazing, doors, handrails and controls. On the first full IFC readback, a cross support still pierced the cabin. The agent shifted it clear. At the summit, the guides ended 7 m below the intended stop and the traction drive was below the landing. The correction extended the guides, raised the drive and opened paths for the ropes and service stairs. The exact summit machinery arrangement is inferred. [Corrected frieze](docs/Views/Names.png) · [Correction register](docs/REVIEW.md)

| [![Cutaway from the first-floor brasserie with tables and mezzanine](docs/Views/Dining.png)](docs/Views/Dining.png) | [![Enclosed observatory and outdoor summit terrace](docs/Views/Couronne.png)](docs/Views/Couronne.png) |
| --- | --- |
| The correction pass added stairs and supports to the mezzanine. [Brasserie IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Brasserie.ifc) | The enclosed observation floor sits at 276.13 m. [Summit IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Summit.ifc) |

## From generated solids to an inspectable IFC

Python generates the closed solids in metres, Z up. A streaming writer built on **IFC-Lite Create** groups them into products and writes the spatial structure, styles and tessellated bodies. **IFC-Lite Encoding** supplies stable product GlobalIds. The agents reopened the exports with **IFC-Lite WASM** and rendered those decoded triangles, so the images let us inspect the same geometry a reader receives. The standalone explorer uses Three.js to display the embedded buffers and lets you export selections from the supplied IFC. [IFC writer](src/writer.mjs) · [Readback](src/decode.mjs) · [Selection export](src/split.js) · [Create](https://github.com/LTplus-AG/ifc-lite/tree/77673481c8441219a386a1fdfea6e6c8ccc861e3/packages/create) · [Encoding](https://github.com/LTplus-AG/ifc-lite/tree/77673481c8441219a386a1fdfea6e6c8ccc861e3/packages/encoding) · [WASM](https://www.npmjs.com/package/@ifc-lite/wasm/v/1.16.4)

Open the explorer and choose **07 Fives-Lille** and **08 Mouflage** to trace the underground machinery. Its 15 viewpoints set layers and cut heights, and clicking a part reveals its STEP entity number. In the IFC-Lite viewer, load either the complete file or the eleven layers together. For offline use, extract the entire ZIP and open `index.html`. [Explorer](https://louistrue.github.io/eiffel-tower-ifc/Explore.html) · [IFC-Lite viewer](https://www.ifclite.com/)

| Published checks | Result |
| --- | --- |
| [IFC-Lite readback](checks/verification.txt) | All 3,314 represented products decoded from the 50.03 MB IFC4X3_ADD2 file. |
| [Layer partition](src/validate.py) | The 11 layers contain all product IDs exactly once. |
| [Source solid audit](src/audit.py) | 93,748 solids passed paired-edge, triangle area and signed-volume checks. The full model contains 1,537,860 triangles. |
| [Rope routing](src/sample.py) | 36 runs checked by endpoint degree. All 12 hydraulic interfaces matched. |
| [Browser export](checks/browser.txt) | Chromium exported 16 anchor-nut products. IFC-Lite reopened all 16. |
| [Rebuild](checks/geometry.json) | Product, vertex and triangle records matched across all 17 original and rebuilt IFC files. |

The reconstruction combines historic machinery and modern visitor floors. The rivet patterns are samples. The room layouts, two gallery crossings, machinery placement and concealed rope routes are estimates. The checks establish geometry and data integrity. Structural capacity, operational clearances and lift operation remain unverified. [Model review](docs/REVIEW.md)

## Build and credits

Run `bash build.sh model` for the IFC. The full build regenerates the offline explorer and rendered views with pinned dependencies. [Rebuild instructions](BUILD.md) · [Process and source map](PROCESS.md) · [Release checksums](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/SHA256SUMS)

Directed by [Louis](https://github.com/louistrue) with Codex agents in T3 Code and built with [IFC-Lite](https://github.com/LTplus-AG/ifc-lite). Code is [MPL-2.0](LICENSE). Original model, renders and documentation are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Software credits and third-party notices](NOTICE.md)
