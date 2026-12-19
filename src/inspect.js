import subset from "./split.js"
import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
const $=id=>document.getElementById(id),canvas=$('model'),scene=new T.Scene(),camera=new T.PerspectiveCamera(38,1,.025,1800),renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true})
renderer.setPixelRatio(Math.min(2,devicePixelRatio))
const control=new OrbitControls(camera,canvas), sun=new T.DirectionalLight(0xffebcd,2.15)
sun.position.set(7,10,3);scene.add(sun,new T.HemisphereLight(0xf5f9ff,0xb69f87,1.81))
const cut=new T.Plane(new T.Vector3(0,-1,0),331)
renderer.clippingPlanes=[cut]
function draw(){
 const distance=camera.position.distanceTo(control.target)
 camera.near=Math.max(.005,distance*.008)
 camera.far=Math.max(500,distance+500)
 camera.updateProjectionMatrix()
 renderer.render(scene,camera)
}
control.addEventListener('change',draw)
control.zoomToCursor=true
function resize(){const w=canvas.clientWidth,h=canvas.clientHeight;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();draw()}
window.onresize=resize
const all=[],layers={},meta={}
const views=[
 ['01   Ensemble',[0,152,0],[248,82,565]],
 ['02   Le parvis',[0,26,0],[16,-24,136]],
 ['03   Palmettes',[0,39,44],[7,-5,25]],
 ['04   Sabot',[57.9,7,57.9],[5,2.9,4],['Fasteners','Iron','Site']],
 ['05   Cabine',[-43,28.81,-43],[-4,2,-9],['Transport','Drives']],
 ['06   Poulies',[15.85,112,15.85],[-6,4,6],['Transport','Drives']],
 ['07   Fives-Lille',[61,-4,61],[5,24,-27],['Hydraulics']],
 ['08   Mouflage',[53.4,-4,53.4],[4,11,-6],['Hydraulics']],
 ['09   Premier',[0,58,0],[25,72,63],['Decks','Cornice'],68],
 ['10   Deuxième',[0,118,0],[24,36,43],['Decks','Cornice']],
 ['11   Sommet',[0,281,0],[19,11,29],['Summit','Iron','Drives','Transport']],
 ['12   Antennes',[0,309,0],[26,9,54],['Summit']],
 ['13   Fondations',[51,-3,-51],[23,17,26],['Site'],-.47],
 ['14   Treuils',[0,280.6,-1.3],[5,4,8],['Drives','Transport']],
 ['15   Restaurant',[0,60,0],[9,55,42],['Decks'],60],
 ['16   Naissance',[35,22,48],[6,5,51],['Iron','Fasteners','Arches','Site']],
 ['17   Consoles',[0,272,0],[10,-9,26],['Summit','Iron']],
 ['18   Ancrages',[58.8,5,58.8],[7,-1,-7],['Fasteners','Iron'],10]
]
function level(z){cut.constant=+z;$('slice').value=z;$('height').textContent=z+' m';draw()}
$('slice').oninput=e=>level(e.target.value)
let selected
function select(obj,hit){
 if(selected){scene.remove(selected);selected.geometry.dispose();selected.material.dispose();selected=null}
 let text='Click a component to identify it'
 if(obj){
  const starts=obj.userData.starts
  let a=0,b=starts.length
  while(a+1<b){let mid=(a+b)>>1;if(starts[mid][0]<=hit.faceIndex*3)a=mid;else b=mid}
  const [offset,id]=starts[a],end=starts[a+1]?.[0]??obj.geometry.index.count
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',obj.geometry.attributes.position)
  geo.setIndex(obj.geometry.index)
  geo.setDrawRange(offset,end-offset)
  selected=new T.Mesh(geo,new T.MeshBasicMaterial({color:0xf88925,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}))
  scene.add(selected)
  const [layer,name,cls,pre,ty]=meta[id]
  text='#'+id+'  /  '+name+'  ·  '+cls+' · '+pre+'  /  Type #'+ty+'  /  '+layer
 }
 $('info').textContent=text;draw()
}
function view(i){const [n,c,d,show,z]=views[i];for(const [name,group] of Object.entries(layers))group.visible=$(name).checked=!show||show.includes(name)
control.target.set(...c);camera.position.copy(control.target).add(new T.Vector3(...d).multiplyScalar(Math.max(1,.85/camera.aspect)))
control.update();select(null);level(z??331);document.querySelectorAll('button').forEach((b,j)=>b.classList.toggle('on',i===j))}
const pointer=new T.Vector2(),ray=new T.Raycaster()
let start
canvas.onpointerdown=e=>start=[e.clientX,e.clientY]
canvas.onpointerup=e=>{if(!start||Math.hypot(e.clientX-start[0],e.clientY-start[1])>4)return
 const box=canvas.getBoundingClientRect();pointer.set((e.clientX-box.left)/box.width*2-1,1-(e.clientY-box.top)/box.height*2);ray.setFromCamera(pointer,camera)
 const hit=ray.intersectObjects(all.filter(o=>o.parent.visible),false).find(h=>h.point.y<=cut.constant);select(hit?.object,hit)}
async function inflate(data){
 const raw=Uint8Array.from(atob(data),c=>c.charCodeAt(0))
 return new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip')))
}
async function init(){
 Object.assign(meta,await (await inflate(window.catalog)).json());window.catalog=null
 const b=await (await inflate(window.data)).arrayBuffer();window.data=null
 // Batch draw calls by layer and finish. Index offsets retain individual picking.
 const groups=new Map()
 for(let pos=0;pos<b.byteLength;){
  const [n,m,id]=new Uint32Array(b,pos,3),color=new Float32Array(b,pos+12,4);pos+=28
  const name=meta[id][0],key=name+':'+color.join(',')
  const batch=groups.get(key)??{name,color,n:0,m:0,items:[]}
  batch.items.push([pos,n,m,id]);batch.n+=n;batch.m+=m
  groups.set(key,batch);pos+=4*(n+m)
 }
 for(const {name,color:[r,g,bl,a],n,m,items} of groups.values()){
  const verts=new Float32Array(n),indices=new Uint32Array(m),starts=[]
  let v=0,t=0
  for(const [p,nv,nt,id] of items){
   verts.set(new Float32Array(b,p,nv),v)
   const faces=new Uint32Array(b,p+4*nv,nt)
   starts.push([t,id])
   for(let i=0;i<nt;i++)indices[t+i]=faces[i]+v/3
   v+=nv;t+=nt
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.BufferAttribute(verts,3))
  geo.setIndex(new T.BufferAttribute(indices,1))
  const group=layers[name]??=new T.Group()
  const mat=new T.MeshStandardMaterial({color:new T.Color().setRGB(r,g,bl,T.SRGBColorSpace),side:T.DoubleSide,flatShading:true,roughness:.73,transparent:a<1,opacity:a})
  const obj=new T.Mesh(geo,mat);obj.userData.starts=starts;group.add(obj);all.push(obj)
 }
for(const key of Object.keys(layers).sort()){
 const group=layers[key];scene.add(group)
 const l=document.createElement('label');l.innerHTML='<input id="'+key+'" type=checkbox checked> '+key+' <a href="Layers/'+key+'.ifc">IFC ↗</a>';$('layers').append(l)
 $(key).onchange=e=>{group.visible=e.target.checked;select(null)}
}
views.forEach(([n],i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>view(i);$('views').append(b)})
resize();view(0)
}
init().catch(e=>{$('info').textContent=e.message;console.error(e)})
$('split').onclick=async()=>{
 try{
 const file=$('source').files[0]
 if(!file)throw Error('Choose the supplied Eiffel.ifc above first.')
 const data=subset(await file.text(),Object.keys(layers).filter(x=>layers[x].visible),$('filter').value)
 const link=document.createElement('a');link.href=URL.createObjectURL(new Blob([data],{type:'application/octet-stream'}));link.download='Tour-selection.ifc';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),30000)
 $('info').textContent='Saved selection · '+(data.split('=IFCMAPPEDITEM(').length-1)+' products'
 }catch(e){$('info').textContent=e.message}
}
