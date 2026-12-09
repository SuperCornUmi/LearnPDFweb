# 知識索引

入口：[知識總覽](overview.md) · [操作日誌](log.md) · [使用說明](../README.md)

本檔只列正式內容頁；範本與工作暫存不列入。每次匯入、建立問答或比較時更新連結及一句話摘要。

## 專案標準

- [PDF 課程教材與網站製作標準 v1.1](standards/PDF課程教材製作標準.md)：新 PDF 從保存、Wiki、完整翻譯與詳細講解、選用補充、簡報講稿到網站與驗收的完整標準；開始新增教材前必讀。
- [代理工作規範](../AGENTS.md)：規定預設任務、來源保護及標準的讀取與執行。

## 來源摘要

- [MIT Lecture 9：獨立性補充查證](sources/web-20261103-mit-lecture9.md)：官方逐字稿 pp. 1–3，交叉核對自由變數與非平凡解；部分閱讀。
- [CE2005 Lecture 5：線性獨立與基底](sources/src-20261103-ce2005-lecture-5.md)：87 頁講義，涵蓋獨立性判定、函數、基底與維度；已完整閱讀。

- [CE2005 Lecture 6：座標、秩與線性轉換](sources/src-20261103-ce2005-lecture-6.md)：152 頁完整閱讀，從換基底到相似矩陣，附原文勘誤。
- [MIT：座標與子空間補充查證](sources/web-20261104-mit-coordinates-spaces.md)：官方課程指定段落核對座標、值域與核；部分閱讀。

- [組合語言第八章：進階程序](sources/src-20261105-assembly-ch8.md)：51 頁完整閱讀，含堆疊、具名參數、定址、模組與作業勘誤。
- [Microsoft：MASM 有限查證](sources/web-20261105-microsoft-masm-procedures.md)：8 個官方頁面指定段落，區分 32 位元語法與 x64 範圍。

## 主題綜整

- [線性代數](topics/線性代數.md)：串連線性獨立、基底、維度與函數判準的學習主線。

- [組合語言](topics/組合語言.md)：由值／位址、框架到程序介面與模組的學習路線。

## 概念

- [線性代數教學補充與閱讀條件](concepts/線性代數教學補充.md)：逐頁教材的推導、原文勘誤與適用條件紀錄。
- [線性獨立與相依](concepts/線性獨立與相依.md)：零組合、齊次系統、方陣判準與唯一表示。
- [基底與維度](concepts/基底與維度.md)：獨立加生成、維度定理與基底擴充／縮減。
- [Wronskian 判準](concepts/Wronskian判準.md)：函數獨立性的充分條件，以及恆零仍獨立的反例。

- [座標與換基底](concepts/座標與換基底.md)：唯一座標與轉換矩陣的方向。
- [矩陣子空間與秩零度](concepts/矩陣子空間與秩零度.md)：row、column、null space 的基底與維度。
- [線性轉換的核與值域](concepts/線性轉換的核與值域.md)：線性條件、單射、滿射與秩零度。
- [矩陣表示與相似](concepts/矩陣表示與相似.md)：由基底像建立矩陣，並追蹤換基底方向。

- [堆疊框架與呼叫慣例](concepts/堆疊框架與呼叫慣例.md)：從 PUSH／CALL 推導 EBP 偏移與清理責任。
- [值、位址與 MASM 定址](concepts/值與位址及MASM定址.md)：MOV、LEA、OFFSET、ADDR 與指標的區別。

## 實體

尚無頁面。

## 跨文件比較

- [從基底到矩陣表示](comparisons/從基底到矩陣表示.md)：串連 Lecture 5 的唯一表示與 Lecture 6 的座標、核、矩陣表示。

## 問答與待解問題

- [如何選擇獨立性判定方法？](questions/如何選擇獨立性判定方法.md)：向量、多項式與函數的解題方法表及常見誤解。

- [CountMatches 如何區分位置與跨位置匹配？](questions/CountMatches如何區分位置與跨位置匹配.md)：基本 2 與加分 5 的證據及演算法條件。

## 教學材料

- [Lecture 5 逐頁中文筆記](../notes/linear-algebra/lecture-5.md)：完整對應 PDF pp. 1–87 的翻譯、詳細講解及必要補充。
- [Lecture 5 精簡簡報](../presentations/linear-algebra/lecture-5/slides.md)：15 張核心內容。
- [Lecture 5 簡報講解稿](../presentations/linear-algebra/lecture-5/speaker-notes.md)：對應 15 張投影片的教學重點。
- [知識課堂 HTML 入口](../index.html)：課程 → 章節 → 模式切換，本機離線閱讀。

- [Lecture 6 逐頁中文筆記](../notes/linear-algebra/lecture-6.md)：PDF pp. 1–152 全部對應。
- [Lecture 6 精簡簡報](../presentations/linear-algebra/lecture-6/slides.md) · [20 張講解稿](../presentations/linear-algebra/lecture-6/speaker-notes.md)。
- [Lecture 6 圖解整理](../presentations/linear-algebra/lecture-6/diagrams.md)：座標流向、相似交換圖及幾何互動對照。

- [組合語言第八章逐頁教材](../notes/assembly-language/chapter-8.md)：51 頁完整翻譯與講解。
- [第八章精簡簡報](../presentations/assembly-language/chapter-8/slides.md) · [16 張講稿](../presentations/assembly-language/chapter-8/speaker-notes.md) · [堆疊與比對圖解](../presentations/assembly-language/chapter-8/diagrams.md)。
- [第八章網站入口](../index.html#/assembly-language/chapter-8/pages/1) · [交付與驗收](../teaching/assembly-language/chapter-8/delivery.md)。


## 資料結構第五章（5-1、5-2整合）

- [5-1來源](sources/src-20261110-ds-ch5-1.md)：32頁，樹、二元樹及走訪，完整閱讀。
- [5-2來源](sources/src-20261110-ds-ch5-2.md)：50頁，引線、heap、BST與選擇樹，完整閱讀。
- [外部有限查證](sources/web-20261110-trees-verification.md)：三個大學官方頁面指定段落，記錄術語與原文勘誤。
- [資料結構主題](topics/資料結構.md)：全章路線、來源與缺口。
- [樹的表示與走訪](concepts/樹的表示與走訪.md)：定義、計數、儲存與走訪順序。
- [引線樹與中序後繼](concepts/引線樹與中序後繼.md)：旗標、header與右插入的修補。
- [Heap、BST與選擇樹比較](comparisons/Heap與BST及選擇樹.md)：依所需操作比較不變量與成本。
- [後序求值與可滿足性](questions/後序求值與可滿足性有何不同.md)：固定賦值與存在性問題的區別。
- [82頁逐頁教材](../notes/data-structures/chapter-5.md) · [23張簡報](../presentations/data-structures/chapter-5/slides.md) · [逐張講稿](../presentations/data-structures/chapter-5/speaker-notes.md) · [圖解](../presentations/data-structures/chapter-5/diagrams.md)。
- [網站第五章](../index.html#/data-structures/chapter-5/pages/1) · [交付與驗收](../teaching/data-structures/chapter-5/delivery.md)。


## 資料結構第六章（6-1）

- [6-1來源](sources/src-20261110-ds-ch6-1.md)：60頁完整閱讀，從圖表示到Sollin最小生成樹。
- [外部有限查證](sources/web-20261110-graphs-verification.md)：MIT、CMU、IARCS及大學MST教材指定段落。
- [圖的表示與連通](concepts/圖的表示與連通.md)：矩陣、串列、連續索引與共用邊。
- [圖的DFS與BFS](concepts/圖的DFS與BFS.md)：visited、佇列／遞迴路徑、分量及發現樹。
- [關節點與雙連通](concepts/關節點與雙連通.md)：刪點、block、dfn/low與根例外。
- [三種最小生成樹演算法](comparisons/三種最小生成樹演算法.md)：原圖三法成本99的逐步比較與條件。
- [60頁逐頁教材](../notes/data-structures/chapter-6-1.md) · [20張簡報](../presentations/data-structures/chapter-6-1/slides.md) · [逐張講稿](../presentations/data-structures/chapter-6-1/speaker-notes.md) · [圖解](../presentations/data-structures/chapter-6-1/diagrams.md)。
- [網站第六章6-1](../index.html#/data-structures/chapter-6-1/pages/1) · [交付與驗收](../teaching/data-structures/chapter-6-1/delivery.md)。


## 資料結構第六章（6-2）

- [6-2來源](sources/src-20261125-ds-ch6-2.md)：39頁完整核對，含Dijkstra、Floyd、AOV拓樸排序與AOE關鍵路徑，保留原稿分歧。
- [外部有限查證](sources/web-20261125-graph-paths-verification.md)：Cornell、Stanford、Gordon指定段落，未完整匯入。
- [最短路徑與鬆弛](concepts/最短路徑與鬆弛.md)：dist/found、非負條件、中繼點與負環。
- [拓樸排序與活動網路](concepts/拓樸排序與活動網路.md)：零入度、計數器、前推max／後推min與浮時。
- [MST、最短路徑與關鍵路徑比較](comparisons/MST與最短路徑及關鍵路徑.md)：比較不同最佳化目標。
- [縮短關鍵活動是否一定縮短工期？](questions/縮短關鍵活動是否一定縮短工期.md)：兩條18關鍵路的反例與條件。
- [39頁逐頁教材](../notes/data-structures/chapter-6-2.md) · [16張簡報](../presentations/data-structures/chapter-6-2/slides.md) · [逐張講稿](../presentations/data-structures/chapter-6-2/speaker-notes.md) · [圖解](../presentations/data-structures/chapter-6-2/diagrams.md)。
- [網站第六章6-2](../index.html#/data-structures/chapter-6-2/pages/1) · [交付與驗收](../teaching/data-structures/chapter-6-2/delivery.md)。

## 線性代數 Lecture 7

- [正交性來源摘要](sources/src-20261202-ce2005-lecture-7.md) · [MIT 直線投影查證](sources/web-20261202-mit-projections.md)
- [投影與正交補](concepts/投影與正交補.md)：從垂足的唯一性連到矩陣輸入、輸出端的正交補。
- [32 頁逐頁筆記](../notes/linear-algebra/lecture-7.md) · [8 張簡報](../presentations/linear-algebra/lecture-7/slides.md) · [逐張講稿](../presentations/linear-algebra/lecture-7/speaker-notes.md) · [網站章節](../index.html#/linear-algebra/lecture-7/pages/1)
