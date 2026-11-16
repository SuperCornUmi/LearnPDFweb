# 資料結構第六章（6-1）｜精簡簡報

[完整教材](../../../notes/data-structures/chapter-6-1.md)，依教學主線合併PDF多頁。

## 投影片 1｜6-1：從關係到演算法

- 圖的定義 → 儲存 → 搜尋 → 連通可靠度 → MST
- 60頁全涵蓋，保留實體PDF頁碼
- 最短路徑與拓樸排序僅列目錄，尚無內文

依據：6-1 PDF pp. 1–2；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-1)。

## 投影片 2｜頂點、邊與方向

- G=(V,E)，頂點非空，邊可空
- 無向邊無序；有向邊有tail與head
- 本章無自環、無重邊

依據：6-1 PDF pp. 3–6；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-3)。

## 投影片 3｜子圖、路徑與環

- 子圖只選原頂點與原邊，方向不任意翻轉
- 路徑0,2,1,3長度3
- 環首尾相同；其餘不重複

依據：6-1 PDF pp. 7–10；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-7)。

## 投影片 4｜連通、強連通與樹

- 無向連通：任意兩點之間有路
- 連通分量是極大連通子圖
- 有向強連通須雙向可達；樹連通且無環

依據：6-1 PDF pp. 11–13；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-11)。

## 投影片 5｜度數的兩種計費

- 無向Σdegree=2e
- 有向Σin=Σout=e
- 圖度數與樹的孩子數不同

依據：6-1 PDF pp. 14–15；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-14)。

## 投影片 6｜鄰接矩陣的操作

- Aij=1表示i→j；無向矩陣對稱
- 出度看列，入度看欄
- 儲存O(n²)，連通判定需搜尋

依據：6-1 PDF pp. 16–20；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-16)。

## 投影片 7｜鄰接串列與連續格式

- 每點一條鄰居串列；無向邊放兩次
- 連續格式由起點表定位半開區間
- G4：n=8,e=7，尾界23

依據：6-1 PDF pp. 21–25；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-21)。

## 投影片 8｜入鏈、出鏈與共用邊物件

- 反向串列列入鄰居
- 十字鏈結讓同一有向邊有入／出鏈
- 無向多重串列每邊一物件，按端點選path欄

依據：6-1 PDF pp. 26–31；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-26)。

## 投影片 9｜DFS：先標記，再深入

- visited防循環；w是紀錄，w→vertex是編號
- 例：0 1 3 7 4 5 2 6
- 串列通用時間O(n+e)，遞迴空間O(n)

依據：6-1 PDF pp. 32–36；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-32)。

## 投影片 10｜BFS：發現時即入隊標記

- FIFO先處理近層
- 例：0 1 2 3 4 5 6 7
- 展開3首次發現7，其餘鄰居不重複加入

依據：6-1 PDF pp. 37–40；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-37)。

## 投影片 11｜一次搜尋不等於整圖

- 從未訪頂點重新啟動DFS／BFS
- G4兩分量：{0,1,2,3}、{4,5,6,7}
- 有向圖不能直接以此求SCC

依據：6-1 PDF pp. 41–41；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-41)。

## 投影片 12｜生成樹來自發現邊

- 保留全部n點、原邊子集、連通無環
- 恰n−1邊；多分量得到森林
- DFS與BFS可得不同樹形

依據：6-1 PDF pp. 42–44；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-42)。

## 投影片 13｜刪點後是否斷開？

- 原例關節點：1、3、5、7
- 刪3分兩塊；刪2仍可繞行
- 一般定義：刪點後分量數增加

依據：6-1 PDF pp. 45–46；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-45)。

## 投影片 14｜雙連通block可共用關節點

- 無關節點的連通圖
- 原例分成環、三角形與四條橋block
- 極大以包含關係，不是頂點數最大

依據：6-1 PDF pp. 47–49；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-47)。

## 投影片 15｜DFS編號與low：根要例外

- dfn是發現次序，不是原頂點標籤
- 非根u：某孩子v滿足low[v]≥dfn[u]
- 根：至少兩個DFS孩子

依據：6-1 PDF pp. 50–51；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-50)。

## 投影片 16｜最小生成樹的目標

- 在生成樹中最小化邊權總和
- Kruskal／Prim／Sollin採不同候選範圍
- 便宜之外，還要保持可行

依據：6-1 PDF pp. 52–54；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-52)。

## 投影片 17｜Kruskal：全圖依權重排序

- 取10、12、14、16；18成環跳過
- 再取22；24成環跳過；取25完成
- 六邊成本99

依據：6-1 PDF pp. 55–56；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-55)。

## 投影片 18｜Prim：只選樹到外部的跨邊

- 從0出發：10→25→22→12→16→14
- 每次加一個新頂點，始終單樹
- 最終成本仍99

依據：6-1 PDF pp. 57–58；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-57)。

## 投影片 19｜Sollin：每個分量同時挑邊

- 第一輪變成{0,5}、{1,6}、{2,3,4}
- 第二輪新增25與16，重複選邊只收一次
- 合併為一樹，總成本99

依據：6-1 PDF pp. 59–60；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-59)。

## 投影片 20｜選方法先看不變量

- Kruskal：森林逐步合併，不成環
- Prim：一棵樹擴張跨割
- Sollin：各分量並行挑最輕跨邊

依據：6-1 PDF pp. 52–60；[逐頁講解](../../../notes/data-structures/chapter-6-1.md#pdf-p-52)。

