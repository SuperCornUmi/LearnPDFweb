---
title: "外部查證：樹、引線與優先佇列"
type: source
created: 2026-11-10
updated: 2026-11-10
status: partial
tags: [資料結構, 樹]
source_ids: [web-20261110-trees-verification]
source_file: "raw/web/trees-verification-20261110.md"
authors: []
published: null
coverage: "三個官方網頁指定段落，非完整課程"
extraction: "網頁正文讀取"
---

# 外部查證：樹、引線與優先佇列

[索引](../index.md) · [資料結構](../topics/資料結構.md)

查閱日期：2026-11-10。以下僅閱讀指定段落，不視為完整匯入課程；未上傳私人PDF。

| 官方來源 | 實際閱讀範圍 | 採用用途 |
|---|---|---|
| [Gordon College CS321 Threaded Binary Trees](https://www.cs.gordon.edu/courses/cs321/lectures/threaded.html) | I.A–F：遞迴背景、引線、後繼、header與插入；未用後續其他走訪 | 交叉核對5-2 pp.10–23的前驅後繼及邊界慣例 |
| [Oregon State Priority Queue and Binary Heap](https://web.engr.oregonstate.edu/~huanlian/algorithms_course/1-datastructures/pq_heap.html) | Operations、Non-Heap Implementations、Binary Heap as Trees、Array indexing；未用heapify後續 | 修正5-2 p.28唯一實作說法，核對上／下濾 |
| [Cornell CS312 Lecture 25](https://www.cs.cornell.edu/courses/cs312/2007sp/lectures/lec25.html) | Priority queues、Binary heaps；Prefix Codes內full binary tree用語段落；未用Huffman演算法與數據 | 第二來源核對多種PQ實作及full定義差異 |

## 有限查證結論

Gordon的header約定能讓首尾走訪回到表頭；單次後繼可能走多層，但完整中序遍歷可攤銷成每節點常數成本。其網頁範例也有排字問題，教材未直接當可執行原碼。

Oregon State與Cornell均把優先佇列視為抽象操作，可由不同結構實作，支持修正講義的唯一性誤述。兩者陣列範例多採0起算，本章維持原PDF的1起算，未混用索引。

Cornell在Prefix Codes以full表示每個非葉有兩個孩子；本地5-1 p.17則要求每層填滿。教材明確保留本地定義，跨來源先比較條件，不只比英文名稱。

## 與本地來源的關係

[5-1](src-20261110-ds-ch5-1.md)，PDF p.17；[5-2](src-20261110-ds-ch5-2.md)，PDF pp.10–23、28–32。外部資料只作上述釐清，未用來冒充本地未提供的程式依賴或備忘稿。
