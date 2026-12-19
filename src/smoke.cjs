const {chromium}=require("playwright");
(async()=>{
 const b=await chromium.launch({args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']})
 try{
 const p=await b.newPage({viewport:{width:940,height:700}}); p.on('pageerror',e=>console.log(e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,300))})
 await p.goto('file://'+process.cwd()+'/Explore.html');await p.waitForSelector('#views button',{timeout:60000})
 console.log(await p.locator('#layers').innerText(), await p.locator('#info').innerText())
 await p.screenshot({path:'overview.png'})
 await p.locator('#views button').nth(process.argv[2]?2:7).click()
 await p.screenshot({path:'check.png'})
 if(await p.locator('#views button').count()!==18)throw Error('View count')
 if(await p.locator('#layers input').count()!==11)throw Error('Layer count')
 for(const [i,label] of [[15,'springing'],[16,'brackets'],[17,'anchors']]){
  await p.locator('#views button').nth(i).click()
  await p.screenshot({path:label+'.png'})
 }
 await p.locator('#views button').nth(3).click()
 const rect=await p.locator('canvas').boundingBox()
 for(const u of [.5,.45,.55,.4,.6]){
  await p.mouse.click(rect.x+rect.width*u,rect.y+rect.height*.5)
  if((await p.locator('#info').innerText()).includes('Type #'))break
 }
 const picked=await p.locator('#info').innerText()
 console.log(picked)
 if(!picked.includes('Type #'))throw Error('Individual pick failed')
 await p.locator('#source').setInputFiles(process.cwd()+'/Eiffel.ifc')
 await p.locator('#filter').fill('hexagon')
 const event=p.waitForEvent('download',{timeout:60000})
 await p.locator('#split').click()
 const download=await event
 await download.saveAs('BrowserNuts.ifc')
 console.log(await p.locator('#info').innerText())
 if((await p.locator('#info').innerText())!=='Saved selection · 32 products')throw Error('wrong subset')
 await p.locator('#views button').nth(12).click()
 await p.screenshot({path:'foundation.png'})
 console.log('height',await p.locator('#height').innerText())
 }finally{await b.close()}
})()
