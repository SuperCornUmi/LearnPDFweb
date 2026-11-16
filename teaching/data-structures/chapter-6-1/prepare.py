"""Initial config and deck; maintenance edits config.json and slides.json directly."""
from pathlib import Path
import json
U=Path(__file__).resolve().parent
M=dict(key='data-structures/chapter-6-1',course='data-structures',courseName='資料結構',courseTag='COMPUTER SCIENCE · GRAPHS',courseDescription='從樹與圖，理解資料的關係、走訪與最佳化。',unit='chapter-6-1',label='第六章（6-1）',number=6,title='圖的表示、走訪與最小生成樹',english='Graphs: Representation, Traversal and MST',pdf='raw/pdfs/CH6-1_2026.pdf',assetBase='website/assets/data-structures-ch6-1/',sourceWiki='wiki/sources/src-20261110-ds-ch6-1.md',sourceId='src-20261110-ds-ch6-1',downloads='website/downloads/data-structures-ch6-1',script='website/lessons/data-structures-ch6-1.js',diagrams='graphs',expectedPages=60,sources=[dict(id='src-20261110-ds-ch6-1',pdf='raw/pdfs/CH6-1_2026.pdf',pages=60)],groups=[['封面與範圍',1,2],['圖的定義',3,15],['儲存表示',16,31],['DFS與BFS',32,41],['生成樹與雙連通',42,51],['最小成本生成樹',52,60]],references=[
 dict(title='資料結構6-1原始PDF',url='raw/pdfs/CH6-1_2026.pdf',detail='主要來源，60頁全讀；作者與發布日未知，PDF屬性Gary不逕作作者'),
 dict(title='MIT 6.006 Lecture13｜BFS typed notes',url='https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/1208e162775f6f5cedfbb9f2b694ede0_MIT6_006F11_lec13.pdf',detail='2026-11-10有限閱讀PDF pp.3–6中鄰接表示、BFS與分析，未匯入魔術方塊例'),
 dict(title='CMU Lecture11｜Graphs II',url='https://www.cs.cmu.edu/afs/cs/academic/class/15451-s14/www/LectureNotes/lecture11.pdf',detail='Victor Adamchik，2014-02-07；僅PDF p.1與pp.4–5的走訪、low與根例外'),
 dict(title='IARCS｜Articulation points',url='https://www.iarcs.org.in/inoi/online-study-material/topics/articulation-points.php',detail='有限閱讀敘述判準；原網頁偽碼有變數／註解疑點，未複製使用'),
 dict(title='UT Austin｜Minimum Spanning Tree',url='https://users.ece.utexas.edu/~garg/publicCompanion/chapter8.html',detail='Vijay K. Garg；僅Setting、cut property與三種古典方法，未使用LLP延伸或原碼'),
 dict(title='Northeastern Lecture32｜MST',url='https://course.khoury.northeastern.edu/cs2510sp21/lecture32.html',detail='僅導言Sollin命名與32.2 Prim候選跨邊；未匯入Java實作')],referenceNote='6-1共60頁全部對應。最短路徑、拓樸排序等只在目錄出現，未列入已教授範圍。原文疑點與代理推導分開；原始片段缺佇列依賴，補齊的C測試程式與原碼驗證範圍見交付紀錄。外部文獻需連網。')
(U/'config.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')
S=[]
def slide(title,bullets,speaker,a,b):S.append(dict(number=len(S)+1,title=title,bullets=bullets.split('|'),speaker=speaker,pageStart=a,refs=f'{a}–{b}',sourceRefs=f'6-1 PDF pp. {a}–{b}'))
slide('6-1：從關係到演算法','圖的定義 → 儲存 → 搜尋 → 連通可靠度 → MST|60頁全涵蓋，保留實體PDF頁碼|最短路徑與拓樸排序僅列目錄，尚無內文','目的：先界定本單元範圍。由第五章樹的階層連到圖的多重路徑；指出目錄不是完整授課證據。順序依原PDF，不補造6-2內容。',1,2)
slide('頂點、邊與方向','G=(V,E)，頂點非空，邊可空|無向邊無序；有向邊有tail與head|本章無自環、無重邊','目的：建立模型。用0→1和1→0說明兩邊不同；推導完全無向n(n−1)/2與有向n(n−1)。提醒限制屬本章模型，非所有圖的通則。',3,6)
slide('子圖、路徑與環','子圖只選原頂點與原邊，方向不任意翻轉|路徑0,2,1,3長度3|環首尾相同；其餘不重複','目的：能由圖辨識序列。每次移動對應一條原邊，四個頂點位置不等於四條邊。子圖不必連通，也不一定是誘導子圖。',7,10)
slide('連通、強連通與樹','無向連通：任意兩點之間有路|連通分量是極大連通子圖|有向強連通須雙向可達；樹連通且無環','目的：區分三種語意。G3的0↔1、1→2得到SCC {0,1}、{2}；不能由0可到2就說三點強連通。極大不是全圖最大。',11,13)
slide('度數的兩種計費','無向Σdegree=2e|有向Σin=Σout=e|圖度數與樹的孩子數不同','目的：能驗算。G1總度12除2得6邊；G3的1有出度2、入度1。畫箭頭確認頭尾，不把有向入度和再除2。',14,15)
slide('鄰接矩陣的操作','Aij=1表示i→j；無向矩陣對稱|出度看列，入度看欄|儲存O(n²)，連通判定需搜尋','目的：由G3矩陣算列欄和。原O(n²/2)與O(n²)同階；只看各列非零不能判連通，兩個分離三角形就是反例。',16,20)
slide('鄰接串列與連續格式','每點一條鄰居串列；無向邊放兩次|連續格式由起點表定位半開區間|G4：n=8,e=7，尾界23','目的：重做node[9..22]讀取。頂點0起點9、下列起點11，鄰居為1、2。紅字0..7是段落擁有者，不是替換資料；有向尾界需改成n+e+1。',21,25)
slide('入鏈、出鏈與共用邊物件','反向串列列入鄰居|十字鏈結讓同一有向邊有入／出鏈|無向多重串列每邊一物件，按端點選path欄','目的：解釋指標用途。由N1=(0,1)沿頂點1要用path2，進N4=(1,2)後改用path1。加權時另存weight，無邊不能與合法0權重混用。',26,31)
slide('DFS：先標記，再深入','visited防循環；w是紀錄，w→vertex是編號|例：0 1 3 7 4 5 2 6|串列通用時間O(n+e)，遞迴空間O(n)','目的：追蹤遞迴。先走0→1→3→7，再4返回，再5→2→6。每次呼叫保存自己的w；O(e)需要連通或僅計邊掃描的前提。',32,36)
slide('BFS：發現時即入隊標記','FIFO先處理近層|例：0 1 2 3 4 5 6 7|展開3首次發現7，其餘鄰居不重複加入','目的：追蹤隊列。[0]→[1,2]→[2,3,4]→[3,4,5,6]→[4,5,6,7]。每點入出隊一次，通用O(n+e)；原碼缺隊列依賴，補齊測試與原片段分清。',37,40)
slide('一次搜尋不等於整圖','從未訪頂點重新啟動DFS／BFS|G4兩分量：{0,1,2,3}、{4,5,6,7}|有向圖不能直接以此求SCC','目的：理解外迴圈。visited保留跨呼叫結果，否則每次重設會重複輸出。計數啟動次數可得無向分量數；單次搜尋後還有未訪點就不是無向連通圖。',41,41)
slide('生成樹來自發現邊','保留全部n點、原邊子集、連通無環|恰n−1邊；多分量得到森林|DFS與BFS可得不同樹形','目的：由八點十邊刪到七條發現邊。BFS樹保留起點的最少邊數距離，DFS不保證；任意七條邊不一定是生成樹。',42,44)
slide('刪點後是否斷開？','原例關節點：1、3、5、7|刪3分兩塊；刪2仍可繞行|一般定義：刪點後分量數增加','目的：讓讀者實際刪點比較。紅點在圖中只為定位，不再算剩餘孤立點。原文至少兩分量的定義承接原圖連通前提，不能用於任意非連通圖。',45,46)
slide('雙連通block可共用關節點','無關節點的連通圖|原例分成環、三角形與四條橋block|極大以包含關係，不是頂點數最大','目的：解釋拆分。六個block的邊總和1+4+1+3+1+1=11，各邊一次；1、3、5、7可在多塊出現。橋作二點block是本講義慣例，與至少三點的定義對齊後再比較。',47,49)
slide('DFS編號與low：根要例外','dfn是發現次序，不是原頂點標籤|非根u：某孩子v滿足low[v]≥dfn[u]|根：至少兩個DFS孩子','目的：補清圖中的推理。根3編號0；左鏈4,2,1,0，右鏈5,6,7後接9,8。回邊1–3與7–5形成繞行，因此6不是關節點，5是；原頁沒有完整low演算法，補充已先入Wiki。',50,51)
slide('最小生成樹的目標','在生成樹中最小化邊權總和|Kruskal／Prim／Sollin採不同候選範圍|便宜之外，還要保持可行','目的：先說最佳化目標再比較策略。七點需六邊；不能漏點或成環。MST與單源最短路徑目的不同，目錄雖列最短路徑，本份未教其演算法。',52,54)
slide('Kruskal：全圖依權重排序','取10、12、14、16；18成環跳過|再取22；24成環跳過；取25完成|六邊成本99','目的：重做每次判環。18端點已可經3–2–1–6連通，24端點已同塊，皆不可收。union-find可維護分量；候選用完不足n−1邊則無生成樹。',55,56)
slide('Prim：只選樹到外部的跨邊','從0出發：10→25→22→12→16→14|每次加一個新頂點，始終單樹|最終成本仍99','目的：解釋為何第二步能選25而非全圖更小12。此時2、3都在外部，12不是跨邊；TV限定合法候選。沒有跨邊而點尚未全入，表示圖不連通。',57,58)
slide('Sollin：每個分量同時挑邊','第一輪變成{0,5}、{1,6}、{2,3,4}|第二輪新增25與16，重複選邊只收一次|合併為一樹，總成本99','目的：把彩色疊印拆成兩輪。指出(0,5)/(5,0)與(1,2)/(2,1)是相同無向邊；多個分量各挑完還要去重與合併。等權時採一致次序或判環，Sollin亦稱Borůvka。',59,60)
slide('選方法先看不變量','Kruskal：森林逐步合併，不成環|Prim：一棵樹擴張跨割|Sollin：各分量並行挑最輕跨邊','目的：比較而不只背名稱。三者在此例都得99，但順序不同；MST不是要求根到各點最短。回查完整notes中的逐步表與程式限制，圖解模式可逐步重播DFS/BFS及MST。',52,60)
(U/'slides.json').write_text(json.dumps(S,ensure_ascii=False,indent=2),encoding='utf-8')
