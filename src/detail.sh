set -e
cd Detail
PYTHONPATH=.. python3 ../detail.py
node ../writer.mjs Eiffel.ifc <Fasteners.jsonl
node ../decode.mjs Eiffel.ifc
sed '/^render(\x27Elevation/,$d' ../render.py |sed 's/4096/1536/g' >proof.py
echo "render('Joint',(0,0,7.42),(1,-.61,.5),3.85,1.27,1580)" >>proof.py
echo "render('Filetage',(.688,0,7.83),(.91,-.33,.5),.68,1.33,1350)" >>proof.py
LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 proof.py
