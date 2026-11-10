"""One-time additive integration, with exact matches for shared-reader edits."""
from pathlib import Path
R=Path(__file__).resolve().parents[3]
p=R/'website/app.js';t=p.read_text(encoding='utf-8')
def change(old,new):
 global t
 if new in t:return
 assert old in t,old[:100]
 t=t.replace(old,new)
change("const original=n=>M.pdf+'#page='+n;","const original=n=>{const p=D.pages[n-1];return (p.sourcePdf||M.pdf)+'#page='+(p.sourcePage||n);};\nconst sourceLabel=p=>p.sourceLabel||`PDF p. ${p.page}`;")
change("M.assetBase+(n===1?'cover.svg':String(n).padStart(3,'0')+'.webp')","M.assetBase+(D.pages[n-1]?.cover?'cover-'+n+'.svg':n===1?'cover.svg':String(n).padStart(3,'0')+'.webp')")
change("const n=p.page,cover=n===1;","const n=p.page,cover=p.cover||n===1;")
change("${c.course==='assembly-language'?assemblyArt:art}","${c.course==='data-structures'?treeArt:c.course==='assembly-language'?assemblyArt:art}")
change("m.number===5?store.get('l5-page',1):1","m.course==='linear-algebra'&&m.number===5?store.get('l5-page',1):1")
change("PDF PAGE ${String(n).padStart(2,'0')}","${p.sourceLabel?esc(p.sourceLabel):'PDF PAGE '+String(n).padStart(2,'0')}")
change("· PDF p. ${n}${p.printedPage", "· ${esc(sourceLabel(p))}${p.printedPage")
change("cover&&M.course!=='assembly-language'","cover&&!M.sources&&M.course!=='assembly-language'")
change("自製封面，保留原 PDF 第 1 頁的對應位置。","自製封面，保留原檔封面的對應位置。")
change("${q.page}. ${q.page===1?'學習封面':esc(q.title)}","${q.page}. ${q.sourceLabel?esc(q.sourceLabel)+' · ':''}${q.cover||q.page===1?'學習封面':esc(q.title)}")
change("${q.page===1?'學習封面':esc(q.title)}</a>","${q.sourceLabel?esc(q.sourceLabel)+' · ':''}${q.cover||q.page===1?'學習封面':esc(q.title)}</a>")
change("PDF <b id=\"current-page\">","${M.sources?'閱讀頁':'PDF'} <b id=\"current-page\">")
change("PDF p. ${p.page}｜${esc(p.title)}","${esc(sourceLabel(p))}｜${esc(p.title)}")
change("原講義 PDF pp. ${esc(s.refs)}","${s.sourceRefs?esc(s.sourceRefs):'原講義 PDF pp. '+esc(s.refs)}")
change("parseInt(s.refs)","s.pageStart||parseInt(s.refs)")
change("function diagramsView(){if(M.diagrams==='assembly')","function diagramsView(){if(M.diagrams==='trees')treeDiagramsView();else if(M.diagrams==='assembly')")
p.write_text(t,encoding='utf-8')
p=R/'index.html';t=p.read_text(encoding='utf-8');script='<script src="website/lessons/data-structures-ch5.js" defer></script><script src="website/tree-diagrams.js" defer></script>'
if script not in t:t=t.replace('<script src="website/app.js" defer>',script+'<script src="website/app.js" defer>')
p.write_text(t,encoding='utf-8')
