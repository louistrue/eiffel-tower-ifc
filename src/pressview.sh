set -e
cd Press
python3 - <<'PY'
s=open('../inspect.js').read()
s=s[:s.index(" ['01")]+""" ['01   Hydraulic press',[14.2,-4.9,-2.9],[10,15,46]],
 ['02   Fixed bank',[2,-4.75,-2.5],[-5,3,8]],
 ['03   Piston gland',[13.68,-4.77,-3.08],[1.55,.65,2]],
 ['04   Carriage',[25.23,-4.98,-3],[3,3.5,8]]
"""+s[s.index(']\nfunction level'):]
open('p.js','w').write(s.replace("331","2").replace('./split.js','../split.js').replace("Layers/'+key+'.ifc","Press.ifc"))
PY
../../node_modules/.bin/esbuild p.js --bundle --minify --outfile=inspect.bundle.js
python3 ../viewer.py
sed -i 's/331 m/2 m/;s/"331"/"2"/g' Explore.html
sed -i 's/href="Eiffel.ifc"/href="Press.ifc"/;s/Complete IFC/Press IFC/;s/Eiffel.ifc/Press.ifc/g;s/href="index.html"/href="..\/index.html"/;s/href="README.md"/href="..\/README.md"/;s/La Tour Eiffel/Fives-Lille/g;s/1889–2022/1899/g' Explore.html
cp Explore.html ../Delivery/Details/Press.html
