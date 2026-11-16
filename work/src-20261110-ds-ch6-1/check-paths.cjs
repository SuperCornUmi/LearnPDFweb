const http=require('http'),fs=require('fs'),path=require('path'),assert=require('assert');
const {chromium}=require('C:/Users/miu99/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=process.cwd(),prefix='/sample-repo/';
const server=http.createServer((req,res)=>{let name;try{name=decodeURIComponent(new URL(req.url,'http://localhost').pathname)}catch{res.writeHead(400).end();return}if(!name.startsWith(prefix)){res.writeHead(404).end();return}const target=path.resolve(root,name.slice(prefix.length)||'index.html');if(!target.startsWith(root+path.sep)){res.writeHead(403).end();return}fs.readFile(target,(e,data)=>{if(e){res.writeHead(404).end();return}const mime={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.svg':'image/svg+xml','.webp':'image/webp','.md':'text/plain; charset=utf-8','.pdf':'application/pdf'};res.writeHead(200,{'Content-Type':mime[path.extname(target)]||'application/octet-stream'});res.end(data)})});
(async()=>{await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await chromium.launch({headless:true,channel:'chrome'});try{
 const p=await browser.newPage({viewport:{width:1440,height:900}}),errors=[];p.on('pageerror',e=>errors.push(String(e)));
 const base=`http://127.0.0.1:${server.address().port}${prefix}index.html`;
 await p.goto(base+'#/data-structures/chapter-6-1/pages/1');await p.waitForSelector('#reader-stream');
 const local=await p.evaluate(async()=>{const d=window.LESSONS['data-structures/chapter-6-1'],m=d.meta,urls=[...document.querySelectorAll('script[src],link[rel=stylesheet]')].map(x=>x.getAttribute('src')||x.getAttribute('href'));urls.push(m.pdf,m.sourceWiki,m.downloads+'-notes.md',m.downloads+'-slides.md',m.downloads+'-speaker-notes.md',...d.pages.map(p=>m.assetBase+(p.cover?'cover-'+p.page+'.svg':String(p.page).padStart(3,'0')+'.webp')));return Promise.all([...new Set(urls)].map(async u=>({url:u,status:(await fetch(u)).status})));});
 assert(local.every(x=>x.status===200),JSON.stringify(local.filter(x=>x.status!==200)));assert(await p.locator('.page-section').count()===60);
 await p.screenshot({path:'work/src-20261110-ds-ch6-1/website-cover.png',fullPage:true});
 await p.locator('#reading-focus-toggle').click();await p.getByRole('link',{name:'精簡簡報',exact:true}).click();
 const downloads=[];for(const suffix of ['slides','speaker-notes']){const a=p.locator(`a[download][href$="-${suffix}.md"]`),event=p.waitForEvent('download');await a.click();const dl=await event;assert(dl.suggestedFilename()===`data-structures-ch6-1-${suffix}.md`);assert(fs.readFileSync(await dl.path(),'utf8')===fs.readFileSync(`website/downloads/data-structures-ch6-1-${suffix}.md`,'utf8'));downloads.push(dl.suggestedFilename());}
 await p.goto(base+'#/data-structures/chapter-6-1/diagrams/');await p.waitForSelector('#mst-next');assert((await p.locator('#cut-result').innerText()).includes('剩餘 2 個連通分量'));
 assert.deepStrictEqual(errors,[]);const result={mount:prefix,local_resources:local.length,all_status_200:true,downloads,download_bytes_match:true,errors};fs.writeFileSync('work/src-20261110-ds-ch6-1/path-results.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result));
 }finally{await browser.close();await new Promise(r=>server.close(r))}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});
