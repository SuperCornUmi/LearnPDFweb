const {chromium}=require('C:/Users/miu99/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL}=require('url'),path=require('path'),fs=require('fs'),assert=require('assert');
(async()=>{const browser=await chromium.launch({headless:true,channel:'chrome',downloadsPath:path.resolve('work/src-20261202-ce2005-lecture-7/download-check')});try{
const p=await browser.newPage({viewport:{width:1882,height:960},acceptDownloads:true}),errors=[],checks=[];
p.on('pageerror',e=>errors.push(String(e)));p.on('requestfailed',r=>errors.push(r.url()+' '+r.failure()?.errorText));
const base=pathToFileURL(path.resolve('index.html')).href,unit='#/linear-algebra/lecture-7',out='work/src-20261202-ce2005-lecture-7/';
const go=async mode=>{await p.goto(base+unit+'/'+mode);await p.waitForTimeout(200);};
const expand=async()=>{if(await p.locator('#reading-focus-toggle').count()&&!(await p.locator('.mode-tabs').isVisible()))await p.locator('#reading-focus-toggle').click();};
const noOverflow=async tag=>assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'overflow '+tag);
const waitAt=async n=>p.waitForFunction(n=>{const s=document.getElementById('reader-stream'),t=document.getElementById('pdf-page-'+n);return document.getElementById('page-select').value===String(n)&&Math.abs(s.scrollTop-Math.min(t.offsetTop,s.scrollHeight-s.clientHeight))<3},n);
await p.goto(base);assert((await p.locator('.hero-stats').innerText()).includes('503'));assert(await p.locator('.course-card').count()===3);
await p.getByRole('link',{name:/線性代數/}).click();await p.waitForSelector('.chapter-row');assert(await p.locator('.chapter-row').count()===3);await p.screenshot({path:out+'website-course.png',fullPage:true});
await p.locator('.chapter-row[href*="lecture-7"]').click();await p.waitForSelector('#reader-stream');assert(await p.locator('.page-section').count()===32);assert(await p.locator('#page-select option').count()===32);
for(let i=1;i<=32;i++){
 await p.evaluate(v=>readerJump(v),i);await p.waitForFunction(v=>{const im=document.querySelector('#pdf-page-'+v+' img');return im.complete&&im.naturalWidth>0},i);
 assert((await p.locator('#pdf-page-'+i+' .panel-label').innerText()).includes(`PDF p. ${i}`));
 assert((await p.locator('#pdf-page-'+i+' .panel-label a').getAttribute('href'))===`raw/pdfs/CE2005_Lecture_7.pdf#page=${i}`);
}
assert((await p.locator('#pdf-page-1 img').getAttribute('src')).endsWith('cover.svg'));assert(await p.locator('#pdf-page-1 .supplement').count()===0);
checks.push('32 images loaded, source labels/page links correct; custom cover/optional supplements');
await p.evaluate(()=>readerJump(31));const before=await p.locator('#pdf-page-31').evaluate(e=>e.getBoundingClientRect().y-document.getElementById('reader-stream').getBoundingClientRect().y);
await p.locator('#reading-focus-toggle').click();assert(await p.locator('#page-select').inputValue()==='31');await p.locator('#reading-focus-toggle').click();
const after=await p.locator('#pdf-page-31').evaluate(e=>e.getBoundingClientRect().y-document.getElementById('reader-stream').getBoundingClientRect().y);assert(Math.abs(before-after)<3);
await p.reload();await p.waitForSelector('#reader-stream');assert(!(await p.locator('.mode-tabs').isVisible()));assert(await p.locator('#page-select').inputValue()==='31');
await p.evaluate(()=>readerJump(8));await p.screenshot({path:out+'website-reader.png',fullPage:true});
const scroll=await p.locator('#reader-stream').evaluate(e=>({s:e.scrollTop,w:scrollY}));await p.locator('#reader-stream').hover();await p.mouse.wheel(0,600);await p.waitForTimeout(250);assert(await p.locator('#reader-stream').evaluate(e=>e.scrollTop)>scroll.s);assert(await p.evaluate(()=>scrollY)===scroll.w);
await p.locator('#directory-toggle').click();await p.locator('#page-search').fill('正交');assert(await p.locator('[data-page]:visible').count()>0);await p.locator('#page-search').fill('unfindableZZZZ');assert(await p.locator('#search-empty').isVisible());await p.locator('#page-search').fill('');await p.locator('#directory-toggle').click();
for(const n of [4,14,23,30,32]){await p.locator('#page-select').selectOption(String(n));await waitAt(n);}
await p.locator('#reader-stream').focus();await p.keyboard.press('ArrowLeft');await waitAt(31);
await p.locator('#pdf-page-31 [data-zoom]').click();assert(await p.locator('#image-dialog').isVisible());assert((await p.locator('#zoom-caption').innerText()).startsWith('PDF p. 31'));await p.locator('#image-dialog .close').click();
checks.push('focus toggle preserves page/relative offset, reload preference, internal wheel isolation, search, page sync/jump, keyboard and zoom');
await expand();await p.getByRole('link',{name:'精簡簡報',exact:true}).click();await p.waitForSelector('#slide-select');assert(await p.locator('#slide-select option').count()===8);
await p.locator('#slide-next').scrollIntoViewIfNeeded();let y=await p.locator('#slide-next').evaluate(e=>e.getBoundingClientRect().y),sy=await p.evaluate(()=>scrollY);
for(let i=2;i<=8;i++){await p.locator('#slide-next').click();await p.waitForFunction(v=>document.getElementById('slide-select').value===String(v),i);assert(Math.abs(await p.locator('#slide-next').evaluate(e=>e.getBoundingClientRect().y)-y)<2);assert(await p.evaluate(()=>scrollY)===sy);}
assert((await p.locator('.slide-footer').innerText()).includes('PDF pp. 29–32'));assert((await p.locator('.speaker a').getAttribute('href')).endsWith('/pages/29'));
await p.locator('#slide-select').selectOption('4');await p.locator('#main').focus();await p.keyboard.press('ArrowRight');await p.waitForFunction(()=>document.getElementById('slide-select').value==='5');
await p.locator('#fullscreen').click();assert(await p.evaluate(()=>!!document.fullscreenElement));await p.locator('#slide-next').click();assert(await p.locator('#slide-select').inputValue()==='6');await p.evaluate(()=>document.exitFullscreen());
await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:out+'website-slides.png',fullPage:true});
checks.push('8 consecutive slide changes preserve scroll/button positions, references, keyboard and fullscreen');
await p.getByRole('link',{name:'完整筆記',exact:true}).click();await p.waitForSelector('#notes-body');assert(await p.locator('#notes-body section').count()===32);
await p.locator('#toggle-md').click();assert((await p.locator('#notes-body pre').innerText()).includes('PDF p. 32'));await p.locator('#toggle-md').click();
const event=p.waitForEvent('download');await p.locator('.download-bar a[download]').click();const dl=await event;assert(dl.suggestedFilename()==='lecture-7-notes.md');assert(fs.readFileSync(await dl.path(),'utf8')===fs.readFileSync('website/downloads/lecture-7-notes.md','utf8'));
await p.emulateMedia({media:'print'});await noOverflow('print');await p.emulateMedia({media:'screen'});checks.push('32 continuous notes, Markdown view, actual offline download bytes and print layout');
await p.getByRole('link',{name:'圖解整理',exact:true}).click();await p.locator('#orth-y').fill('-2');assert((await p.locator('#orth-result').innerText()).includes('(0.3, 0.1)'));checks.push('interactive projection recalculates the perpendicular foot');
await p.getByRole('link',{name:'來源與文獻',exact:true}).click();await p.waitForSelector('.ref-card');assert(await p.locator('.ref-card').count()===3);
for(const [width,height] of [[1882,960],[1255,640],[390,844],[768,900]]){
 await p.setViewportSize({width,height});
 for(const mode of ['pages/17','slides/7','notes/','diagrams/','references/']){await go(mode);await noOverflow(`${width} ${mode}`);if(mode.startsWith('slides'))assert(await p.locator('.slide').evaluate(e=>e.scrollHeight<=e.clientHeight+1));}
 await go('pages/17');if(await p.locator('.mode-tabs').isVisible())await p.locator('#reading-focus-toggle').click();await p.waitForTimeout(150);
 if(width>=1000){const r=await p.locator('#pdf-page-17 img').evaluate(e=>{const r=e.getBoundingClientRect(),s=document.getElementById('reader-stream').getBoundingClientRect();return {h:r.height,available:s.height}});assert(r.h<=r.available+1,JSON.stringify(r));}
 if(width===1255)await p.screenshot({path:out+'website-short.png',fullPage:true});if(width===390){await p.screenshot({path:out+'website-mobile.png',fullPage:true});await go('diagrams/');await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:out+'website-diagrams-mobile.png',fullPage:true});}
}
checks.push('1882×960, 1255×640, 390×844, 768×900: all modes no horizontal overflow, slides unclipped, desktop source fits height');
await p.setViewportSize({width:1440,height:900});
for(const [key,count] of [['linear-algebra/lecture-5',87],['linear-algebra/lecture-6',152],['assembly-language/chapter-8',51],['data-structures/chapter-5',82],['data-structures/chapter-6-1',60],['data-structures/chapter-6-2',39]]){await p.goto(base+'#/'+key+'/pages/18');await p.waitForSelector('#reader-stream');assert(await p.locator('.page-section').count()===count);await p.waitForFunction(()=>{const i=document.querySelector('#pdf-page-18 img');return i.complete&&i.naturalWidth>0});await p.goto(base+'#/'+key+'/diagrams/');assert(await p.locator('.diagram-card').count()>0);await p.goto(base+'#/'+key+'/slides/1');await p.waitForSelector('#slide-next');await p.locator('#slide-next').click();await p.waitForFunction(()=>document.getElementById('slide-select').value==='2');}
checks.push('all six previous units retain pages/assets/diagrams and slide switching');assert.deepStrictEqual(errors,[]);
fs.writeFileSync(out+'browser-results.json',JSON.stringify({date:'2026-12-02',checks,errors},null,2));console.log(JSON.stringify({checks,errors},null,2));
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
