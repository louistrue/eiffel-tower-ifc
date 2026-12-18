// Limited to the IFC-Lite entity ordering in the supplied Eiffel.ifc
function subset(source,visible,filter=''){
 if(!source.includes('Tour Eiffel | interpretive reconstruction'))throw Error('Select Eiffel.ifc from this folder')
 const lines=source.split('\n'),skip=new Set(),allowed=new Set()
 for(const l of lines){
  if(!/^#\d+=IFC(MEMBER|BUILDINGELEMENTPROXY)\(/.test(l))continue
  const id=Number(l.slice(1,l.indexOf('='))),layer=l.split("',$,'").at(-1).split("'")[0]
  if(visible.includes(layer)&&l.split("'")[3].toLowerCase().includes(filter.toLowerCase()))allowed.add('#'+id)
  else for(let j=0;j<5;j++)skip.add(id-j)
 }
 if(!allowed.size)throw Error('No matching components')
 let output=[]
 for(let l of lines){
  if(l.startsWith('#')){
   const id=Number(l.slice(1,l.indexOf('=')))
   if(skip.has(id))continue
   if(l.includes('=IFCSTYLEDITEM(')&&skip.has(Number(l.split('(#')[1].split(',')[0])))continue
   if(l.includes('=IFCRELCONTAINEDINSPATIALSTRUCTURE(')){
    const list=l.match(/,\((#\d+(?:,#\d+)*)\),#/)[1]
    const ids=list.split(',').filter(x=>allowed.has(x))
    if(!ids.length)continue
    l=l.replace('('+list+')','('+ids.join(',')+')')
   }
  }
  output.push(l)
 }
 return output.join('\n')
}
if(typeof module!=='undefined')module.exports=subset
