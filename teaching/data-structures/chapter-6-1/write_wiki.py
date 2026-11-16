"""Initial evidence integration; don't rerun over later human edits."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[3];sid='src-20261110-ds-ch6-1';ext='web-20261110-graphs-verification'
def w(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding='utf-8')
def head(title,kind,ids,status='reviewed'):
 return f'---\ntitle: "{title}"\ntype: {kind}\ncreated: 2026-11-10\nupdated: 2026-11-10\nstatus: {status}\ntags: [資料結構, 圖]\nsource_ids: [{", ".join(ids)}]\n'
meta=json.loads((R/f'raw/metadata/{sid}.json').read_text(encoding='utf-8'))
w(f'wiki/sources/{sid}.md',head('資料結構第六章6-1：圖','source',[sid])+f'source_file: "raw/pdfs/CH6-1_2026.pdf"\nauthors: []\npublished: null\ncoverage: "PDF pp.1–60，全部已讀；無未讀PDF頁段"\nextraction: "pypdf分頁文字、60張影像及聯絡表；重要公式／圖／程式另放大"\n---\n\n'+'''# 資料結構第六章6-1：圖

[索引](../index.md) · [原PDF](../../raw/pdfs/CH6-1_2026.pdf) · [逐頁教材](../../notes/data-structures/chapter-6-1.md) · [課程主題](../topics/資料結構.md)

## 一句話摘要與背景

從圖的模型與表示進入DFS/BFS、連通可靠度及MST；課程投影片60頁，使用者指定為第六章6-1。PDF屬性Author=Gary，未逕認為原作者；發布／授課日未知，2026-11-10只是PDF建立日及本次匯入日。

SHA-256：`'''+meta['sha256']+'''`。

## 重點與證據

- 頂點／邊、簡單圖限制、路徑、連通與強連通、度數公式。（PDF pp.3–15）
- 矩陣、鄰接串列、連續索引、反向／十字鏈結、無向邊共用多重串列與加權欄。（PDF pp.16–31）
- DFS由0走0,1,3,7,4,5,2,6；BFS走0,1,2,3,4,5,6,7；visited避免重訪。（PDF pp.32–40）
- 外迴圈啟動搜尋可列出無向連通分量；發現邊構成生成樹。（PDF pp.41–44）
- 關節點例為1,3,5,7；block共享關節點，可由DFS回邊理解。（PDF pp.45–51）
- Kruskal、Prim、Sollin選擇規則不同，原七點圖的同一組六邊可得成本99；成本99是代理逐步相加驗算，不是原頁直接印出的答案。（PDF pp.52–60）

## 方法與適用條件

用分頁原文核對定義，以原圖還原邊集合與鄰接順序，再追蹤visited、佇列、發現邊與權重合計。n=頂點數，e=原邊數；無向串列儲存2e個鄰接紀錄。原頁C片段與補齊依賴的測試版分開；MST偽碼仍是演算法敘述。

## 原文勘誤與釐清

- p.2 Death First應為Depth First。目錄的最短路徑、拓樸排序等在本份沒有內文，未冒充已教授。
- p.14握手公式承接無向圖；有向Σin=Σout=e。p.20的1/2不改大O階，連通性須搜尋，不是掃非零格即可。
- p.23紅色數字是鄰接段所屬頂點標記，不是替換白色鄰居值。p.24尾界n+2e+1限原無向格式。
- pp.22、30的typedef結構未提供別名，補齊版使用明確struct宣告。p.39佇列依賴來自未附第四章。
- pp.36、40的O(e)是邊掃描或連通情境簡寫；通用全圖時間O(n+e)。p.41一次呼叫僅得一個可達部分，有向時不直接得SCC。
- p.46至少兩分量的定義承接原圖連通；一般以刪點後分量數增加判斷。
- pp.47–48把橋列二點block，與至少三點的雙連通慣例須區分。
- p.50右圖4–5可見淡線，原邊集合及p.51均不含此邊；教材不據此新增邊。數字0..9為DFS發現序號。p.51 low公式與根例外是代理教學展開，另有外部查證。
- p.60相反端點順序代表同一無向邊；每輪選邊須去重合併，等權需一致破同分或判環。

## 整合與進度

連到[圖的表示與連通](../concepts/圖的表示與連通.md)、[DFS與BFS](../concepts/圖的DFS與BFS.md)、[關節點與雙連通](../concepts/關節點與雙連通.md)、[三種MST比較](../comparisons/三種最小生成樹演算法.md)。前章[樹](src-20261110-ds-ch5-1.md)提供走訪與n−1邊的先備；外部證據見[有限查證](web-20261110-graphs-verification.md)。

60頁已全部讀取，重要圖與程式另放大。Poppler提示Symbol/ArialUnicode替代，公式與權重已回查影像。未提供的後續課程、第四章佇列原實作與影片不列為已讀。完整交付與驗證範圍見[交付紀錄](../../teaching/data-structures/chapter-6-1/delivery.md)。
''')
body='''# 圖論教材的外部有限查證

[索引](../index.md) · [6-1來源](src-20261110-ds-ch6-1.md)

查閱日2026-11-10。只採下列已讀部分，不視為完整課程匯入；原PDF沒有傳送外部服務。

| 官方來源 | 實際範圍 | 採用用途 |
|---|---|---|
| [MIT 6.006 Lecture13 typed notes](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/1208e162775f6f5cedfbb9f2b694ede0_MIT6_006F11_lec13.pdf) | PDF pp.3–6的表示、BFS與分析；不採魔術方塊或其他頁內容 | 核對鄰接串列、只走可達集合與全圖O(n+e)的區別 |
| [CMU Lecture11](https://www.cs.cmu.edu/afs/cs/academic/class/15451-s14/www/LectureNotes/lecture11.pdf) | Victor Adamchik，2014-02-07；PDF p.1及pp.4–5的走訪、low、根例外 | 補清本地pp.50–51沒有寫出的判準；外部圖例未移用 |
| [IARCS Articulation points](https://www.iarcs.org.in/inoi/online-study-material/topics/articulation-points.php) | root與non-root文字說明及low判準；查看偽碼但未採用 | 交叉核對CMU判準；網頁偽碼變數與註解有疑點，非可執行依據 |
| [UT Austin Chapter8](https://users.ece.utexas.edu/~garg/publicCompanion/chapter8.html) | Vijay K. Garg；Setting、cut property與古典Kruskal/Prim/Borůvka段落 | 核對MST前提、候選跨邊及森林合併；未採LLP、原碼或cycle property的無條件重述 |
| [Northeastern Lecture32](https://course.khoury.northeastern.edu/cs2510sp21/lecture32.html) | 導言名稱關係、32.2 Prim候選跨邊段落 | 核對Sollin/Borůvka名稱及Prim可由任一頂點出發；未採Java實作 |

## 採用的有限結論

MIT確認按鄰接表示探索可達頂點、以標記防重複，若還要涵蓋未達頂點的處理，應保留頂點項。本教材仍依本地原圖與原碼自行追蹤，不搬用外部例題。

CMU與IARCS的文字判準一致：非根看孩子子樹是否能繞到嚴格祖先；根看DFS孩子數。教材low以dfn初始化、無向父邊不算回邊，並用本地十點圖及刪點搜尋交叉驗算。IARCS原碼沒有直接複製。

UT與Northeastern支持依候選範圍區分MST方法；本地成本99與選邊次序由原九邊數據重算。Sollin也稱Borůvka。外部教材權重慣例或起點不相同，不拿其輸出取代本地圖。

## 未採用與限制

Princeton搜尋結果有相關項目，但實際頁面回403，未當成已讀來源。CMU的PDF截圖工具取用失敗，公式以可擷取正文交叉查核；本地公式與圖另外視覺核對。MIT只查指定段落，未觀看影片。上述資料不是本地缺少章節的替代匯入。
'''
w(f'wiki/sources/{ext}.md',head('圖論教材外部有限查證','source',[ext],'partial')+'source_file: "raw/web/graphs-verification-20261110.md"\nauthors: []\npublished: null\ncoverage: "五個官方來源指定段落；不含完整影片與課程"\nextraction: "網頁正文及兩份公開PDF指定頁文字"\n---\n\n'+body)
w('raw/web/graphs-verification-20261110.md',body.replace('(../index.md)','(../../wiki/index.md)').replace('(src-20261110-ds-ch6-1.md)','(../../wiki/sources/src-20261110-ds-ch6-1.md)'))
w('wiki/concepts/圖的表示與連通.md',head('圖的表示與連通','concept',[sid,ext])+'''---

# 圖的表示與連通

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [走訪](圖的DFS與BFS.md)

圖由頂點與邊組成；本地採非空頂點集、無自環無重邊模型。無向邊無序，有向邊有尾與頭。無向連通分量是極大連通子圖；有向SCC必須互相可達。G3的0↔1、1→2得到{0,1}及{2}。來源：[6-1](../sources/src-20261110-ds-ch6-1.md)，PDF pp.3–15。

| 表示 | 儲存與操作 | 注意 |
|---|---|---|
| 矩陣 | n²格，直接查邊；列和出度、欄和入度 | 無向對稱，掃描非零不能代替連通搜尋 |
| 鄰接串列 | 每點一列，無向2e筆，有向e筆 | 順序影響DFS/BFS輸出，不影響邊集合 |
| 連續陣列 | 起點表定位各段 | 本地無向尾界n+2e+1；更新有搬移成本 |
| 反向／十字鏈結 | 支援入邊與出邊 | 每一種next的語意分清 |
| 多重串列 | 無向邊一物件、兩端各一條串接鏈 | 先看目前頂點是vertex1還是vertex2 |

來源：同PDF pp.16–31。代理展開：n=8,e=7時起點9、尾界23，頂點0段為[9,11)，鄰居1、2；有向同格式尾界n+e+1。加權圖需另定無邊與合法0權的區別。

樹是連通無環圖，接到[樹的表示與走訪](樹的表示與走訪.md)；從圖取得生成樹見[DFS與BFS](圖的DFS與BFS.md)。圖論度數包含所有相接邊，與樹的孩子數不可直接互換。
''')
w('wiki/concepts/圖的DFS與BFS.md',head('圖的DFS與BFS','concept',[sid,ext])+'''---

# 圖的DFS與BFS

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [圖表示](圖的表示與連通.md) · [樹走訪](樹的表示與走訪.md)

DFS先標記當前點再遞迴未訪鄰居，依呼叫堆疊回溯；BFS以FIFO保存待展開點，發現時就標記。原八點圖在指定鄰接順序下，DFS為0,1,3,7,4,5,2,6，BFS為0,1,2,3,4,5,6,7。來源：[6-1](../sources/src-20261110-ds-ch6-1.md)，PDF pp.32–40。

每點最多展開一次、每個鄰接紀錄最多掃一次，串列通用O(n+e)，矩陣全圖O(n²)。原O(e)僅邊掃描或連通情境簡寫；[外部查證](../sources/web-20261110-graphs-verification.md)另核對此條件。空間visited與最壞堆疊／佇列O(n)。

無向圖每次從未訪點重啟搜尋，取得下一連通分量；有向圖如此處理不會自動分解SCC。每個非起點的首次發現邊形成生成樹，跨多分量則形成森林。來源：同PDF pp.41–44。

代理追蹤：BFS隊列[0]→[1,2]→[2,3,4]→[3,4,5,6]→[4,5,6,7]；7由3發現，4/5/6不再重複入隊。BFS保持無權最少邊數距離，不能當任意權重最短路徑法。
''')
w('wiki/concepts/關節點與雙連通.md',head('關節點與雙連通','concept',[sid,ext])+'''---

# 關節點與雙連通

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [DFS與BFS](圖的DFS與BFS.md)

關節點是刪除該點及相接邊後使分量數增加的頂點；本地「至少兩分量」定義承接原圖連通。雙連通分量為極大且無關節點的連通子圖，原文也把橋當二點block。來源：[6-1](../sources/src-20261110-ds-ch6-1.md)，PDF pp.45–49。

本地十點圖關節點1,3,5,7；六個block為{0,1}、四邊環{1,2,3,4}、{3,5}、三角形{5,6,7}、{7,8}、{7,9}。block可共享關節點，各邊只屬一塊；普通連通分量則連頂點也不重疊。

## 補清DFS圖的推理（代理教學展開）

由3出發，dfn依3,4,2,1,0,5,6,7,9,8編0..9；回邊1–3與7–5。low[v]含自身dfn、回邊目標dfn與孩子low的最小值；無向父邊不當回邊。

非根u若有孩子v的low[v]≥dfn[u]，刪u會把該子樹與u的祖先隔開；根須至少兩個DFS孩子。原PDF pp.50–51只有圖，判準另由[CMU PDF pp.4–5及IARCS文字查證](../sources/web-20261110-graphs-verification.md)補清，未複製其偽碼。

此例low[1]=low[2]=low[4]=0，low[0]=4；low[5]=low[6]=low[7]=5，low[9]=8、low[8]=9。據此得到1,3,5,7，與逐點刪除後搜尋相同。完整演算法是教學模型，非聲稱原PDF附有程式。
''')
w('wiki/comparisons/三種最小生成樹演算法.md',head('三種最小生成樹演算法','comparison',[sid,ext])+'''---

# 三種最小生成樹演算法

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [Heap與BST](Heap與BST及選擇樹.md)

MST最小化連通加權無向圖之生成樹的邊權總和。原圖七點九邊，六邊結果成本99；最短路徑則是另一個目標。來源：[6-1](../sources/src-20261110-ds-ch6-1.md)，PDF pp.52–60。

| 方法 | 候選與不變量 | 原圖追蹤 |
|---|---|---|
| Kruskal | 全圖按成本排序，異分量才收，維持森林 | 取10,12,14,16，跳18，取22，跳24，取25 |
| Prim | 一棵樹由起點擴張，只取最輕跨邊 | 從0：10,25,22,12,16,14 |
| Sollin／Borůvka | 每個目前分量各挑最輕外出邊，去重合併 | 首輪{0,5}/{1,6}/{2,3,4}，次輪新增25、16 |

成本99=10+12+14+16+22+25為代理驗算；DFS/BFS生成樹不自帶加權最優性。來源原邊：0–5(10)、2–3(12)、1–6(14)、1–2(16)、3–6(18)、3–4(22)、4–6(24)、4–5(25)、0–1(28)。

若圖不連通，單一生成樹不存在，須另談生成森林。等權不必有唯一MST，Sollin每輪可用全序破同分並判環；兩個分量選中同一無向邊只收一次。名稱及跨割條件由[官方有限查證](../sources/web-20261110-graphs-verification.md)交叉確認，成本與過程依本地圖重做。

實作關係：Prim可利用第五章heap取低成本候選；Kruskal的union-find不是BST搜尋，不能只見「樹」便混作同一資料結構。
''')
# Integrate into the existing cumulative pages without replacing their content.
p=R/'wiki/topics/資料結構.md';t=p.read_text(encoding='utf-8').replace('由樹到搜尋與合併','由樹到圖與最佳化').replace('web-20261110-trees-verification]','web-20261110-trees-verification, src-20261110-ds-ch6-1, web-20261110-graphs-verification]')
if '## 第六章6-1' not in t:t+='''

## 第六章6-1：圖的表示、走訪與最小生成樹

[6-1來源](../sources/src-20261110-ds-ch6-1.md)完整60頁，涵蓋圖與表示（pp.3–31）、DFS/BFS（pp.32–41）、生成樹／關節點／雙連通（pp.42–51）與MST（pp.52–60）。[網站](../../index.html#/data-structures/chapter-6-1/pages/1) · [逐頁notes](../../notes/data-structures/chapter-6-1.md)。

- [圖的表示與連通](../concepts/圖的表示與連通.md)：矩陣、串列與共享邊。
- [圖的DFS與BFS](../concepts/圖的DFS與BFS.md)：visited與容器、分量及發現樹。
- [關節點與雙連通](../concepts/關節點與雙連通.md)：單點故障、block與low的條件。
- [三種MST方法](../comparisons/三種最小生成樹演算法.md)：候選範圍、原圖成本99及限制。

前章heap可支援Prim候選選取，前章樹走訪延伸為帶visited的圖走訪。6-1目錄的最短路徑、拓樸排序等尚無完整內文；原第四章佇列依賴未提供。外部來源只採[實際已讀段落](../sources/web-20261110-graphs-verification.md)。
'''
p.write_text(t,encoding='utf-8')
p=R/'wiki/concepts/樹的表示與走訪.md';t=p.read_text(encoding='utf-8')
if '## 圖走訪的延伸' not in t:t+='\n\n## 圖走訪的延伸\n\n[第六章圖的DFS與BFS](圖的DFS與BFS.md)保留堆疊／佇列的順序差別，但一般圖有環與共享鄰居，須以visited防重訪。證據：[6-1](../sources/src-20261110-ds-ch6-1.md)，PDF pp.32–41。\n'
p.write_text(t,encoding='utf-8')
p=R/'wiki/comparisons/Heap與BST及選擇樹.md';t=p.read_text(encoding='utf-8')
if '三種最小生成樹演算法' not in t:t+='\n\n## 後續應用\n\n[第六章MST](三種最小生成樹演算法.md)的Prim可用優先佇列管理跨邊；Kruskal需追蹤分量，不把union-find誤認為BST。原講義只給選邊規則，具體容器是實作選擇。\n'
p.write_text(t,encoding='utf-8')
print('Integrated graph evidence into Wiki')
