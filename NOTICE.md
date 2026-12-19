# Attribution and reuse

**Code** · The project source and build tools are available under the [Mozilla Public License 2.0](LICENSE). The corresponding source for the v1.1.0 release is [here](https://github.com/louistrue/eiffel-tower-ifc/tree/v1.1.0).

**Model and illustrations** · The original IFC outputs, rendered views, elevation drawing and original written documentation are offered under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The [license text](docs/Sources/CC-BY-4.0.txt) is included. An attribution suitable for a model credit is

> Eiffel Tower IFC, louistrue · https://github.com/louistrue/eiffel-tower-ifc · CC BY 4.0 · Generated with IFC-Lite.

If you change the work, describe your changes. This grant covers the project's original contributions. It does not grant rights to third-party material, marks or the linked historical publications and photographs. No endorsement by the tower operator, Otis, TDF or any other referenced organization is implied.

## Software credits

- [IFC-Lite contributors](https://github.com/LTplus-AG/ifc-lite/tree/77673481c8441219a386a1fdfea6e6c8ccc861e3) · MPL-2.0. The readable JavaScript in src/writer.mjs includes bundled modules from packages/create, data, encoding and parser. Their source paths appear in comments. The local adaptations select transparent finishes, assign project metadata and stable product IDs, and stream grouped tessellations. The writer grew from the companion Manhattan study. The decoder uses @ifc-lite/wasm 1.16.4 during generation. [MPL text](docs/Sources/IFC-Lite-LICENSE.txt)
- [Three.js and OrbitControls](https://github.com/mrdoob/three.js/tree/r187) · Copyright © 2010–2026 three.js authors, [MIT](docs/Sources/Three-LICENSE.txt). Bundled into the interactive pages. The original viewer code is in src/inspect.js, src/split.js and src/viewer.py.
- The rendering pipeline uses ModernGL, NumPy, SciPy and Pillow. esbuild bundles the browser code and Playwright exercises the result. Dependency versions are listed in package-lock.json and requirements.txt.

## Architectural sources

The [model notes](docs/MODEL.md) and the [source register](docs/Sources/) identify the documents and photographs used for interpretation. The [illustrated build story](README.md) also reproduces four cropped public-domain drawings. The Eiffel office's [plate I](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_01.jpg) and [plate VI](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_plans_06.jpg) show the elevation and the bearing. The press and cabin are figures 7 and 9 on printed pages 52 and 54 of Gustave Eiffel’s [La Tour Eiffel en 1900](https://commons.wikimedia.org/wiki/File:La_Tour_Eiffel_en_1900_(IA_latoureiffelen1900eiff).pdf). These historical excerpts remain in the public domain.


## Film

The [Eiffel Tower film](https://github.com/louistrue/eiffel-tower-ifc/releases/download/v1.0.0/Eiffel-Film.mp4) uses the reconstructed geometry and an original synthesized score. Original cinematography, edit and music by Louis True and the project contributors are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The animation illustrates lift travel in the reconstruction. The architectural and machinery references above apply.
