set -e
cd Detail
export PYTHONPATH=.. LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cp ../Details/Bearing.ifc Eiffel.ifc
node ../decode.mjs Eiffel.ifc
sed '/^render(\x27Elevation/,$d' ../render.py |sed 's/4096/1536/g' >proof.py
cat >>proof.py <<'PY'
from shoes import axes
p=axes(0,0,0)
render('BearingSection',p(0,0,-.83),(-.82,.82,0),9.4,1.10,1600)
render('Joint',p(0,0,1.32),(.91,-.47,.43),4.85,1.27,1580)
render('Filetage',p(.68,0,1.49),(.95,.16,.48),1.05,1.33,1350)
PY
PYTHONPATH=.. LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 proof.py
