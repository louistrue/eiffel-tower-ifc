# Model review

## Reading the drawings

The first version put the anchor bolts vertically through a level shoe, swept the arch into the leg, and started summit braces away from their supports. Those were modelling errors. The revised construction uses three separate sections.

- [Plate VI, figures 1–16](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_06.jpg) shows how the rods enter the masonry and how the two halves of the bearing meet. The model rotates the entire assembly with the chord, including the masonry bed, and keeps the gap for the jack. The inclination is 54°35′26″ above horizontal along the pillar diagonal. The cast shoe is 915 mm high with 100 mm walls around a 783 mm opening. The shims use the drawing’s 50 mm setting. The bolt projection, lower anchorage hardware, rib shapes, gusset outline, fillets and thread form are approximations.
- [Plate VII, figure 1](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_07.jpg) shows the face laid flat. The curve is constructed in this inclined plane, then projected back into space. Each return has a separate masonry seat. The ornamental rib connects laterally to the sloping post. The radii are readings of the drawing. The foot profile, scrolls and distribution of secondary stays are reconstructions.
- [Plate XIV, figures 1, 2 and 13](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_16.jpg) shows a lattice belt and twelve X panels per face. Each corner has two brackets. The model uses the [technical description](https://www.merveilles-du-monde.com/Tour-Eiffel/Description-de-la-tour-Eiffel.php) for the 3.90 m belt spacing, 7.207 m bracket height, 9.280 m radius and 500 mm curved flange width. The bracket webs are simplified openwork and the gallery edge follows the modern pavilion. Historical framing and present-day equipment are combined.

## Contact checks

The contact test uses the authoring coordinates rounded to the IFC precision, with the hydraulic layer rotated into the tower frame. It compares shapes inside each layer and across layers. A sweep on elevation and bounding boxes selects pairs. Face normals and edge cross products then test separation. The 0.1 mm tolerance accommodates rounding. The report counts short swept segments separately for threads, pipes and pulleys.

The 50 mm column flags deeper overlap for inspection. A value measures separation along a tested axis in metres. It is not a volume. The envelopes can overstate contact on concave parts, and a connected component can contain a member attached at only one end. Separate checks therefore measure the critical endpoints. Rivet penetrations, masonry embedment and intersecting structural members are included. The raw contact totals do not classify engineering clashes.

## Scope and remaining uncertainties

| Area | Corrections | Unverified details |
|---|---|---|
| Ironwork | Replaced block-like web joints with clipped plates, pins and radial rivets. Added seams, cover strips and anchor threads. | The original sections and rivet schedules vary. The model samples them. |
| Hydraulic lifts | Routed six 28 mm ropes per pillar with eight passes each. Added return frames, glands and tensioners. Corrected four reversed valve wheels. | Historic plant and modern cabins coexist. Concealed bends, gallery alignment and pulley profiles are inferred. |
| Inclined cars | Shifted the cabin envelope clear of the rail line and offset the cross supports. Added wheelsets, doors, interior rails, lights and controls. | Static attitude only. No simulation of suspension, braking or moving clearances. |
| Vertical lifts | Extended guides through the station, raised the drives, cut rope slots and added landing bridges, supports and a louvred enclosure. | [Otis describes the two Duolifts](https://www.otis.com/fr-CH/our-company/global-projects/project-showcase/eiffel-tower). Exact machine placement and reeving are illustrative. |
| Circulation | Cleared the south portal stair head, separated flights, cut upper maintenance openings and added brasserie stairs. | Landing plans and access controls are estimates. |
| Public spaces | Corrected reversed lettering, separated floor edge assemblies and added summit glazing. | Fit-outs, office display, signage, guards and antenna equipment are illustrative. |
| Substructure | Added masonry courses, concrete beds, river-side steelwork and two gallery crossings. | The crossings are design assumptions. Detailed geology, utility networks and basement offices are omitted. |

Each final audit line in verification.txt shows solid count, triangle count and faults. An empty dictionary means each source solid passed directed edge, area and signed volume checks before coordinate rounding. The readback test compares represented IFC products with decoded geometry. The partition test checks unique product identities across the eleven layers. Cable checks cover endpoint degrees and hydraulic interfaces. These tests cannot certify operation or global clash clearance.

A verified as-built model would require surveyed sections, fabrication and riveting schedules, lift installation drawings, basement plans and measured public room layouts.
