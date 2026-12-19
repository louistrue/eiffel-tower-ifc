# Rebuild the semantic edition

The Python author checks the class and type catalogue against IFC4X3_ADD2. Use Python 3.12 and Node 24. The repository includes the geometry generators, inspection code and reviewed gallery plates. A complete run also needs a C++17 compiler for the contact scan and a Chromium installation for Playwright.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
npm ci
npx playwright install chromium --only-shell
```

## Generate the IFC files

```bash
bash build.sh model
```

This produces `build/Eiffel.ifc`, eleven layers, six details, a class schedule and the elevation. The standalone model path only needs the Python dependencies. Use a fresh checkout to avoid mixing files from different versions.

## Recreate the offline edition

```bash
set -eo pipefail
bash build.sh
(
  cd build
  node smoke.cjs | tee Delivery/Checks/browser.txt
  node decode.mjs BrowserNuts.ifc | tee -a Delivery/Checks/browser.txt
  python check_ifc.py BrowserNuts.ifc | tee -a Delivery/Checks/browser.txt
)
python verify.py
python publish.py
(cd dist && sha256sum -c SHA256SUMS)
```

The full path validates the STEP files and EXPRESS constraints using IfcOpenShell, evaluates the full-tower IDS with IfcTester, decodes every model with IFC-Lite and compares a sample of world bounds with Open CASCADE. The contact scan and carriage sweep work on generator solids. The browser test uses the offline file. Run it with adequate memory for Chromium and WebGL. The release script builds the Pages and ZIP editions locally. It does not upload them.

The fingerprints in [checks/geometry.json](checks/geometry.json) cover complete STEP files. Only regenerate them with `python verify.py build/Delivery --record` after reviewing an intentional change. Timestamps in the STEP header are fixed to the edition date. ZIP timestamps and compression can vary.

## Independent comparisons

For an upgrade check, put all 18 IFC assets from [v1.1.0](https://github.com/louistrue/eiffel-tower-ifc/releases/tag/v1.1.0) together in one directory. Run `cd build` and then `python compare.py /absolute/directory`. The script streams each edition through IFC-Lite, matches oriented triangles one to one in world space and checks a 0.05 mm maximum coordinate deviation. Only a cyclic rotation of a triangle is permitted. A reversed face, changed count or unmatched triangle fails the test.

## Gallery

The published PNGs are the reviewed v1.1 camera plates. The 3D explorer reads the new geometry and product index. To render additional stills on a machine with OpenGL 3.3 and EGL, run these commands after the full build.

```bash
cd build
export PYTHONPATH="$PWD" EGL_PLATFORM=surfaceless
mkdir -p Detail Press Crown Cafe
python render.py
for study in detail press study cafe; do bash "$study.sh"; done
```

The historic [IFC-Lite Create writer](https://github.com/louistrue/eiffel-tower-ifc/blob/v1.1.0/src/writer.mjs) and original rendering workflow remain available in that tag.
