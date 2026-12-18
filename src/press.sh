set -e
cd Press
export PYTHONPATH=.. LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 ../press.py
node ../writer.mjs Eiffel.ifc <Hydraulics.jsonl
node ../decode.mjs Eiffel.ifc
sed '/^render(\x27Elevation/,$d' ../render.py |sed 's/4096/1536/g' >proof.py
cat >>proof.py <<'PY'
render('Bank',(2,2.5,-4.75),(-.6,-1,.37),8.8,1.42,1300)
render('Wheel',(25.23,3,-4.98),(.37,-1,.39),7.85,1.42,1300)
render('Cylinder',(13.68,3.08,-4.77),(.81,-1,.32),2.38,1.42,1300)
render('Press',(14.2,2.9,-4.9),(.27,-1,.4),31,4.45,1580)
PY
python3 proof.py
