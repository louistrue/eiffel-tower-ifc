// Graph projection for the one-record-per-line Eiffel v2 exchange.
// Keep ancestors, trim inverse relationships, then walk forward references.
// Entity identifiers need not be contiguous or in dependency order.
function subset(source,visible,filter=''){
 if(!source.includes('Eiffel Tower semantic reconstruction'))throw Error('Choose a v2 Eiffel IFC')
 const input=source.split('\n'), rows=[],relations=[],styles=[],keep=new Set(),todo=[]
 const clean=s=>s.replace(/'(?:[^']|'')*'/g,'')
 const refs=s=>(clean(s).match(/#\d+/g)||[]).map(x=>Number(x.slice(1)))
 const add=id=>{if(!keep.has(id)){keep.add(id);todo.push(id)}}
 const title=filter.trim().toLowerCase()
 let selected=0
 const allowed=new Set(visible)
 for(const line of input){
  const start=line.match(/^#(\d+)=(IFC\w+)\(/)
  if(!start)continue
  const id=+start[1],type=start[2],body=line.slice(start[0].length,-2)
  rows[id]=line
  if(type.startsWith('IFCREL')){relations.push([id,type,refs(body)]);continue}
  if(type==='IFCSTYLEDITEM'){styles.push([id,refs(body)[0]]);continue}
  if(type==='IFCPROJECT')add(id)
  if(!/-[a-f0-9]{32}'/.test(body))continue
  const tag=body.match(/'([A-Za-z]+)-[a-f0-9]{32}'/)
  const name=body.match(/^'[^']+',\$,'((?:[^']|'')*)',\$,\$,#\d+,#\d+,/)
  if(tag&&name&&allowed.has(tag[1])&&name[1].replaceAll("''","'").toLowerCase().includes(title)){add(id);selected++}
 }
 if(!selected)throw Error('No matching components')
 const trim=(id,ids)=>{
  if(!ids.length)return
  rows[id]=rows[id].replace(/\(#\d+(?:,#\d+)*\)/,'('+ids.map(i=>'#'+i).join(',')+')')
  add(id)
 }
 // Spatial containment and decomposition form an upward tree.
 const parent=new Map()
 for(const [,type,ids] of relations){
  if(type==='IFCRELAGGREGATES')for(const i of ids.slice(1))parent.set(i,ids[0])
  if(type==='IFCRELCONTAINEDINSPATIALSTRUCTURE')for(const i of ids.slice(0,-1))parent.set(i,ids.at(-1))
 }
 for(const id of keep)if(parent.has(id))add(parent.get(id))
 for(const [id,type,ids] of relations){
  if(type==='IFCRELAGGREGATES')trim(id,ids.slice(1).filter(i=>keep.has(i)))
  if(type==='IFCRELCONTAINEDINSPATIALSTRUCTURE'||type==='IFCRELDEFINESBYTYPE'||type==='IFCRELDEFINESBYPROPERTIES'||type==='IFCRELASSIGNSTOGROUP'){
   const children=ids.slice(0,-1).filter(i=>keep.has(i))
   if(children.length){trim(id,children);add(ids.at(-1))}
  }
  if(type==='IFCRELNESTS'&&keep.has(ids[0])){add(id);ids.forEach(add)}
 }
 for(const [id,type,ids] of relations){
  if(type==='IFCRELREFERENCEDINSPATIALSTRUCTURE'&&keep.has(ids.at(-1)))trim(id,ids.slice(0,-1).filter(i=>keep.has(i)))
  if(type.startsWith('IFCRELASSOCIATES'))trim(id,ids.slice(0,-1).filter(i=>keep.has(i)))
  if(type.startsWith('IFCRELCONNECTS')&&ids.every(i=>keep.has(i)))add(id)
 }
 function walk(){while(todo.length){
  const i=todo.pop()
  if(!rows[i])throw Error('Dangling STEP reference #'+i)
  for(const ref of refs(rows[i].slice(rows[i].indexOf('=')+1)))add(ref)
 }}
 walk()
 for(const [id,item] of styles)if(keep.has(item))add(id)
 walk()
 return input.map(l=>l.startsWith('#')?(keep.has(+l.slice(1,l.indexOf('=')))?rows[+l.slice(1,l.indexOf('='))]:null):l).filter(l=>l!==null).join('\n')
}
if(typeof module!=='undefined')module.exports=subset
