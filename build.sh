#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=2 OMP_NUM_THREADS=1
mkdir -p build
cp src/*.{py,cpp,mjs,cjs,js,sh} build/
cd build
mkdir -p Layers
layers=(Site Iron Arches Decks Summit Transport Steps Drives Fasteners Hydraulics Cornice)
python3 tower.py "${layers[@]}"
cat "${layers[@]/%/.jsonl}" | node writer.mjs Eiffel.ifc
for layer in "${layers[@]}"; do node writer.mjs "Layers/$layer.ifc" < "$layer.jsonl"; done
python3 elevation.py
if [[ ${1:-} == model ]]; then exit 0; fi
mkdir -p Delivery/{Details,Views,Checks} Press Cafe Detail Crown
export PYTHONPATH="$PWD"
{
node decode.mjs Eiffel.ifc Layers/*.ifc
node test-split.cjs
node decode.mjs Nuts.ifc
python3 validate.py
python3 audit.py "${layers[@]}"
python3 sample.py
python3 junctions.py
python3 contacts.py
python3 travel.py
g++ -std=c++17 -O2 contacts.cpp -o contacts
./contacts
python3 report.py
cp {contacts,deep,duplicates,disconnected,interfaces,travel}.tsv Delivery/Checks/
} 2>&1 | tee Delivery/Checks/verification.txt
../node_modules/.bin/esbuild inspect.js --bundle --minify --outfile=inspect.bundle.js
python3 viewer.py
python3 render.py
for script in detail press study cafe pressview; do bash "$script.sh"; done
cp Press/Eiffel.ifc Delivery/Details/Press.ifc
cp Detail/Eiffel.ifc Delivery/Details/Bearing.ifc
cp Crown/Eiffel.ifc Delivery/Details/Summit-study.ifc
cp Cafe/Eiffel.ifc Delivery/Details/Brasserie.ifc
node -e "const fs=require('fs');fs.writeFileSync('Delivery/Details/Anchor-nuts.ifc',require('./split.js')(fs.readFileSync('Eiffel.ifc','utf8'),['Fasteners'],'hexagon'))"
python3 cabin_detail.py | node writer.mjs Delivery/Details/Carriage.ifc
node decode.mjs Delivery/Details/*.ifc
cp {Elevation,Paris,Parvis,Couronne,Arc,Springing,Premier,Second,Machines,Mouflage,Sabot,Cabine,Portes,Renvoi}.png Detail/{Filetage,Joint,BearingSection}.png Cafe/{Names,Dining,Entrance}.png Press/{Wheel,Cylinder,Bank,Press}.png Crown/{Crown,Brackets,Gallery,Mast}.png Delivery/Views/
cp -r Eiffel.ifc Explore.html Layers Elevation.svg ../docs/Sources ../LICENSE Delivery/
sed "s|(REVIEW.md)|(Checks/review.md)|;s|(../checks/verification.txt)|(Checks/verification.txt)|" ../docs/MODEL.md > Delivery/README.md
cp ../docs/REVIEW.md Delivery/Checks/review.md
python3 gallery.py
