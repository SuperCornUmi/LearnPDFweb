from pathlib import Path
R=Path(__file__).resolve().parents[3]
def modify(p,fn):
 q=R/p;t=q.read_text(encoding='utf-8');u=fn(t)
 if u!=t:q.write_text(u,encoding='utf-8',newline='\n')
def script(t):
 src='<script src="website/path-diagrams.js" defer></script><script src="website/lessons/data-structures-ch6-2.js" defer></script>'
 return t if 'website/lessons/data-structures-ch6-2.js' in t else t.replace('<script src="website/app.js" defer>',src+'<script src="website/app.js" defer>')
modify('index.html',script)
modify('website/app.js',lambda t:t if "M.diagrams==='graph-paths'" in t else t.replace("function diagramsView(){if(M.diagrams==='graphs')", "function diagramsView(){if(M.diagrams==='graph-paths')graphPathsDiagramsView();else if(M.diagrams==='graphs')"))
entry='''

## 資料結構第六章（6-2）

- [6-2來源](sources/src-20261125-ds-ch6-2.md)：39頁完整核對，含Dijkstra、Floyd、AOV拓樸排序與AOE關鍵路徑，保留原稿分歧。
- [外部有限查證](sources/web-20261125-graph-paths-verification.md)：Cornell、Stanford、Gordon指定段落，未完整匯入。
- [最短路徑與鬆弛](concepts/最短路徑與鬆弛.md)：dist/found、非負條件、中繼點與負環。
- [拓樸排序與活動網路](concepts/拓樸排序與活動網路.md)：零入度、計數器、前推max／後推min與浮時。
- [MST、最短路徑與關鍵路徑比較](comparisons/MST與最短路徑及關鍵路徑.md)：比較不同最佳化目標。
- [縮短關鍵活動是否一定縮短工期？](questions/縮短關鍵活動是否一定縮短工期.md)：兩條18關鍵路的反例與條件。
- [39頁逐頁教材](../notes/data-structures/chapter-6-2.md) · [16張簡報](../presentations/data-structures/chapter-6-2/slides.md) · [逐張講稿](../presentations/data-structures/chapter-6-2/speaker-notes.md) · [圖解](../presentations/data-structures/chapter-6-2/diagrams.md)。
- [網站第六章6-2](../index.html#/data-structures/chapter-6-2/pages/1) · [交付與驗收](../teaching/data-structures/chapter-6-2/delivery.md)。
'''
modify('wiki/index.md',lambda t:t if '## 資料結構第六章（6-2）' in t else t+entry)
topic='''

## 第六章6-2：最短路徑、拓樸排序與關鍵路徑

[6-2來源](../sources/src-20261125-ds-ch6-2.md)的39頁已補足先前6-1目錄所列的最短路徑、AOV與AOE：pp.1–14距離、pp.15–23拓樸、pp.24–39工期。遞移閉包仍未提供獨立完整程式。[網站](../../index.html#/data-structures/chapter-6-2/pages/1) · [逐頁notes](../../notes/data-structures/chapter-6-2.md)。

- [最短路徑與鬆弛](../concepts/最短路徑與鬆弛.md)：非負定案、Floyd階段與負環。
- [拓樸排序與活動網路](../concepts/拓樸排序與活動網路.md)：零入度及前推／後推。
- [三類路徑目標比較](../comparisons/MST與最短路徑及關鍵路徑.md)：串連6-1 MST與本份最短／關鍵路。
- [多條關鍵路的縮工期問答](../questions/縮短關鍵活動是否一定縮短工期.md)：原九點圖兩路長18。

原六點圖4→3與矩陣4→2的30邊分歧、Floyd中間表與count覆寫均明列於來源頁。外部只採[指定已讀段落](../sources/web-20261125-graph-paths-verification.md)，數值與程式驗算另記交付紀錄。
'''
def topicupdate(t):
 if '## 第六章6-2：' in t:return t
 return t.replace('updated: 2026-11-10','updated: 2026-11-25').replace('web-20261110-graphs-verification]','web-20261110-graphs-verification, src-20261125-ds-ch6-2, web-20261125-graph-paths-verification]').replace('6-1目錄的最短路徑、拓樸排序等尚無完整內文；','6-1本份未含最短路徑／拓樸內文，後續已由6-2補入（見下節）；')+topic
modify('wiki/topics/資料結構.md',topicupdate)
overview='''

## 資料結構第六章6-2新增範圍

[6-2](sources/src-20261125-ds-ch6-2.md)新增39頁完整翻譯講解、16張簡報及講稿、Dijkstra/Floyd/拓樸/AOE互動追蹤。來源0距離[0,45,10,25,45,∞]（PDF pp.2–8，代理重算）；Floyd三點終態[0,4,6]／[5,0,2]／[3,7,0]（pp.13–14，原final表僅中間階段）；AOE兩關鍵路工期18，零浮時a0,a3,a6,a7,a9,a10（pp.25–39）。

已補入先前最短路徑與活動排程缺口；遞移閉包的獨立完整教材、第四章原依賴仍未提供。原矩陣與圖的30邊分歧保留兩版，外部來源僅有限查證，不猜教師原意。[比較](comparisons/MST與最短路徑及關鍵路徑.md)避免混淆MST、距離最小與最長依賴鏈。
'''
def over(t):
 if '## 資料結構第六章6-2新增範圍' in t:return t
 return t.replace('updated: 2026-11-10','updated: 2026-11-25').replace('web-20261110-graphs-verification]','web-20261110-graphs-verification, src-20261125-ds-ch6-2, web-20261125-graph-paths-verification]').replace('目前已匯入 6 份 PDF，共 432 頁','目前已匯入 7 份 PDF，共 471 頁').replace('第五章／第六章6-1','第五章／第六章6-1及6-2').replace('原第四章佇列及6-2後續內容仍未匯入。','原第四章佇列仍未匯入；6-2現已另行補入，見下節。')+overview
modify('wiki/overview.md',over)
for p in ['wiki/concepts/圖的DFS與BFS.md','wiki/comparisons/三種最小生成樹演算法.md']:
 modify(p,lambda t:t if '6-2後續整合' in t else t+'\n\n## 6-2後續整合\n\n[最短路徑與鬆弛](../concepts/最短路徑與鬆弛.md)與[活動網路](../concepts/拓樸排序與活動網路.md)已加入後續教材；[目標比較](../comparisons/MST與最短路徑及關鍵路徑.md)區分本頁演算法與加權距離、專案最長依賴。原始證據另見[6-2](../sources/src-20261125-ds-ch6-2.md)，PDF pp.1–39。\n')
modify('wiki/sources/src-20261110-ds-ch6-1.md',lambda t:t if '2026-11-25後續' in t else t+'\n\n## 2026-11-25後續\n\n原本缺少的最短路徑／拓樸／AOE內容現已另從[6-2](src-20261125-ds-ch6-2.md)匯入；本頁60頁的來源範圍不變，遞移閉包完整教材仍未提供。\n')
modify('wiki/comparisons/MST與最短路徑及關鍵路徑.md',lambda t:t.replace('source_ids: [src-20261125-ds-ch6-2,','source_ids: [src-20261110-ds-ch6-1, src-20261125-ds-ch6-2,'))
print('Integrated chapter 6-2 without changing shared reader layout')
