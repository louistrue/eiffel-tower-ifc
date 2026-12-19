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
 await p.locator('#source').setInputFiles(process.cwd()+'/Eiffel.ifc')
 await p.locator('#filter').fill('hexagon')
 const event=p.waitForEvent('download',{timeout:60000})
 await p.locator('#split').click()
 const download=await event
 await download.saveAs('BrowserNuts.ifc')
 console.log(await p.locator('#info').innerText())
 await p.locator('#views button').nth(12).click()
 await p.screenshot({path:'foundation.png'})
 console.log('height',await p.locator('#height').innerText())
 }finally{await b.close()}
})()
