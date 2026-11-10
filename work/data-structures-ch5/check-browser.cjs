const {chromium}=require('C:/Users/miu99/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL}=require('url'),path=require('path'),fs=require('fs'),assert=require('assert');
(async()=>{const browser=await chromium.launch({headless:true,channel:'chrome'});try{
const p=await browser.newPage({viewport:{width:1882,height:960}}),errors=[],checks=[];
p.on('pageerror',e=>errors.push(String(e)));p.on('requestfailed',r=>errors.push(r.url()+' '+r.failure()?.errorText));
const base=pathToFileURL(path.resolve('index.html')).href,unit='#/data-structures/chapter-5',out='work/data-structures-ch5/';
const go=async mode=>{await p.goto(base+unit+'/'+mode);await p.waitForTimeout(180);};
const expand=async()=>{if(await p.locator('#reading-focus-toggle').count()&&!(await p.locator('.mode-tabs').isVisible()))await p.locator('#reading-focus-toggle').click()};
const noOverflow=async tag=>assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'overflow '+tag);
const waitAt=async n=>p.waitForFunction(n=>{const s=document.getElementById('reader-stream'),t=document.getElementById('pdf-page-'+n);return document.getElementById('page-select').value===String(n)&&Math.abs(s.scrollTop-Math.min(t.offsetTop,s.scrollHeight-s.clientHeight))<3},n);
await p.goto(base);assert((await p.locator('.hero-stats').innerText()).includes('372'));assert(await p.locator('.course-card').count()===3);
await p.getByRole('link',{name:/COMPUTER SCIENCE/}).click();await p.waitForSelector('.chapter-row');assert(await p.locator('.chapter-row').count()===1);await p.screenshot({path:out+'website-course.png',fullPage:true});
await p.locator('.chapter-row').click();await p.waitForSelector('#reader-stream');assert(await p.locator('.page-section').count()===82);assert(await p.locator('#page-select option').count()===82);
for(let i=1;i<=82;i++){
 await p.evaluate(v=>readerJump(v),i);await p.waitForFunction(v=>{const im=document.querySelector('#pdf-page-'+v+' img');return im.complete&&im.naturalWidth>0},i);
 const part=i<=32?1:2,n=part===1?i:i-32;
 assert((await p.locator('#pdf-page-'+i+' .panel-label').innerText()).includes(`5-${part} PDF p. ${n}`));
 assert((await p.locator('#pdf-page-'+i+' .panel-label a').getAttribute('href')).endsWith(`#page=${n}`));
 if(part===2)assert((await p.locator('#pdf-page-'+i+' .panel-label a').getAttribute('href')).includes('CH5-2_2026.pdf'));
 assert(await p.locator('#pdf-page-'+i+' .translation').count()===1);
}
for(const n of [1,33])assert((await p.locator('#pdf-page-'+n+' img').getAttribute('src')).endsWith(`cover-${n}.svg`));
assert(await p.locator('#pdf-page-72 pre').count()===1);assert(await p.locator('#pdf-page-2 .supplement').count()===0);
checks.push('82 image assets, source labels/links, both generated covers, code and optional supplement rendering');
await p.evaluate(()=>readerJump(55));await p.locator('#reading-focus-toggle').click();assert(await p.locator('#page-select').inputValue()==='55');await p.locator('#reading-focus-toggle').click();await p.reload();await p.waitForSelector('#reader-stream');assert(!(await p.locator('.mode-tabs').isVisible()));assert(await p.locator('#page-select').inputValue()==='55');
await p.evaluate(()=>readerJump(50));await p.screenshot({path:out+'website-reader.png',fullPage:true});
const stream=await p.locator('#reader-stream').evaluate(e=>({s:e.scrollTop,w:scrollY}));await p.locator('#reader-stream').hover();await p.mouse.wheel(0,600);await p.waitForTimeout(250);assert(await p.locator('#reader-stream').evaluate(e=>e.scrollTop)>stream.s);assert(await p.evaluate(()=>scrollY)===stream.w);
await p.evaluate(()=>readerJump(32));await p.locator('#directory-toggle').click();await p.locator('#page-search').fill('sizeof');assert(await p.locator('[data-page]:visible').count()>0);await p.locator('#page-search').fill('unfindableZZZZ');assert(await p.locator('#search-empty').isVisible());await p.locator('#page-search').fill('');await p.locator('#directory-toggle').click();
for(const n of [33,34,62,72,82]){await p.locator('#page-select').selectOption(String(n));await waitAt(n);}
await p.locator('#reader-stream').focus();await p.keyboard.press('ArrowLeft');await waitAt(81);
await p.evaluate(()=>readerJump(50));await p.locator('#pdf-page-50 [data-zoom]').click();assert(await p.locator('#image-dialog').isVisible());await p.locator('#image-dialog .close').click();
checks.push('header collapse preference/reload, independent scroll, TOC search, cross-source jump, keyboard, zoom');
await expand();await p.getByRole('link',{name:'精簡簡報',exact:true}).click();await p.waitForSelector('#slide-select');assert(await p.locator('#slide-select option').count()===23);
await p.locator('#slide-next').scrollIntoViewIfNeeded();let y=await p.locator('#slide-next').evaluate(e=>e.getBoundingClientRect().y),sy=await p.evaluate(()=>scrollY);
for(let i=2;i<=23;i++){await p.locator('#slide-next').click();await p.waitForFunction(v=>document.getElementById('slide-select').value===String(v),i);assert(Math.abs(await p.locator('#slide-next').evaluate(e=>e.getBoundingClientRect().y)-y)<2);assert(await p.evaluate(()=>scrollY)===sy);}
assert((await p.locator('.slide-footer').innerText()).includes('5-2 PDF p. 49'));assert((await p.locator('.speaker a').getAttribute('href')).endsWith('/pages/81'));
await p.locator('#slide-select').selectOption('13');await p.locator('#main').focus();await p.keyboard.press('ArrowRight');await p.waitForFunction(()=>document.getElementById('slide-select').value==='14');
await p.locator('#fullscreen').click();assert(await p.evaluate(()=>!!document.fullscreenElement));await p.locator('#slide-next').click();assert(await p.locator('#slide-select').inputValue()==='15');await p.evaluate(()=>document.exitFullscreen());
checks.push('23 slides sequential clicks keep button/scroll positions, precise source refs, keyboard and fullscreen');
await p.getByRole('link',{name:'完整筆記',exact:true}).click();await p.waitForSelector('#notes-body');assert(await p.locator('#notes-body section').count()===82);assert((await p.locator('#note-82 h2').innerText()).includes('5-2 PDF p. 50'));
await p.locator('#toggle-md').click();assert((await p.locator('#notes-body pre').innerText()).includes('5-2 PDF p. 50'));await p.locator('#toggle-md').click();
const dl=await p.locator('.download-bar a[download]').getAttribute('href');assert(fs.existsSync(path.resolve(dl)));const event=p.waitForEvent('download');await p.locator('.download-bar a[download]').click();assert((await event).suggestedFilename()==='data-structures-ch5-notes.md');
await p.emulateMedia({media:'print'});await noOverflow('print');await p.emulateMedia({media:'screen'});checks.push('notes all 82 sections, Markdown toggle, actual download and print layout');
await p.getByRole('link',{name:'圖解整理',exact:true}).click();
for(const [kind,expected] of [['pre','+ * * / A B C D E'],['in','A / B * C * D + E'],['post','A B / C * D * E +'],['level','+ * E * D / C A B']]){await p.locator('#tree-order').selectOption(kind);for(let i=0;i<9;i++)await p.locator('#tree-step').click();assert((await p.locator('#tree-output').innerText()).endsWith(expected));assert(await p.locator('#tree-step').isDisabled());}
for(let i=0;i<4;i++)await p.locator('#heap-next').click();assert((await p.locator('#heap-array').innerText()).includes('21'));assert(await p.locator('#heap-next').isDisabled());
assert.deepStrictEqual(await p.locator('#heap-array tr td:nth-child(2)').allTextContents(),['21','15','20','14','10','2','5']);await p.locator('#heap-reset').click();assert(await p.locator('#heap-array tr').count()===6);await p.screenshot({path:out+'website-diagrams.png',fullPage:true});
checks.push('interactive four traversals and heap trace final array/reset');
await p.getByRole('link',{name:'來源與文獻',exact:true}).click();await p.waitForSelector('.ref-card');assert(await p.locator('.ref-card').count()===6);
for(const [width,height] of [[1882,960],[1255,640],[390,844],[768,900]]){
 await p.setViewportSize({width,height});
 for(const mode of ['pages/72','slides/20','notes/','diagrams/','references/']){await go(mode);await noOverflow(`${width} ${mode}`);}
 await go('pages/72');if(await p.locator('.mode-tabs').isVisible())await p.locator('#reading-focus-toggle').click();await p.waitForTimeout(150);
 if(width>=1000){const r=await p.locator('#pdf-page-72 img').evaluate(e=>{const r=e.getBoundingClientRect(),s=document.getElementById('reader-stream').getBoundingClientRect();return {h:r.height,available:s.height}});assert(r.h<=r.available+1,JSON.stringify(r));}
 if(width===1255)await p.screenshot({path:out+'website-short.png',fullPage:true});if(width===390)await p.screenshot({path:out+'website-mobile.png',fullPage:true});
}
checks.push('1882×960, 1255×640, 390×844, 768×900 all modes no horizontal overflow; source images fit desktop height');
await p.setViewportSize({width:1440,height:900});
for(const [key,count] of [['linear-algebra/lecture-5',87],['linear-algebra/lecture-6',152],['assembly-language/chapter-8',51]]){await p.goto(base+'#/'+key+'/pages/18');await p.waitForSelector('#reader-stream');assert(await p.locator('.page-section').count()===count);await p.waitForFunction(()=>{const i=document.querySelector('#pdf-page-18 img');return i.complete&&i.naturalWidth>0});await p.goto(base+'#/'+key+'/diagrams/');assert(await p.locator('.diagram-card').count()>0);}
checks.push('all three previous units retain pages/assets/diagrams');assert.deepStrictEqual(errors,[]);
fs.writeFileSync(out+'browser-results.json',JSON.stringify({date:'2026-11-10',checks,errors},null,2));console.log(JSON.stringify({checks,errors},null,2));
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
