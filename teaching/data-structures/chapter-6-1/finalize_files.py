"""Initial additive navigation/documentation updates."""
from pathlib import Path
R=Path(__file__).resolve().parents[3]
p=R/'wiki/index.md';t=p.read_text(encoding='utf-8')
if '## 資料結構第六章（6-1）' not in t:t+='''

## 資料結構第六章（6-1）

- [6-1來源](sources/src-20261110-ds-ch6-1.md)：60頁完整閱讀，從圖表示到Sollin最小生成樹。
- [外部有限查證](sources/web-20261110-graphs-verification.md)：MIT、CMU、IARCS及大學MST教材指定段落。
- [圖的表示與連通](concepts/圖的表示與連通.md)：矩陣、串列、連續索引與共用邊。
- [圖的DFS與BFS](concepts/圖的DFS與BFS.md)：visited、佇列／遞迴路徑、分量及發現樹。
- [關節點與雙連通](concepts/關節點與雙連通.md)：刪點、block、dfn/low與根例外。
- [三種最小生成樹演算法](comparisons/三種最小生成樹演算法.md)：原圖三法成本99的逐步比較與條件。
- [60頁逐頁教材](../notes/data-structures/chapter-6-1.md) · [20張簡報](../presentations/data-structures/chapter-6-1/slides.md) · [逐張講稿](../presentations/data-structures/chapter-6-1/speaker-notes.md) · [圖解](../presentations/data-structures/chapter-6-1/diagrams.md)。
- [網站第六章6-1](../index.html#/data-structures/chapter-6-1/pages/1) · [交付與驗收](../teaching/data-structures/chapter-6-1/delivery.md)。
'''
p.write_text(t,encoding='utf-8')
p=R/'wiki/overview.md';t=p.read_text(encoding='utf-8').replace('目前已匯入 5 份 PDF，共 372 頁','目前已匯入 6 份 PDF，共 432 頁').replace('web-20261110-trees-verification]','web-20261110-trees-verification, src-20261110-ds-ch6-1, web-20261110-graphs-verification]')
t=t.replace('網站已加入線性代數 Lecture 5、6 與組合語言第八章','網站已加入線性代數 Lecture 5、6、組合語言第八章及資料結構第五章／第六章6-1')
if '## 資料結構第六章6-1新增範圍' not in t:t+='''

## 資料結構第六章6-1新增範圍

[6-1](sources/src-20261110-ds-ch6-1.md)完整60頁、20張簡報及講稿，新增圖的表示、DFS/BFS、生成樹、關節點／雙連通與MST。逐頁內文及程式先後依實體頁序保留；目錄以外尚無最短路徑／拓樸排序教材，不列為已完成。

主要結論：圖走訪須以visited防重訪，連通分量需外迴圈（同來源PDF pp.32–41）；雙連通block可共享關節點（pp.45–51）；Kruskal、Prim、Sollin候選範圍不同，原圖六邊成本經代理驗算同為99（pp.52–60）。

已驗證模型與補齊型別／佇列的C整合測試，並保留原片段缺依賴的限制；外部來源僅採指定已讀範圍。原第四章佇列及6-2後續內容仍未匯入。
'''
p.write_text(t,encoding='utf-8')
for file,link in [('README.md','teaching/data-structures/chapter-6-1/README.md'),('website/README.md','../teaching/data-structures/chapter-6-1/README.md')]:
 p=R/file;t=p.read_text(encoding='utf-8')
 if '## 資料結構第六章（6-1）' not in t:t+=f'\n\n## 資料結構第六章（6-1）\n\n新增圖論單元：60頁、20張簡報及講稿，含DFS/BFS、刪點與三種MST互動。來源、重建及驗收見[單元說明]({link})。第五章保留可用。\n'
 p.write_text(t,encoding='utf-8')
diagram='''# 資料結構第六章（6-1）｜圖解與追蹤

[網站互動](../../../index.html#/data-structures/chapter-6-1/diagrams/) · [逐頁教材](../../../notes/data-structures/chapter-6-1.md)

## 同一張圖，兩種走訪

原鄰接串列：0:[1,2]；1:[0,3,4]；2:[0,5,6]；3:[1,7]；4:[1,7]；5:[2,7]；6:[2,7]；7:[3,4,5,6]。

DFS：0→1→3→7→4→5→2→6。BFS：0→1→2→3→4→5→6→7。網站按步顯示發現邊、已訪集合及呼叫路徑／待處理隊列；順序依原PDF pp.33–40，代理把狀態拆成可檢查步驟。

## 刪點與分量

依PDF pp.45–48重繪十點圖，選擇刪點時同步移除其相接邊、重算剩餘無向分量。刪3兩塊，刪2一塊；所有關節點為1、3、5、7。被刪點的×只作定位，不算殘存頂點。

## dfn/low對照

依PDF pp.50–51的dfs(3)順序3,4,2,1,0,5,6,7,9,8，產生dfn與low表。low的完整定義及根例外是[代理教學展開](../../../wiki/concepts/關節點與雙連通.md)，不是原PDF附有的演算法。

## 三種MST逐步重播

原PDF pp.55–60的九邊權重：0–5(10)、2–3(12)、1–6(14)、1–2(16)、3–6(18)、3–4(22)、4–6(24)、4–5(25)、0–1(28)。

| 方法 | 步驟 | 結果 |
|---|---|---|
| Kruskal | 取10,12,14,16；跳18；取22；跳24；取25 | 六邊99 |
| Prim從0 | 10,25,22,12,16,14 | 六邊99 |
| Sollin | 首輪三分量；次輪加25、16，重複選邊只收一次 | 六邊99 |

99為代理驗算；各方法的樹形／成本同步顯示。沒有將BFS最少邊數樹誤稱MST。三法對照見[Wiki比較](../../../wiki/comparisons/三種最小生成樹演算法.md)。
'''
p=R/'presentations/data-structures/chapter-6-1/diagrams.md';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(diagram,encoding='utf-8')
