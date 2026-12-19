# La Tour Eiffel · Paris

[![From the esplanade, looking up through the riveted arches and the opening in the first floor](docs/Views/Parvis.png)](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)

**[Explore in 3D ↗](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)**　·　**[Download the IFC ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Eiffel.ifc)**　·　**[Offline edition ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Eiffel-offline.zip)**　·　[Gallery](https://louistrue.github.io/eiffel-tower-ifc/)　·　[All 11 layers](https://github.com/louistrue/eiffel-tower-ifc/releases/tag/v2.0.0)

I directed this 330 m reconstruction through a T3 Code thread. I set the brief, asked to see the work in progress and sent the agents back through the assembled model for a correction pass. **I wrote no code.** The Codex agents wrote the generators, IFC tools and explorer. The model views come from geometry read back from the IFC. I’ve paired them with period drawings so you can see where the agents followed the record and where they had to interpret it.

The tower was the second of two studies I directed this way. [Manhattan in IFC](https://github.com/louistrue/manhattan-ifc) took IFC-Lite to city scale. In Paris I wanted the view from across the gardens to hold up all the way down to the exposed thread on an anchor rod.

## How we built it in T3 Code

**44 minutes** from the first brief to the first edition on 18 December 2026. Three agents started with different parts of the structure. My request to follow the lift mechanism down to its fasteners brought in a fourth.

| Codex model | Responsibility | Uncached input | Cached input | Output |
| --- | --- | ---: | ---: | ---: |
| **GPT-6.3 Astra** | Built the iron frame, stairs and connections, assembled the tower and checked the IFC | 278,388 | 22,169,729 | 61,631 |
| **GPT-6.2 Sol** | Modeled the site, visitor decks, summit and hydraulic machinery in four delegated runs | 221,515 | 3,280,419 | 56,869 |
| **Total tokens** | | **499,903** | **25,450,148** | **118,500** |

*98% of input was cached as the agents reused context. T3 recorded tokens across overlapping runs, including reasoning in output. Time and tokens cover the first edition only. The subsequent drawing review and clash checks are outside those figures. Publishing took another 7 minutes.*

## From the drawing board to the esplanade

| 1887 elevation | IFC elevation |
| --- | --- |
| [![Eiffel office plate I with a frontal elevation, platform heights and the original summit](docs/Sources/eiffel-plate-i-elevation.jpg)](docs/Sources/eiffel-plate-i-elevation.jpg) | [![Frontal model elevation with the modern summit and underground machine galleries](docs/Views/Elevation.png)](docs/Views/Elevation.png) |
| The Eiffel office drawing shows the stepped profile, crossed bracing and original summit. [Plate I, fig. 1, public domain](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_01.jpg) | The four pillars narrow to a single shaft above the second floor. The visitor floors and the antenna that takes the model to 330 m reflect the modern tower. [Whole-tower render](docs/Views/Paris.png) |

Astra set out the ironwork with the 29-panel sequence published by Weidman and Pinelis and adjusted the lower stations to the chosen support and floor heights. Those dimensions gave the site, visitor-deck and summit agents common points to build to. You can see where that coordination mattered at the visitor floors, where the corners of the deck have to clear the inclined legs. [Panel table](https://imechanica.org/sites/default/files/Eiffel_Equation_Weidman_2004.pdf#page=3) · [Dimensioned model elevation](docs/Elevation.svg) · [How the parts meet](PROCESS.md)

[![Model close-up looking through the openwork arch and two layers of lattice](docs/Views/Arc.png)](docs/Views/Arc.png)

The arch is decorative. Its lower curve continues down to a stone seat. Short ties reach back to the inclined iron post. The first edition merged those paths. The reconstruction now follows the curve in the inclined plane shown in the Eiffel office drawing, so the circular construction reads as an ellipse in elevation. [Plate VII](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_07.jpg) · [Contemporary photograph by Benh Lieu Song](https://commons.wikimedia.org/wiki/File:Tour_Eiffel_Wikimedia_Commons.jpg)

| Where the arch lands | Under the summit floor |
| --- | --- |
| [![Arch return and its lateral ties at the foot of a pillar](docs/Views/Springing.png)](docs/Views/Springing.png) | [![Curved brackets and upper gallery lattice](docs/Views/Brackets.png)](docs/Views/Brackets.png) |
| Look for the separate seat below the curved rib in **16 Naissance**. | In **17 Consoles**, follow the diagonals into the bracket webs. [Plate XIV](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_16.jpg) |

## What holds one leg down?

| Bearing section through masonry | Isolated bearing from the IFC |
| --- | --- |
| [![Original section showing the lower chord and two anchors embedded in masonry](docs/Sources/eiffel-plate-vi-bearing.jpg)](docs/Sources/eiffel-plate-vi-bearing.jpg) | [![IFC close-up of the sloping girder, reinforcing ribs, bearing and projecting anchor rods](docs/Views/BearingSection.png)](docs/Views/BearingSection.png) |
| The section follows the two long anchors from the foot of the chord into the masonry. [Eiffel office, plate VI, figs. 1–2, public domain](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_06.jpg) | The detail IFC removes the surrounding masonry and shortens the chord so the ribs, shims and cast shoe are visible. [Bearing IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Bearing.ifc) |

The first model put vertical rods through a horizontal shoe. That contradicted the drawing beside it. In this revision, the bearing plane is perpendicular to the lower chord. Both rods follow the chord at 54°35′26″ above horizontal. In **18 Ancrages**, orbit below the seat to see the lower plates. The separate [bearing close-up](docs/Views/Joint.png) shows the opening for a jack, the shims and the junction with the plate-built chord. Rib outlines, bolt projections and thread pitch are estimates. [Technical description](https://www.merveilles-du-monde.com/Tour-Eiffel/Description-de-la-tour-Eiffel.php) · [Thread close-up](docs/Views/Filetage.png) · [Anchor-nut IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Anchor-nuts.ifc)

## A lift that starts underground

[![Eiffel’s original longitudinal and plan drawings of one Fives-Lille press](docs/Sources/eiffel-fig-7-press.jpg)](docs/Sources/eiffel-fig-7-press.jpg)

*Fives-Lille press, shown in longitudinal section above and plan below. Trace the long plunger between the moving carriage on the left and the fixed sheaves on the right. Gustave Eiffel, La Tour Eiffel en 1900 (published 1902), printed p. 52, fig. 7, public domain. The scan is cropped and rotated for reading.* [Original page](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=72) · [Scan record](https://commons.wikimedia.org/wiki/File:La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf)

[![Full-length IFC render of one hydraulic press, its supports and the two sheave banks](docs/Views/Press.png)](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)

*The same mechanism in the model, viewed from the opposite side. The fixed sheaves sit to the left and the moving carriage to the right. The model freezes the piston mid-stroke, with its supports and rope paths exposed.* [Inspect the press in 3D](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)

I wanted to follow the lift from its machinery to the passenger car. The fourth agent built the east and west galleries from Eiffel’s account, which describes a 402 mm plunger, 3 m sheaves and three ropes per press. The moving block changes the length of eight rope parts, so one metre of carriage travel takes up or releases eight metres of rope in the idealized arrangement. The tower integration carried six ropes up each hydraulic pillar and checked all twelve handoffs from the basement into the inclined runs. Gallery lengths, sheave offsets and pipe routes are adapted to the modeled space. [Machinery sources and assumptions](docs/Sources/hydraulics.md) · [Hydraulics IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Hydraulics.ifc)

When I asked to see work in progress, a close-up showed the return sheaves lacked a support. The agent added a footing and a frame for the cable tensioners, then reopened all 44 products in the isolated press IFC. [Moving carriage detail](docs/Views/Wheel.png) · [Ropes around the sheave banks](docs/Views/Mouflage.png)

## Riding in the west pillar

| Historic double-deck vehicle | The model’s inclined car |
| --- | --- |
| [![Original drawing with two passenger cabins, shown as a half section and half exterior elevation](docs/Sources/eiffel-fig-9-cabin.jpg)](docs/Sources/eiffel-fig-9-cabin.jpg) | [![Glazed yellow double-deck cabin on its inclined rail](docs/Views/Cabine.png)](docs/Views/Cabine.png) |
| Two stacked passenger compartments sit inside a separate running frame. [Eiffel, printed p. 54, fig. 9, public domain](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=74) | The yellow west car has two separate bodies stepped along the incline. The passenger floors are level and the wheelsets follow the inclined guides. [Head sheaves](docs/Views/Renvoi.png) |

[![West carriage door leaves, window gaskets, grooved sill and steel handrails](docs/Views/Portes.png)](docs/Views/Portes.png)

The [tower operator](https://www.toureiffel.paris/fr/actualites/chantiers/lascenseur-du-pilier-nord-de-la-tour-eiffel-est-de-retour) identifies the red car as the electric north lift. The two hydraulic cars are yellow. Close photographs also show the offset between the compartments and the outside driving position. Open the [west carriage IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Carriage.ifc) to inspect the two cradles, wheel hubs, exterior seat and interior fittings. The [photographic notes](docs/Sources/cars.md) distinguish visible features from estimated dimensions.

## What the checks caught

The first exterior views exposed mirrored lettering on the restaurant sign and the frieze of 72 names. Once I had seen enough updates, I asked the agents to go through the assembly for missing details and errors. The inclined car went from a solid shell to an interior with glazing, doors, handrails and controls. On the first full IFC readback, a cross support still pierced the cabin. The agent shifted it clear. At the summit, the guides ended 7 m below the intended stop and the traction drive was below the landing. The correction extended the guides, raised the drive and opened paths for the ropes and service stairs. The exact summit machinery arrangement is inferred. [Corrected frieze](docs/Views/Names.png) · [Correction register](docs/REVIEW.md)

| [![Cutaway from the first-floor brasserie with tables and mezzanine](docs/Views/Dining.png)](docs/Views/Dining.png) | [![Enclosed observatory and outdoor summit terrace](docs/Views/Couronne.png)](docs/Views/Couronne.png) |
| --- | --- |
| The correction pass added stairs and supports to the mezzanine. [Brasserie IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Brasserie.ifc) | The enclosed observation floor sits at 276.13 m. [Summit IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Summit.ifc) |

## From generated solids to an inspectable IFC

**Try following a rivet.** Pick **04 Sabot** in the explorer. Click a rivet head, read the occurrence and type numbers, then open the [bearing IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Bearing.ifc) to inspect a support in isolation. In the full model, a plate can lead you to its chord face, the mating plate and the rivets that connect them.

Version 2 gives **148,301 elements across 29 classes** their own identities and types. The 145,762 visible parts share 7,299 geometry maps. Another 2,539 parents organize their components without drawing the geometry twice. The model has **zero IfcBuildingElementProxy occurrences**. [Class schedule](checks/classes.tsv) · [IFC relationships and limits](SEMANTICS.md) · [Download the IDS](checks/Eiffel.ids)

The [first writer](https://github.com/louistrue/eiffel-tower-ifc/blob/v1.1.0/src/writer.mjs) used IFC-Lite Create to batch solids by finish and location. The [new author](src/author.py) preserves component identities before batching and uses IfcOpenShell’s schema definitions. [IFC-Lite WASM](https://www.npmjs.com/package/@ifc-lite/wasm/v/1.16.4) [decodes the exported IFC](src/decode.mjs) for the explorer and independent comparison with the original camera plates. Three.js batches draw calls while retaining each part’s index range. [Selection export](src/split.js)

Open the explorer and choose **07 Fives-Lille** and **08 Mouflage** to trace the underground machinery. Its 18 viewpoints set layers and cut heights, and clicking a part reveals its STEP entity number. In the IFC-Lite viewer, load either the complete file or the eleven layers together. For offline use, extract the entire ZIP and open `index.html`. [Explorer](https://louistrue.github.io/eiffel-tower-ifc/Explore.html) · [IFC-Lite viewer](https://www.ifclite.com/)

| Published checks | Result |
| --- | --- |
| [IFC-Lite readback](checks/verification.txt) | 145,762 represented products and 2,952,580 triangles in IFC4X3_ADD2. |
| [Schema and EXPRESS](src/check_ifc.py) | The full model, 11 layers and six standalone studies passed local IfcOpenShell validation. |
| [Information requirements](checks/Eiffel.ids) | 58 full-model specifications evaluated with IfcTester. |
| [Geometry comparison](checks/comparison.txt) | All 18 readbacks match v1.1 triangle by triangle within 0.031 mm per coordinate. |
| [Layer partition](verify.py) | All 148,301 element identifiers appear exactly once across the eleven layers, with matching classes and tags. |
| [Source solid audit](src/audit.py) | 174,585 source meshes passed paired-edge, triangle area and signed-volume checks. The full model contains 2,952,580 triangles. |
| [Rope routing](src/sample.py) | 36 runs checked by endpoint degree. All 12 hydraulic interfaces matched. |
| [Browser export](checks/browser.txt) | Chromium exported 32 individual anchor nuts. IFC-Lite reopened the selection. |
| [Junctions](src/junctions.py) | 768 summit brace ends, 16 arch returns, 96 ties and 16 bearing axes checked against their supports. |
| [Contact scan](checks/contacts.tsv) | All 194,533 primitives form one connected group, with no duplicate solids. Of 582,960 contacts, 113,102 exceeded 50 mm in the overlap test. These include interlocking members and untrimmed joints. The selected interfaces passed, but the model contains unresolved overlaps. [Deep overlaps](checks/deep.tsv) · [Selected interfaces](checks/interfaces.tsv) · [Disconnected parts](checks/disconnected.tsv) · [Duplicate solids](checks/duplicates.tsv) |
| [Carriage travel](checks/travel.tsv) | Swept 981 moving solids through 11 m of vertical travel on the straight west track. No overlaps above 0.1 mm with the tested fixed geometry. [Scope and exclusions](PROCESS.md#recheck-the-connections-in-section) |
| [Rebuild reference](checks/geometry.json) | SHA-256 of each full STEP file, type counts, material coverage and connection totals. |

The reconstruction combines historic machinery and modern visitor floors. The rivet patterns are samples. The room layouts, two gallery crossings, machinery placement and concealed rope routes are estimates. The checks establish geometry and data integrity. Structural capacity, operational clearances and lift operation remain unverified. [Model review](docs/REVIEW.md)

## Build and credits

Run `bash build.sh model` after installing the Python dependencies. The full build regenerates the explorer and packages the reviewed gallery. [Rebuild instructions](BUILD.md) · [Process](PROCESS.md) · [Attribution](NOTICE.md)

Directed by [Louis](https://github.com/louistrue) with Codex agents in T3 Code and built with [IFC-Lite](https://github.com/LTplus-AG/ifc-lite). Code is [MPL-2.0](LICENSE). Original model, renders and documentation are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Software credits and third-party notices](NOTICE.md)
