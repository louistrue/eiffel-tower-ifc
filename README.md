# La Tour Eiffel · Paris

[![From the esplanade, looking up through the riveted arches and the opening in the first floor](docs/Views/Parvis.png)](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)

**[Explore in 3D ↗](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)**　·　**[Download the IFC ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel.ifc)**　·　**[Offline edition ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel-offline.zip)**　·　[Gallery](https://louistrue.github.io/eiffel-tower-ifc/)　·　[All 11 layers](https://github.com/louistrue/eiffel-tower-ifc/releases/tag/v1.0.0)

I directed this 330 m reconstruction through a T3 Code thread. I set the brief, asked to see the work in progress and sent the agents back through the assembled model for a correction pass. **I wrote no code.** The Codex agents wrote the generators, IFC tools and explorer. Every image here is rendered from geometry read back from the IFC.

The tower was the second of two studies I directed this way. [Manhattan in IFC](https://github.com/louistrue/manhattan-ifc) took IFC-Lite to city scale. In Paris I wanted the view from across the gardens to hold up all the way down to the exposed thread on an anchor rod.

**44 min 09 s elapsed** · 4 delegated runs · 118,500 output tokens

<details>
<summary>Time and token breakdown · 18 December 2026</summary>

The main T3 thread took one run to model and check the release. Elapsed time includes waits and review between the first request and the completed model. Delegated runs overlapped. The Manhattan and Eiffel threads finished modeling within 21 seconds of each other.

| Work | Input tokens | Of which cached | Output tokens |
| --- | ---: | ---: | ---: |
| Main thread · GPT-6.3 Astra | 22,448,117 | 22,169,729 | 61,631 |
| 4 delegated runs · GPT-6.2 Sol | 3,501,934 | 3,280,419 | 56,869 |
| **Modeling and checks** | 25,950,051 | 25,450,148 | 118,500 |
| Publication, separate · 6 min 55 s | 5,502,748 | 5,464,317 | 15,289 |

We summed the usage recorded for each Codex turn in T3. Repeated context accounts for much of the input. Cached tokens are already included in input, and reasoning tokens in output. The records contain no billed amount. Later QA, documentation and video work are excluded.

</details>

## Set the silhouette, then look up from the plaza

| [![Complete tower from the landscaped site to the antenna](docs/Views/Paris.png)](docs/Views/Paris.png) | [![Open scrollwork and superimposed lattices seen from below](docs/Views/Arc.png)](docs/Views/Arc.png) |
| --- | --- |
| The 29-bay profile, from stone piers to broadcast mast. | Scrollwork inside the arches and the double lattice below the first floor. |

The coordinating agent split the site, visitor decks and summit among three T3 agents and built the iron frame around a published table of 29 structural bays. A comparison between Eiffel’s elevation and a frontal photograph showed where the drawing simplified the arch. The agent modeled the scrollwork and the two layers of lattice separately, so you can see their depth from the esplanade. The modules came together on common floor heights and connection points. [Dimensioned elevation](docs/Elevation.svg) · [How the parts meet](PROCESS.md) · [Sources and dimensions](docs/MODEL.md)

## Follow the load, then follow a rope

| [![Sloping iron girder meeting the ribbed cast shoe](docs/Views/Joint.png)](docs/Views/Joint.png) | [![Helical threads on an exposed anchor rod above its hex nut](docs/Views/Filetage.png)](docs/Views/Filetage.png) |
| --- | --- |
| A cast shoe transfers the load from the sloping girder down to the foundation. | The exposed threads are modeled helices. |

I asked for nuts, bolts and lift machinery, so the lead agent brought in a fourth specialist to reconstruct the east and west Fives-Lille galleries from Eiffel’s 1900 machinery plates. Closer reading also changed all 16 bearings. Each acquired a hollow cast shoe, shims, a steel counter-shoe and two main anchor rods. The isolated bearing audit caught reversed faces on the threads and gave the agent a small model in which to verify the fix. [Bearing IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Bearing.ifc) · [Anchor-nut IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Anchor-nuts.ifc)

[![Lengthwise view of one hydraulic press, its carriage and the two banks of sheaves](docs/Views/Press.png)](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)

The machinery plates specified three ropes per press. The agents revised the routing to six ropes per hydraulic pillar and checked every connection from the galleries into the inclined runs. The moving carriage takes up or releases eight metres of rope for each metre of travel in the idealized layout. During the visual updates I requested, a close-up revealed that the return sheaves needed a support. The agent added a footing and a frame for the tensioners and reopened all 44 products from the isolated press in IFC-Lite. [Inspect the press in 3D](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html) · [Hydraulics IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Hydraulics.ifc) · [Machinery drawings and assumptions](docs/Sources/hydraulics.md)

## Ask what still looks wrong

| [![Glazed red double-deck cabin on its inclined guides](docs/Views/Cabine.png)](docs/Views/Cabine.png) | [![Red first-floor pavilions surrounding the square central opening](docs/Views/Premier.png)](docs/Views/Premier.png) | [![Enclosed summit observatory and outdoor terrace above the flared supports](docs/Views/Couronne.png)](docs/Views/Couronne.png) |
| --- | --- | --- |
| The passenger floors stay level as the wheelsets follow the pillar. | Walk-on glazing surrounds the opening at 57.63 m. | The enclosed observation floor sits at 276.13 m. |

The first exterior views exposed mirrored lettering on the restaurant sign and the frieze of 72 names. Once I had seen enough progress views, I asked for a pass focused on errors and missing detail. In the assembled export, a rail support crossed the cabin glazing. Higher up, the summit drive sat below its landing and the guides ended 7 m short. The agent shifted the cabin supports, raised the summit drive, extended the guides and cut openings for the ropes and service stairs. The pass also separated overlapping stair flights and added headroom at the south entrance. [Corrected frieze](docs/Views/Names.png) · [Brasserie IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Brasserie.ifc) · [Summit IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Summit.ifc) · [Correction register](docs/REVIEW.md)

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
