# Eiffel Tower visitor decks

`decks.py` exposes `build(g)` and uses only the Python standard library. Geometry is in metres, Z up. Call it once on the same builder as the tower structure.

## Geometry and integration

| Level | Walking surface | Outside width | Openings |
| --- | ---: | ---: | --- |
| First | 57.63 m | 70.69 m | Faceted central opening and corner leg recesses |
| Second, lower | 115.73 m | 40.96 m | 7 × 7 m summit shaft and four 7 × 7 m leg openings |
| Second, upper | 119.55 m | 33.20 m | Same summit and leg clearances, plus two stair openings |

- The modeled faces at +Y, −X, −Y and +X are respectively Trocadéro, Grenelle, École Militaire and Paris. Rotate the complete tower as a unit for geographic placement. The first-floor leg recesses use a 20.1–34.0 m cut in each plan direction around the ±26.84 m station. The second-floor recesses use ±16.2 m centres and 7 m width on both levels. These are square plan interface envelopes. The upper terrace extends to the near sides of the openings, where the adjoining primary ironwork is supplied by the parent model.
- The first floor includes a concave, chamfered opening with fritted walk-on glass, glass guards, three red glazed pavilions, an open museum walk, lift waiting shelters, and cast-iron-style promenade rails. Madame Brasserie has dining and lounge furnishings with a partial mezzanine. Ferrié has café and retail displays plus upper projection screens. The Eiffel pavilion has a seated event room and stage. Gold stroke lettering models the original 72 surnames on the four façades in source order. The simplified lettering uses unaccented capitals, and the fascia is compressed vertically to meet the structural handoff.
- The two second-floor levels have distinct lower screened and upper open rails, ornamental fascia, stair flights, lift-entry portals, telescopes, lamps, and benches. The lower retail layout includes a round souvenir shop, other display counters, buffet, bar and macaron display. The upper terrace supports La Verrière and three raised Jules Verne dining volumes with grey carpet, banquettes, panoramic windows and opal pendants. The rooms and portals are architectural representations. Lift cars, shafts' working equipment and connections to the tower's primary steel are supplied separately.
- Door and furniture positions, roofs, normalized façade widths, glass-band extent, upper terrace height, and restaurant floor height are visual estimates. The modeled glass is solid tinted geometry identified by names and hex colours. Actual transparency depends on the integrating renderer's material mapping. The frit is sparsely sampled as discrete marks for assembly-scale rendering.

## References

- Gustave Eiffel's original plates and contemporary published comparison establish the overall floor envelopes, corner ironwork and first-floor opening. Dimensions vary with the measurement line, so the model uses the outer 70.69 m and 40.96 m figures while retaining the supplied Z datums. [Original plate XIX, *La Tour de 300 mètres*](https://commons.wikimedia.org/wiki/File:Tour_Eiffel_%C3%89tages_et_parties_sup%C3%A9rieures.JPG) · [Dimensioned elevation and platform sizes](https://lygeros.org/wp-content/uploads/2020/07/arc_compressed.pdf#page=42)
- The renovation plan locates the three pavilions and shows the inner opening and lift waiting areas. The accompanying text gives the 650 mm glass rhythm, 36 mm glass thickness, frit and maximum 1.80 m panel width. The project team describes the angled red steel volumes and SETE documents Ferrié's projection room. [Moatti–Rivière plan and glass details](https://moatti-riviere.com/wp-content/uploads/2013/07/2012-07-05%40ARCHISTORM.pdf#page=4) · [Architect's project record and photos](https://www.moatti-riviere.com/en/projects/equipment/tour-eiffel-paris) · [SETE reopening details](https://sete.toureiffel.paris/en/press/press-releases/official-opening-totally-refurbish-1st-floor-eiffel-tower)
- SETE documents Madame Brasserie's 2022 reopening in the former 58 Tour Eiffel space. The 2026 accessibility register describes the lounge and upstairs dining room. [SETE restaurant history](https://www.toureiffel.paris/en/the-monument/history-restaurants) · [Accessibility register, p. 12](https://www.toureiffel.paris/sites/default/files/2026-12/registre_accessibilite_nov_2026_fr.pdf#page=12)
- SETE lists the 72 original inscriptions by face and gives the historical context. [Names and face order](https://www.toureiffel.paris/fr/le-monument/tour-eiffel-et-sciences)
- The visitor guide distinguishes lower concessions and upper La Verrière and Le Jules Verne. Contemporary walk-through photographs document the tall lower screens, upper gallery and raised dining structure. Dining imagery informs the three rooms and their silver, grey and pearl palette. [SETE second-floor guide](https://www.toureiffel.paris/en/explore/second-floor) · [Lower and upper galleries](https://www.merveilles-du-monde.com/Tour-Eiffel/Deuxieme-etage.php) · [Jules Verne interiors](https://www.architecturaldigest.com/story/eiffel-tower-jules-verne-restaurant-redesign)

## Validation

The initial integration check covered both decks. The brasserie stair, columns, sign supports and lettering were refined after visual inspection. The emitted solids had closed, consistently oriented triangle meshes and nondegenerate faces. The lowest vertices were at 56.955 m and 115.075 m on the first and second assemblies. The 7 × 7 m summit shaft remained clear through both second-floor levels.
