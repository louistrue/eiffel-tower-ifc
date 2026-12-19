# La Tour Eiffel · Paris

Open **Explore.html** in a current desktop browser with WebGL 2. The model and controls are embedded for offline use. The 18 viewpoints include an inspection of the historical hydraulic plant beneath the East pillar. Use the cut-height slider to inspect the floor stack. Click any rendered product to see the STEP number from Eiffel.ifc. Darker metal denotes machinery and secondary structural details. Glass opacity depends on the IFC reader.

Open **Eiffel.ifc** as a single model or federate the 11 files in **Layers**. Loading both will duplicate the model. Local metres, Z up, centred on the esplanade at elevation zero. Positive Y points towards Trocadéro. These are local axes without a survey transformation. The isolated press uses local machine axes. The bearing detail in **Details** is a separate study at local X and Y zero, with a shortened chord to expose the joint. The gallery images use IFC-Lite decoded meshes. The vector elevation simplifies the decks and upper equipment to show the structural profile.

## Selecting and exporting

Tick the desired layers in Explore.html, choose the supplied Eiffel.ifc in the Custom IFC control, and optionally enter part of a product name. Try “hexagon” to isolate the nuts and associated hardware. The export preserves whole products, original coordinates and their GlobalIds. The horizontal section plane affects viewing only. The splitter expects the supplied semantic IFC file and its original ordering. A STEP identifier is local to one file.

## What is represented

- **Iron, Arches, Cornice and Fasteners** carry the four legs, lattice, transfer trusses, deck framing, arch spandrels, fan ornaments, lower plate assemblies, bearings and connection hardware. All four pillars use a 13 m square spacing between the four lower chord axes. The 16 cast shoes have two principal anchor rods each. Selected splice and flange patterns are repeated. The rivets are a representative detail sample. Fastener spacing, thread pitch and small connection dimensions are estimates.
- **Site, Decks and Summit** cover the immediate landscaped approach, architectural floor plates, visitor furnishings, 72 names, observatories, office exhibit and antenna installation. The glass-floor band surrounds a real opening. The floor elevations used are 57.63, 115.73, 119.55, 276.13 and 279.11 m. The upper second-floor elevation is estimated. The modern antenna reaches 330 m.
- **Transport, Steps and Drives** include inclined guide assemblies, cabins, head sheaves, suspension cables, stair treads and landings, vertical lift guides, counterweights and traction equipment. The main stair route uses 12 entry steps, 25 transition treads and 290 inclined-pillar treads to the first level, then 347 to the second. The remaining 991 service treads are distributed in 60 flights. This matches the published count, with estimated flight and landing geometry. The North and summit drives, South freight lift and dedicated restaurant lift are schematic. The [operator’s lift inventory](https://www.toureiffel.paris/en/the-monument/lifts) informs their functions.
- **Hydraulics** shows two open galleries under East and West, each with two presses, six individually routed ropes, fixed and moving sheave arrangements, three accumulators and pipework. The galleries illustrate the original Fives-Lille principle. For a clear cutaway use viewpoint 07 or 08, or load this layer separately.

## Interpretation and limits

The contemporary exterior and public rooms coexist with a reconstruction of historical machinery. This is a static architectural study. It does not represent a single verified date, survey, present-day maintenance record, structural calculation, functioning lift simulation or fabrication drawing. The member and rope routes meet at common reference points. Connections, clearances, hidden structures, floor penetrations and visitor routes have not been certified clash-free. Intersecting solids occur at joints. Floor furniture and several room arrangements are illustrative. The site stops at the garden edges. There is no surrounding city model.

The IFC4X3_ADD2 model has 148,301 typed elements. Click any visible part to see its occurrence, class, effective PredefinedType and relating type number. Browse the aggregations to find the owner of a panel, rail or rivet. Additional level references for lifts describe model extents. See the [semantic guide](../SEMANTICS.md) for material coverage, quantities, systems and limitations. The complete tower has a separate IDS. A selection or single layer intentionally omits some required classes.

## Reference register

- [SETE key figures](https://www.toureiffel.paris/en/the-monument/key-figures) and [TDF antenna installation](https://www.tdf.fr/en/la-tour-eiffel-prend-de-la-hauteur-le-groupe-tdf-installe-une-nouvelle-antenne/) establish the modern overall height.
- [Weidman and Pinelis, Table 1](https://imechanica.org/sites/default/files/Eiffel_Equation_Weidman_2004.pdf#page=3) supplies the 29-panel sequence. The upper stations follow the published sequence. The lower centre lines, leg widths and transition into the summit are adjusted to the chosen floor and support datums. The published mathematical profile is not a shop drawing.
- [Eiffel, La Tour Eiffel en 1900, printed p. 22](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=42) describes the 74 m decorative arcs. The reconstruction uses 37 m circular inner ribs with modeled springing transitions. [Frontal photograph](https://commons.wikimedia.org/wiki/File:Tour_Eiffel_Wikimedia_Commons.jpg) informed the openwork, paired diagonals and spandrels.
- [Technical description of the bearings and lower chords](https://www.merveilles-du-monde.com/Tour-Eiffel/Description-de-la-tour-Eiffel.php) gives shoe dimensions, anchors, wall thicknesses, washer height, chord spacing and plate sections. Lower chords use paired 400 × 18.5 mm plates, 200 × 12 mm cover strips and simplified corner angles. The exposed end of each main anchor has a helical thread.
- [SETE stair counts](https://www.toureiffel.paris/en/news/visit/take-stairs-and-discover-eiffel-tower-new-way), [pillar basements](https://www.toureiffel.paris/en/news/history-and-culture/foundations-and-basements-eiffel-tower) and [North electric lift](https://www.toureiffel.paris/en/news/works/eiffel-tower-renovating-north-pillar-elevator) inform circulation and drive types.
- Detailed references and assumptions for [the site](Sources/site.md), [visitor floors](Sources/decks.md), [summit](Sources/summit.md) and [hydraulic installation](Sources/hydraulics.md) accompany this file.

See [the correction and uncertainty register](REVIEW.md) and [IFC verification log](../checks/verification.txt).

## Inside a passenger carriage

Open **Details/Carriage.ifc** for the west passenger car, including both compartments, the exterior driving position and the bogies. **05 Cabine** in the explorer places it on its guide rails. [Carriage photos and interpretation](Sources/cars.md)
