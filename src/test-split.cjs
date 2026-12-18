const fs=require('fs'),subset=require('./split.js'),src=fs.readFileSync('Eiffel.ifc','utf8')
const part=subset(src,['Fasteners','Hydraulics'],'hexagon')
fs.writeFileSync('Nuts.ifc',part)
