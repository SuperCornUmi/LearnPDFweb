---
title: "Heap、BST與選擇樹的操作比較"
type: comparison
created: 2026-11-10
updated: 2026-11-10
status: reviewed
tags: [資料結構, 樹]
source_ids: [src-20261110-ds-ch5-2, web-20261110-trees-verification, src-20261110-ds-ch6-1]
---

# Heap、BST與選擇樹的操作比較

[索引](../index.md) · [資料結構](../topics/資料結構.md)

| 結構 | 核心不變量 | 適合操作 | 成本與條件 |
|---|---|---|---|
| binary heap | 完全形狀＋父子偏序 | 插入、讀根極值、刪根 | 插刪O(log n)，極值O(1)，任意鍵搜尋最壞O(n) |
| BST | 左側全小於根、右側全大於根 | 指定鍵搜尋、插刪、有序走訪 | O(h)，斜鏈最壞O(n)；平衡機制才給高度保證 |
| winner／loser tree | 各run首值的比賽結果 | 多路有序合併 | 初建O(K)，每次換葉O(log K)，總O(K+n log K) |

證據：[5-2](../sources/src-20261110-ds-ch5-2.md)，PDF pp.24–32、33–44、45–50。表中完整建樹項及K=1直接輸出的界限為代理教學展開。

## 易混淆處

Priority queue是介面，heap是其中一種實作；原p.28唯一性誤述已由[官方大學教材](../sources/web-20261110-trees-verification.md)交叉核對。heap內兄弟不須排序；BST的比較條件要跨整棵子樹；winner內部紀錄可能重複葉值，不是另一批輸入紀錄。

8個run初建7場，輸出6後只重比3場，得到8。原p.45的+1是含葉層數，不是本例更新比較次數。來源：同PDF pp.45–48。


## 後續應用

[第六章MST](三種最小生成樹演算法.md)的Prim可用優先佇列管理跨邊；Kruskal需追蹤分量，不把union-find誤認為BST。原講義只給選邊規則，具體容器是實作選擇。

來源：[6-1](../sources/src-20261110-ds-ch6-1.md)，PDF pp.55–58；容器實作的補充依據見[有限查證](../sources/web-20261110-graphs-verification.md)。
