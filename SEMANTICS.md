# Reading the tower as IFC

Pick **04 Sabot**, click a fastener and find the two STEP numbers in the status bar. The first identifies a placed occurrence. The second identifies its type. Follow the occurrence up through `IfcRelAggregates` to see which assembly owns it. The [bearing study](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Bearing.ifc) is a small local example with two anchors.

## How a product is classified

The [role schedule](src/catalog.tsv) keys each decision by generator layer and original part name. [Assembly roles](src/semantics.py) cover the parent objects. Unknown roles stop generation. The author checks type applicability and the enumeration on the type against IFC4X3_ADD2. [The exported schedule](checks/classes.tsv) counts occurrences, including assembly parents.

| Physical interpretation | Occurrence | Type and PredefinedType |
| --- | --- | --- |
| Built-up chord | IfcMember | IfcMemberType.CHORD |
| Lattice diagonal | IfcMember | IfcMemberType.BRACE |
| End splice | IfcPlate | IfcPlateType.SPLICE_PLATE |
| Inclined cast support | IfcBearing | IfcBearingType.USERDEFINED with a named ElementType |
| Anchor rod | IfcMechanicalFastener | IfcMechanicalFastenerType.ANCHORBOLT |
| Modelled rivet | IfcMechanicalFastener | IfcMechanicalFastenerType.RIVET |
| Hex nut | IfcMechanicalFastener | IfcMechanicalFastenerType.USERDEFINED with ElementType Ecrou hexagonal |
| Lift | IfcTransportElement | IfcTransportElementType.ELEVATOR |
| Paired sliding door | IfcDoor | IfcDoorType.DOOR and OperationType DOUBLE_DOOR_SLIDING |
| Straight flight | IfcStairFlight | IfcStairFlightType.STRAIGHT |
| Hydraulic pipe | IfcPipeSegment | IfcPipeSegmentType.RIGIDSEGMENT |

A named `USERDEFINED` value preserves distinctions that the selected class lacks. `IfcBuildingElementPart` describes constituent pieces such as pulley cheeks, individual treads and ornamental scrolls. A selection can be a visible rivet head, a rope segment, a whole nut composed of several sectors or a single glazed panel. Occurrence counts are quantities of modelled objects. They cannot establish the procurement count or complete historical inventory.

## What to follow in a reader

* **Identity.** Every element has a stable occurrence GlobalId derived from its source path and ordinal. Full-model and layer occurrences share identifiers. The v1.1 finish batches had different identities. STEP numbers are file-local. Reordering a generator can change ordinal keys.
* **Typing.** Follow `IfcRelDefinesByType.RelatingType` for the effective PredefinedType, material associations, evidence properties and shape map. Type signatures distinguish roles, geometry, finish, evidence and material. Most individual assemblies have their own types. A type here is a model definition, with no claim of factory standardization.
* **Geometry.** The type carries `IfcRepresentationMap`. Each placed product uses `IfcMappedItem` with an `IfcLocalPlacement`. Parent assemblies carry no second body. Tessellation is in metres in a local frame. Each member profile describes the idealized rendered section when the source supplies a rectangle or circle. A box envelope does not establish an antique rolled section.
* **Ownership.** Top-level products have one spatial container. Constituent elements inherit location through decomposition. The lift references identify additional levels in the model. They are schematic and do not document passenger stopping rules. A single layer or a filtered selection can show only part of an assembly.
* **Systems.** Transport and load-bearing groups use `IfcBuiltSystem`. The two hydraulic circuits use `IfcDistributionSystem`. Modelled interfaces have nested ports and `IfcRelConnectsPorts`. The port pairs express reconstructed routing, with bidirectional flow allowed. The model leaves unverified terminations open.
* **Joints.** `IfcRelConnectsWithRealizingElements` identifies fasteners at selected plate, chord and anchorage connections. `IfcRelConnectsElements` links selected supports and adjoining components. Geometric contact alone does not generate a connection. These are partial records of the modelled intent.
* **Evidence.** Type property set `Eiffel_HistoricalEvidence` and document references distinguish interpretation from verification. Source links provide context at family level. Material names are hypotheses. Unspecified materials are omitted. `Eiffel_Fabrication` stores local dimensions where available. Quantity sets report individual mesh volumes and member lengths where defined. Overlaps, component simplification and sampled hardware make sums unsuitable for material orders.

## How to check it

The [IDS](checks/Eiffel.ids) applies to the complete tower. A detail intentionally omits many required classes. The [graph audit](verify.py) tests type cardinality, ownership paths, document coverage, port pairing and layer equivalence separately. [EXPRESS checks](src/check_ifc.py) test the files using IfcOpenShell. A successful local validation does not constitute buildingSMART certification. The [review](docs/REVIEW.md) discusses overlaps and the limits of the reconstruction.
