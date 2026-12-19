#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=2 OMP_NUM_THREADS=1
mkdir -p build
cp src/*.{py,tsv,cpp,mjs,cjs,js,sh} build/
cd build
mkdir -p Layers Details
layers=(Site Iron Arches Decks Summit Transport Steps Drives Fasteners Hydraulics Cornice)
python3 collect.py "${layers[@]}" Bearing Brasserie Press
python3 author.py Eiffel.ifc Layers/{Site,Iron,Arches,Decks,Summit,Transport,Steps,Drives,Fasteners,Hydraulics,Cornice}.ifc Details/{Anchor-nuts,Bearing,Carriage,Press,Brasserie,Summit-study}.ifc
python3 elevation.py
if [[ ${1:-} == model ]]; then exit 0; fi
mkdir -p Delivery/{Details,Views,Checks} Press
export PYTHONPATH="$PWD"
{
for file in Eiffel.ifc Layers/*.ifc Details/*.ifc; do
  node decode.mjs "$file" 2>decoder.log || { tail -50 decoder.log; exit 1; }
  python3 check_ifc.py "$file"
done
node test-split.cjs
node decode.mjs Nuts.ifc
python3 check_ifc.py Nuts.ifc
python3 check_ids.py
python3 check_geometry.py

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
cp Details/Press.ifc Press/Eiffel.ifc
(cd Press && node ../decode.mjs Eiffel.ifc)
bash pressview.sh
cp -r Eiffel.ifc Explore.html Layers Details Elevation.svg ../docs/{Sources,Views} ../LICENSE Delivery/
cp classes.tsv Eiffel.ids Delivery/Checks/
python3 offline.py
cp ../docs/REVIEW.md Delivery/Checks/review.md
python3 gallery.py
