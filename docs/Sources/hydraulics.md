# Fives-Lille hydraulic lifts

`hydraulics.build(g)` adds the 1899 East and West pillar machinery to a geometry Model in metres. Hide the Site layer to look into the open basement pits. The model includes the twin horizontal presses, their wheeled pulley carriages and rails, fixed and return sheaves, weighted Armstrong accumulators, the duplex pump, and the valve and pipe network. Cylinder flanges, piston guides, bearings, glands, tie rods, washers and hexagonal nuts are modeled as geometry.

## Historical basis

- Gustave Eiffel, *La Tour Eiffel en 1900* (1902), printed pp. 46–49, figs. 5–6. The plan and sections show two press galleries extending from each basement, with a central group of three accumulators. The two high-pressure plungers were 700 mm in diameter. The 1,100 mm low-pressure plunger stored water displaced during descent. All three had a 5.5 m stroke. A Worthington pump transferred water from the recovery accumulator to the high-pressure pair. [Digitized primary source, fig. 5 through accumulator specifications](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=66)
- Eiffel, printed pp. 50–53, figs. 7–8. Each press had a 402 mm plunger, with 16.75 m of travel, a three-section flanged cylinder, three external guides and 3 m sheaves. The fixed and moving sheave banks multiplied travel through eight rope parts. The original two presses each carried three 28 mm steel ropes in independently rotating grooves. Fig. 8 identifies the hydraulic dead-end tensioners and fixed sheave supports. [Primary source, press details and plates](https://upload.wikimedia.org/wikipedia/commons/8/83/La_Tour_Eiffel_en_1900_%28IA_latoureiffelen1900eiff%29.pdf#page=70)
- SETE dates both Fives-Lille lifts to 1899 and describes the hydraulic pistons, cable-driven cabin and accumulator bank. Its account also describes the later West pillar renovation. [Eiffel Tower official lift history](https://www.toureiffel.paris/en/the-monument/lifts)
- SETE identifies steam-powered pumps as the tower’s original source of hydraulic power. [Eiffel Tower steam engine history](https://www.toureiffel.paris/en/news/history-and-culture/eiffel-tower-and-its-steam-engines)

## Model fit and interpretation

The model shows a single mid-stroke arrangement. The pits are open for inspection. The gallery lengths, sheave offsets, accumulator elevations and visible strokes are adjusted to fit the showcase footprint and basement height. Pipe paths, valve handwheels, fastener dimensions and finishes are illustrative. Green pipes identify pressure supply and blue-grey pipes identify recovered water.

The model carries three ropes per press to match the six connections per pillar in the tower assembly. Each rope has eight longitudinal passes between the stationary side and the moving block, followed by the final upward turn. The planes of successive grooves are staggered, and the final return sheaves align the cables with the tower connection coordinates. Above the pit, the six ropes per pillar run vertically to the specified connection points at z = 6.5 m. The inclined continuation is part of the tower assembly.
