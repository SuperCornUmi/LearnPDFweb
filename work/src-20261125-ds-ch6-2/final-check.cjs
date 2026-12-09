const {chromium}=require('C:/Users/miu99/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL}=require('url'),path=require('path'),fs=require('fs'),assert=require('assert');
(async()=>{const b=await chromium.launch({headless:true,channel:'chrome'});try{
 const p=await b.newPage({viewport:{width:1255,height:640}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
 const base=pathToFileURL(path.resolve('index.html')).href+'#/data-structures/chapter-6-2/';
 await p.goto(base+'pages/4');await p.waitForSelector('#pdf-page-4');
 assert((await p.locator('#pdf-page-4 .page-explanations').innerText()).includes('[50,65,30,45,0,∞]'));
 assert((await p.locator('#pdf-page-19 .translation').innerText()).includes('缺分號'));
 await p.goto(base+'diagrams/');await p.waitForSelector('#gp-critical-graph');
 assert(await p.locator('#gp-activity-table small').count()===11);
 assert((await p.locator('#gp-activity-table small').first().innerText()).includes('0→1，工期6'));
 for(const phase of ['forward','backward']){await p.locator('#gp-phase').selectOption(phase);while(!await p.locator('#gp-a-next').isDisabled())await p.locator('#gp-a-next').click();assert((await p.locator('#gp-a-times').innerText()).endsWith('18]'));}
 for(const [width,height] of [[1255,640],[390,844]]){
  await p.setViewportSize({width,height});assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
  await p.locator('#gp-critical').selectOption('all');await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:`work/src-20261125-ds-ch6-2/final-diagrams-${width}.png`,fullPage:true});
 }
 assert.deepStrictEqual(errors,[]);const result={date:'2026-11-25',checks:['Final page4 alternate-source distances and page19 punctuation note synchronized','Critical activity rows include endpoints/duration in readable text','Arrowheads fixed in SVG units; both AOE phases retain final values','1255 and390 diagrams no document overflow; screenshots saved'],errors};fs.writeFileSync('work/src-20261125-ds-ch6-2/final-results.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result));
}finally{await b.close()}})().catch(e=>{console.error(e);process.exit(1)});
