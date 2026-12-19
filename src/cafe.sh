set -e
cd Cafe
export PYTHONPATH=.. LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cp ../Details/Brasserie.ifc Eiffel.ifc
node ../decode.mjs Eiffel.ifc
sed '/^render(\x27Elevation/,$d' ../render.py |sed 's/4096/1536/g;s/record\[0\]/record[1]/g' >proof.py
cat >>proof.py <<'PY'
render('Names',(0,35.4,57.35),(0,1,.005),10,5,1300)
render('Dining',(0,28,59),(.26,-1,.32),21,2.1,1380,exclude=['faceted glazing','folded roof','standing roof seam','entry sign panel','MADAME BRASSERIE','sign support','city-side glazing','top fascia','diagonal curtain mast','curtain transom'])
render('Entrance',(0,24,60.5),(.08,-1,.05),13,2.1,1300)
PY
python3 proof.py
