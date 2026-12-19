# Rebuild the tower

The tested environment is Linux with Bash, Python 3.13, Node.js 24 and GNU sed. Use a writable checkout. Build outputs go under the ignored build directory. Start with a fresh directory when changing versions.

## IFC only

No package install or network access is needed for this path. The readable IFC-Lite writer is included in the repository.

```bash
bash build.sh model
```

Open `build/Eiffel.ifc` or load `build/Layers/*.ifc` together in [IFC-Lite](https://www.ifclite.com/). The elevation is in `build/Elevation.svg`.

## Full offline edition

Install g++ with C++17 support for the contact audit. Install EGL and a working OpenGL 3.3 driver, such as Mesa with software rendering. No web server is required. The Python environment supplies the renderer. Node provides IFC-Lite WASM, Three.js, esbuild and the browser test.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
npm ci
bash build.sh
python3 verify.py
```

The full build performs the export again, decodes the complete model and layers, checks the split, audits the source solids, renders the views and builds the two self-contained explorers. Open `build/Delivery/index.html`. For the model test alone, see [audit.py](src/audit.py) and [sample.py](src/sample.py).

## Browser and distribution

```bash
npx playwright install chromium
(cd build && (node smoke.cjs && node decode.mjs BrowserNuts.ifc) > Delivery/Checks/browser.txt 2>&1)
python3 publish.py
(cd dist && sha256sum -c SHA256SUMS)
```

Chromium may require additional system libraries. The browser test runs against a local file and saves its own screenshots. The publication script prepares the v1.1.0 GitHub Pages directory, release assets and offline ZIP locally. It does not upload anything. The tracked browser report in checks belongs to the published edition. Refresh it after reviewing new results. A fork should update the release and repository URLs in publish.py.

## Reproducibility

The generator writes one JSON line per product with layer, key, name, finish, vertices, triangle indices and storey information. The writer converts zero-based indices to STEP’s one-based indices, using local metres and Z up. The browser receives IFC-Lite’s Y-up positions. The static renderer converts them back to Z up.

The original export and a rebuild can differ in header timestamps and spatial GUIDs. The [geometry manifest](checks/geometry.json) hashes the product, point list and face set records in file order. The separate SHA256SUMS file covers the exact bytes of each release asset. Screenshots and renders can vary by graphics driver.

The twelve model files comprise the full tower and eleven layers. The five extra IFC files are isolated studies or selections. Some use local origins. Keep them separate from the federated layers. The browser splitter relies on the supplied writer’s entity order and is specific to this study.
