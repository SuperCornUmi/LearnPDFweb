---
title: "圖論教材外部有限查證"
type: source
created: 2026-11-10
updated: 2026-11-10
status: partial
tags: [資料結構, 圖]
source_ids: [web-20261110-graphs-verification]
source_file: "raw/web/graphs-verification-20261110.md"
authors: []
published: null
coverage: "五個官方來源指定段落；不含完整影片與課程"
extraction: "網頁正文及兩份公開PDF指定頁文字"
---

# 圖論教材的外部有限查證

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
