import fs from 'node:fs'
const {default:init,IfcAPI}=await import("@ifc-lite/wasm")
const base=new URL(".",import.meta.resolve("@ifc-lite/wasm"));
await init({module_or_path: fs.readFileSync(new URL('ifc-lite_bg.wasm',base))})
const api=new IfcAPI()
try{
for(const file of process.argv.slice(2)){
 const content=fs.readFileSync(file,'utf8'),m=api.parseMeshes(content), ids=new Set(), colors=new Set()
 const fd=file==='Eiffel.ifc'?fs.openSync("decoded.bin","w"):null
 const lo=[Infinity,Infinity,Infinity],hi=lo.map(x=>-x)
 try{
  for(let i=0;i<m.length;i++){
   const e=m.get(i)
   try{
    ids.add(e.expressId);colors.add(e.color.join(','))
    const p=e.positions,t=e.indices
    for(let j=0;j<p.length;j++){const v=p[j];if(!Number.isFinite(v))throw Error('NaN');lo[j%3]=Math.min(lo[j%3],v);hi[j%3]=Math.max(hi[j%3],v)}
    if(fd!==null)for(const a of [new Uint32Array([p.length,t.length,e.expressId]),e.color,p,t])fs.writeFileSync(fd,new Uint8Array(a.buffer,a.byteOffset,a.byteLength))
   }finally{e.free()}
  }
  const expected=content.split('=IFCMAPPEDITEM(').length-1
  console.log(JSON.stringify({file,expected,products:ids.size,meshes:m.length,triangles:m.totalTriangles,colors:colors.size,lo,hi}))
  if(!process.env.COMPARISON&&ids.size!==expected)throw Error('Missing geometry')
 }finally{m.free();if(fd!==null)fs.closeSync(fd)}
}
}finally{api.free()}
