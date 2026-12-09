const {chromium}=require('C:/Users/miu99/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),crypto=require('crypto');
const out='work/20261124-reader/';
const hash=s=>crypto.createHash('sha256').update(s.replace(/\r\n/g,'\n')).digest('hex');
(async()=>{const browser=await chromium.launch({headless:true,channel:'msedge'});try{
const page=await browser.newPage({viewport:{width:1280,height:620},deviceScaleFactor:1.5}),errors=[];page.on('pageerror',e=>errors.push(String(e)));
const site='https://supercornumi.github.io/LearnPDFweb/';const assets=[];
for(const file of ['index.html','website/styles.css','website/reader.css','website/app.js']){
 const r=await page.request.get(site+file);const text=await r.text();fs.writeFileSync(out+'online-'+file.replaceAll('/','-'),text);
 assets.push({file,status:r.status(),matchesLocal:hash(text)===hash(fs.readFileSync(file,'utf8')),headers:r.headers()});
}
async function metrics(){return page.evaluate(()=>{const rect=id=>{const e=document.querySelector(id);if(!e)return null;const r=e.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height,right:r.right,bottom:r.bottom,scrollTop:e.scrollTop,scrollWidth:e.scrollWidth,clientWidth:e.clientWidth}};return {innerWidth,innerHeight,scrollX,scrollY,dpr:devicePixelRatio,viewport:visualViewport?{width:visualViewport.width,height:visualViewport.height,scale:visualViewport.scale,offsetLeft:visualViewport.offsetLeft,offsetTop:visualViewport.offsetTop}:null,html:rect('html'),body:rect('body'),reader:rect('.reader'),stream:rect('#reader-stream'),tools:rect('.reader-tools'),image:rect('#pdf-page-62 img'),explanations:rect('#pdf-page-62 .page-explanations'),focus:document.body.classList.contains('reading-focus')}});}
const views=[];
for(const [kind,url] of [['online',site],['local',pathToFileURL(path.resolve('index.html')).href]]){
 await page.goto(url+'#/linear-algebra/lecture-6/pages/62');await page.waitForSelector('#reader-stream');
 await page.evaluate(()=>{localStorage.setItem('reader-header','open')});await page.reload();await page.waitForFunction(()=>document.getElementById('page-select').value==='62');await page.waitForTimeout(400);
 views.push({kind,mode:'open',...await metrics()});await page.screenshot({path:out+kind+'-before.png'});
 await page.locator('#reading-focus-toggle').click();await page.waitForTimeout(400);views.push({kind,mode:'focus',...await metrics()});await page.screenshot({path:out+kind+'-focus-before.png'});
}
fs.writeFileSync(out+'audit-results.json',JSON.stringify({assets,views,errors},null,2));console.log(JSON.stringify({assets:assets.map(({file,status,matchesLocal})=>({file,status,matchesLocal})),views,errors},null,2));
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
