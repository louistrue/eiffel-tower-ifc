set -e
cd Cafe
export PYTHONPATH=.. LP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 - <<'PY'
from decks import *
from geometry import Model
g=Model('Decks');s=Side(g,0,'Trocadero / ')
pavilion(s,'MADAME BRASSERIE',57.63,42,-32.25,-24.2,5.08)
frieze(s,35.345,54.20,57.63,NAMES[0].split());g.save()
PY
node ../writer.mjs Eiffel.ifc <Decks.jsonl
node ../decode.mjs Eiffel.ifc
sed '/^render(\x27Elevation/,$d' ../render.py |sed 's/4096/1536/g;s/names\[i\],v/labels[i],v/; /names={}/a labels={}
 /names\[int/a\  labels[int(l.split("=")[0][1:])]=l.split(chr(39))[3].split(" / ")[1]' >proof.py
cat >>proof.py <<'PY'
render('Names',(0,35.4,57.35),(0,1,.005),10,5,1300)
render('Dining',(0,28,59),(.26,-1,.32),21,2.1,1380,exclude=['faceted glazing','folded roof','standing roof seam','entry sign panel','MADAME BRASSERIE','sign support','city-side glazing','top fascia','diagonal curtain mast','curtain transom'])
render('Entrance',(0,24,60.5),(.08,-1,.05),13,2.1,1300)
PY
python3 proof.py
