# La Tour Eiffel · Paris

[![From the esplanade, looking through the riveted arches and the opening in the first floor. Rendered from the exported IFC.](docs/Views/Parvis.png)](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)

**[Explore in 3D ↗](https://louistrue.github.io/eiffel-tower-ifc/Explore.html)**　·　**[Download the IFC ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel.ifc)**　·　**[Offline edition ↓](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel-offline.zip)**　·　[Gallery](https://louistrue.github.io/eiffel-tower-ifc/)　·　[All 11 layers](https://github.com/louistrue/eiffel-tower-ifc/releases/tag/v1.0.0)

Follow a lift rope from a hydraulic press beneath the esplanade, around a bank of sheaves and up an inclined pillar to the roof of a double-deck car. Or start at the antenna and cut down through the tower one floor at a time.

This **330 m parametric reconstruction** combines the modern visitor floors and broadcast mast with a study of the historic Fives-Lille lifts. The geometry spans 29 structural bays, 16 bearings and two underground machine galleries. Every image here comes from geometry read back from the IFC.

| IFC4X3_ADD2 | Products | Modeled solids | Triangles | Vertical extent |
| --- | ---: | ---: | ---: | ---: |
| 50.03 MB | 3,314 | 93,748 | 1,537,860 | −7.53 to 330 m |

> **First visit**　Open the [explorer](https://louistrue.github.io/eiffel-tower-ifc/Explore.html), choose **07 Fives-Lille**, then **08 Mouflage**. Drag to orbit, scroll to zoom and click a part for its IFC number. The 15 viewpoints change visible layers and cut height. For offline use, extract the entire ZIP and open `index.html`.

## A tour in six stops

<table>
<tr><td width="50%"><a href="docs/Views/Paris.png"><img src="docs/Views/Paris.png" alt="Full tower above the landscaped site"></a></td><td width="50%"><a href="docs/Views/Elevation.png"><img src="docs/Views/Elevation.png" alt="Front elevation showing the taper and underground galleries"></a></td></tr>
<tr><td><strong>01 · The four pillars</strong><br>Look between the first and second floors. Each leg has its own braced frame before the four merge into the upper shaft.</td><td><strong>The profile</strong><br>Compare the tapered ironwork with the <a href="docs/Elevation.svg">dimensioned elevation</a>. The drawing simplifies the occupied floors so the structural outline stays visible.</td></tr>
</table>

### 02 · The shoe and the thread

| [![Cast bearing, ribs and exposed anchors](docs/Views/Joint.png)](docs/Views/Joint.png) | [![Close-up of helical anchor thread and nut](docs/Views/Filetage.png)](docs/Views/Filetage.png) |
|---|---|
| **The load path** · Sloping plate girders meet ribs and shims above the stone pedestals. [Isolate one bearing](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Bearing.ifc) | **The connection** · Each shoe has two main anchor rods. The exposed threads are modeled helices. [Download the nut groups](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Anchor-nuts.ifc) |

### 03 · Beneath the esplanade

[![Longitudinal view of the hydraulic cylinder, ram, rails and travelling sheave carriage](docs/Views/Press.png)](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)

[**Inspect the press in 3D ↗**](https://louistrue.github.io/eiffel-tower-ifc/Details/Press.html)　·　[Hydraulics IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Hydraulics.ifc)　·　[Drawings and assumptions](docs/Sources/hydraulics.md)

The piston moves the carriage along its rails. Each rope passes eight times between the moving and fixed banks. In the idealized arrangement, a metre of carriage travel takes up or releases eight metres of rope. The model freezes the mechanism partway through its stroke.

| ![Bolted cylinder gland](docs/Views/Cylinder.png) | ![Wheeled carriage and moving sheaves](docs/Views/Wheel.png) |
|---|---|
| **402 mm plunger** · Follow the piston through the bolted gland. | **3 m sheaves** · Trace the three ropes assigned to each press. |

### 04 · Up the inclined track

| ![Red double-deck car and inclined guides](docs/Views/Cabine.png) | ![Upper return wheels and shaft](docs/Views/Renvoi.png) |
|---|---|
| **05 Cabine** · The passenger floors stay horizontal. The wheelsets follow the slope of the pillar. | **06 Poulies** · Six ropes turn over the head sheaves and return to the suspension points above the car. |

### 05 · A floor with a view through it

| ![First floor with central opening and red pavilions](docs/Views/Premier.png) | ![Cutaway through the furnished brasserie](docs/Views/Dining.png) |
|---|---|
| **57.63 m** · A band of walk-on glass surrounds the central opening. The outer frieze carries [72 names](docs/Views/Names.png). | **Madame Brasserie** · A cutaway reveals the tables, stair and upper gallery. [Open the restaurant study](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Brasserie.ifc) |

### 06 · Above Paris

| ![Summit with observation glazing and equipment platforms](docs/Views/Couronne.png) | ![Broadcast mast brackets and antennas](docs/Views/Mast.png) |
|---|---|
| **276.13 m** · The enclosed observatory sits on flared supports below the outdoor terrace and Eiffel’s office exhibit. | **330 m** · Above the equipment galleries, the six-metre DAB+ antenna completes the modern silhouette. [Summit IFC](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Summit.ifc) |

## How we used IFC-Lite

1. **Authoring** · Python creates the solids in metres, Z up. The [streaming writer](src/writer.mjs) uses [IFC-Lite Create](https://github.com/LTplus-AG/ifc-lite/tree/77673481c8441219a386a1fdfea6e6c8ccc861e3/packages/create) for the spatial structure, relationships, styles and STEP output. [Encoding](https://github.com/LTplus-AG/ifc-lite/tree/77673481c8441219a386a1fdfea6e6c8ccc861e3/packages/encoding) supplies stable product GlobalIds. Related solids share an IfcMember or IfcBuildingElementProxy and a tessellated body.
2. **Viewing** · Open the [complete file](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel.ifc) in the [IFC-Lite viewer](https://www.ifclite.com/) or federate the eleven layers. Loading both duplicates the geometry. For the standalone [explorer](src/inspect.js), IFC-Lite decodes the IFC at build time. Three.js displays those embedded buffers and maps selections to STEP IDs. The browser can also [export a subset](src/split.js) from the supplied file.
3. **Validation** · The [readback script](src/decode.mjs) passes every exported model to [IFC-Lite WASM](https://www.npmjs.com/package/@ifc-lite/wasm/v/1.16.4). The [renderer](src/render.py) uses those decoded buffers. This made mistakes visible in the actual exported artifact, including a rail support crossing the cabin.

## What passed

| Check | Result |
|---|---|
| [IFC-Lite readback](checks/verification.txt) | 3,314 of 3,314 represented products decoded. The spatial IfcSite has no geometry. |
| [Layer partition](src/validate.py) | All 11 sets are disjoint. Their union equals the full model’s product IDs. |
| [Source solids](src/audit.py) | 93,748 checked for paired edges, nondegenerate triangles and positive signed volume. |
| [Rope routing](src/sample.py) | 18 inclined, 12 summit and 6 service runs checked by endpoint degree. All 12 hydraulic interfaces matched. |
| [Browser export](checks/browser.txt) | Chromium exported 16 anchor-nut products. IFC-Lite reopened all 16. |
| [Rebuild](checks/geometry.json) | Product, vertex and triangle records matched across all 17 original and rebuilt IFC files. |

**What remains uncertain** · This is an interpretive study across several eras. Rivet patterns are sampled. Room layouts, two foundation crossings, machinery placement and concealed rope routes are estimates. The checks cover geometry and data integrity. They do not certify global clearance, structural capacity or lift operation. See the [correction register](docs/REVIEW.md).

## Build, adapt and credit

[**Rebuild from source**](BUILD.md)　·　[**How we modeled it**](PROCESS.md)　·　[**Sources and dimensions**](docs/MODEL.md)　·　[**Release checksums**](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/SHA256SUMS)

Created by [louistrue](https://github.com/louistrue) with [IFC-Lite](https://github.com/LTplus-AG/ifc-lite). Code is [MPL-2.0](LICENSE). Original model, renders and documentation are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Credits and third-party notices](NOTICE.md).

**Companion study**　[Manhattan in IFC](https://github.com/louistrue/manhattan-ifc) uses the same toolkit at city scale.
