const {chromium}=require('C:/Users/miu99/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL}=require('url'),path=require('path'),fs=require('fs'),assert=require('assert');
(async()=>{const browser=await chromium.launch({headless:true,channel:'chrome',downloadsPath:path.resolve('work/src-20261110-ds-ch6-1/download-check')});try{
const p=await browser.newPage({viewport:{width:1882,height:960},acceptDownloads:true}),errors=[],checks=[];
p.on('pageerror',e=>errors.push(String(e)));p.on('requestfailed',r=>errors.push(r.url()+' '+r.failure()?.errorText));
const base=pathToFileURL(path.resolve('index.html')).href,unit='#/data-structures/chapter-6-1',out='work/src-20261110-ds-ch6-1/';
const go=async mode=>{await p.goto(base+unit+'/'+mode);await p.waitForTimeout(180);};
const expand=async()=>{if(await p.locator('#reading-focus-toggle').count()&&!(await p.locator('.mode-tabs').isVisible()))await p.locator('#reading-focus-toggle').click();};
const noOverflow=async tag=>assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'overflow '+tag);
const waitAt=async n=>p.waitForFunction(n=>{const s=document.getElementById('reader-stream'),t=document.getElementById('pdf-page-'+n);return document.getElementById('page-select').value===String(n)&&Math.abs(s.scrollTop-Math.min(t.offsetTop,s.scrollHeight-s.clientHeight))<3},n);
await p.goto(base);assert((await p.locator('.hero-stats').innerText()).includes('432'));assert(await p.locator('.course-card').count()===3);
await p.getByRole('link',{name:/COMPUTER SCIENCE/}).click();await p.waitForSelector('.chapter-row');assert(await p.locator('.chapter-row').count()===2);await p.screenshot({path:out+'website-course.png',fullPage:true});
await p.locator('.chapter-row[href*="chapter-6-1"]').click();await p.waitForSelector('#reader-stream');assert(await p.locator('.page-section').count()===60);assert(await p.locator('#page-select option').count()===60);
for(let i=1;i<=60;i++){
 await p.evaluate(v=>readerJump(v),i);await p.waitForFunction(v=>{const im=document.querySelector('#pdf-page-'+v+' img');return im.complete&&im.naturalWidth>0},i);
 assert((await p.locator('#pdf-page-'+i+' .panel-label').innerText()).includes(`6-1 PDF p. ${i}`));
 assert((await p.locator('#pdf-page-'+i+' .panel-label a').getAttribute('href'))===`raw/pdfs/CH6-1_2026.pdf#page=${i}`);
 assert(await p.locator('#pdf-page-'+i+' .translation').count()===1);
}
assert((await p.locator('#pdf-page-1 img').getAttribute('src')).endsWith('cover-1.svg'));assert(await p.locator('#pdf-page-39 pre').count()===1);assert(await p.locator('#pdf-page-1 .supplement').count()===0);
checks.push('60 images loaded and source page links correct; custom cover/code/optional supplement rendering');
await p.evaluate(()=>readerJump(51));await p.locator('#reading-focus-toggle').click();assert(await p.locator('#page-select').inputValue()==='51');await p.locator('#reading-focus-toggle').click();await p.reload();await p.waitForSelector('#reader-stream');assert(!(await p.locator('.mode-tabs').isVisible()));assert(await p.locator('#page-select').inputValue()==='51');
await p.evaluate(()=>readerJump(35));await p.screenshot({path:out+'website-reader.png',fullPage:true});
const scroll=await p.locator('#reader-stream').evaluate(e=>({s:e.scrollTop,w:scrollY}));await p.locator('#reader-stream').hover();await p.mouse.wheel(0,600);await p.waitForTimeout(250);assert(await p.locator('#reader-stream').evaluate(e=>e.scrollTop)>scroll.s);assert(await p.evaluate(()=>scrollY)===scroll.w);
await p.locator('#directory-toggle').click();await p.locator('#page-search').fill('low');assert(await p.locator('[data-page]:visible').count()>0);await p.locator('#page-search').fill('unfindableZZZZ');assert(await p.locator('#search-empty').isVisible());await p.locator('#page-search').fill('');await p.locator('#directory-toggle').click();
for(const n of [23,39,51,58,60]){await p.locator('#page-select').selectOption(String(n));await waitAt(n);}
await p.locator('#reader-stream').focus();await p.keyboard.press('ArrowLeft');await waitAt(59);
await p.evaluate(()=>readerJump(51));await p.locator('#pdf-page-51 [data-zoom]').click();assert(await p.locator('#image-dialog').isVisible());assert((await p.locator('#zoom-caption').innerText()).startsWith('6-1 PDF p. 51'));await p.locator('#image-dialog .close').click();
checks.push('collapse/reload preference, internal scroll isolation, TOC search, page jump/sync, keyboard and zoom');
await expand();await p.getByRole('link',{name:'精簡簡報',exact:true}).click();await p.waitForSelector('#slide-select');assert(await p.locator('#slide-select option').count()===20);
await p.locator('#slide-next').scrollIntoViewIfNeeded();let y=await p.locator('#slide-next').evaluate(e=>e.getBoundingClientRect().y),sy=await p.evaluate(()=>scrollY);
for(let i=2;i<=20;i++){await p.locator('#slide-next').click();await p.waitForFunction(v=>document.getElementById('slide-select').value===String(v),i);assert(Math.abs(await p.locator('#slide-next').evaluate(e=>e.getBoundingClientRect().y)-y)<2);assert(await p.evaluate(()=>scrollY)===sy);}
assert((await p.locator('.slide-footer').innerText()).includes('6-1 PDF pp. 52–60'));assert((await p.locator('.speaker a').getAttribute('href')).endsWith('/pages/52'));
await p.locator('#slide-select').selectOption('17');await p.locator('#main').focus();await p.keyboard.press('ArrowRight');await p.waitForFunction(()=>document.getElementById('slide-select').value==='18');
await p.locator('#fullscreen').click();assert(await p.evaluate(()=>!!document.fullscreenElement));await p.locator('#slide-next').click();assert(await p.locator('#slide-select').inputValue()==='19');await p.evaluate(()=>document.exitFullscreen());
await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:out+'website-slides.png',fullPage:true});
checks.push('20 slides keep button/scroll positions on consecutive clicks; source refs/backlinks, keyboard and fullscreen');
await p.getByRole('link',{name:'完整筆記',exact:true}).click();await p.waitForSelector('#notes-body');assert(await p.locator('#notes-body section').count()===60);assert((await p.locator('#note-60 h2').innerText()).includes('6-1 PDF p. 60'));
await p.locator('#toggle-md').click();assert((await p.locator('#notes-body pre').innerText()).includes('PDF p. 60'));await p.locator('#toggle-md').click();
const event=p.waitForEvent('download');await p.locator('.download-bar a[download]').click();const dl=await event;assert(dl.suggestedFilename()==='data-structures-ch6-1-notes.md');assert(fs.readFileSync(await dl.path(),'utf8')===fs.readFileSync('website/downloads/data-structures-ch6-1-notes.md','utf8'));
await p.emulateMedia({media:'print'});await noOverflow('print');await p.emulateMedia({media:'screen'});checks.push('60 continuous notes sections, Markdown toggle, actual offline download bytes and print layout');
await p.getByRole('link',{name:'圖解整理',exact:true}).click();await p.waitForSelector('#traversal-next');
const exhaust=async selector=>{let count=0;while(!(await p.locator(selector).isDisabled())){assert(count++<30);await p.locator(selector).click();}};
for(const [kind,expected] of [['dfs','0 → 1 → 3 → 7 → 4 → 5 → 2 → 6'],['bfs','0 → 1 → 2 → 3 → 4 → 5 → 6 → 7']]){await p.locator('#graph-traversal').selectOption(kind);await exhaust('#traversal-next');assert((await p.locator('#traversal-output').innerText()).endsWith(expected));assert((await p.locator('#traversal-frontier').innerText()).endsWith('[]'));}
for(const kind of ['kruskal','prim','sollin']){await p.locator('#mst-method').selectOption(kind);await exhaust('#mst-next');assert((await p.locator('#mst-cost').innerText())==='已選 6 / 6 條邊，累計成本 99');}
for(let v=0;v<10;v++){await p.locator('#removed-vertex').selectOption(String(v));assert((await p.locator('#cut-result').innerText()).includes([1,3,5,7].includes(v)?`${v}是關節點`:`${v}不是關節點`));}
await p.locator('#removed-vertex').selectOption('');assert((await p.locator('#cut-result').innerText()).includes('剩餘 1 個連通分量'));
await p.locator('#graph-traversal').selectOption('dfs');await p.locator('#mst-method').selectOption('kruskal');await p.locator('#removed-vertex').selectOption('3');await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:out+'website-diagrams.png',fullPage:true});
checks.push('DFS/BFS final states, all three MST traces cost99, all ten deletion outcomes and reset behavior');
await p.getByRole('link',{name:'來源與文獻',exact:true}).click();await p.waitForSelector('.ref-card');assert(await p.locator('.ref-card').count()===7);
for(const [width,height] of [[1882,960],[1255,640],[390,844],[768,900]]){
 await p.setViewportSize({width,height});
 for(const mode of ['pages/51','slides/19','notes/','diagrams/','references/']){await go(mode);await noOverflow(`${width} ${mode}`);if(mode.startsWith('slides'))assert(await p.locator('.slide').evaluate(e=>e.scrollHeight<=e.clientHeight+1));}
 await go('pages/51');if(await p.locator('.mode-tabs').isVisible())await p.locator('#reading-focus-toggle').click();await p.waitForTimeout(150);
 if(width>=1000){const r=await p.locator('#pdf-page-51 img').evaluate(e=>{const r=e.getBoundingClientRect(),s=document.getElementById('reader-stream').getBoundingClientRect();return {h:r.height,available:s.height}});assert(r.h<=r.available+1,JSON.stringify(r));}
 if(width===1255)await p.screenshot({path:out+'website-short.png',fullPage:true});if(width===390){await p.screenshot({path:out+'website-mobile.png',fullPage:true});await go('diagrams/');await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:out+'website-diagrams-mobile.png',fullPage:true});}
}
checks.push('1882×960, 1255×640, 390×844, 768×900 all modes without page overflow; slides unclipped; source fits desktop height');
await p.setViewportSize({width:1440,height:900});
for(const [key,count] of [['linear-algebra/lecture-5',87],['linear-algebra/lecture-6',152],['assembly-language/chapter-8',51],['data-structures/chapter-5',82]]){await p.goto(base+'#/'+key+'/pages/18');await p.waitForSelector('#reader-stream');assert(await p.locator('.page-section').count()===count);await p.waitForFunction(()=>{const i=document.querySelector('#pdf-page-18 img');return i.complete&&i.naturalWidth>0});await p.goto(base+'#/'+key+'/diagrams/');assert(await p.locator('.diagram-card').count()>0);await p.goto(base+'#/'+key+'/slides/1');await p.waitForSelector('#slide-next');await p.locator('#slide-next').click();await p.waitForFunction(()=>document.getElementById('slide-select').value==='2');}
checks.push('all four previous units retain pages/assets/diagrams and slide switching');assert.deepStrictEqual(errors,[]);
fs.writeFileSync(out+'browser-results.json',JSON.stringify({date:'2026-11-10',checks,errors},null,2));console.log(JSON.stringify({checks,errors},null,2));
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
