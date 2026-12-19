set -e
mkdir -p Crown
cd Crown
export PYTHONPATH=.. LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -c "from geometry import Model; import summit; g=Model('Summit'); summit.build(g); g.save()"
node ../writer.mjs Eiffel.ifc <Summit.jsonl
node ../decode.mjs Eiffel.ifc
sed '/^render(\x27Elevation/,$d' ../render.py |sed 's/4096/1536/g' >proof.py
cat >>proof.py <<'PY'
render('Brackets',(0,0,272),(.44,-1,-.35),22,1.65,1700)
render('Crown',(0,0,298),(.65,-1,.21),36,.54,890)
render('Gallery',(0,0,278.3),(.36,-1,.31),23,1.65,1180)
render('Mast',(0,0,290),(.4,-1,.47),16,1.38,1180)
PY
python3 proof.py
