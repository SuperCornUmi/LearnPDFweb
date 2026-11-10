# 資料結構第五章｜圖解與追蹤

[網站互動](../../../index.html#/data-structures/chapter-5/diagrams/) · [完整教材](../../../notes/data-structures/chapter-5.md)

## 算術樹的同形四序

```text
          +
        /   \
       *     E
     /   \
    *     D
   / \
  /   C
 / \
A   B
```

中序A / B * C * D + E；前序+ * * / A B C D E；後序A B / C * D * E +；層序+ * E * D / C A B。網站提供逐節點輸出；依據5-1 PDF pp.24–32。

## 上濾的空位

1. 原陣列[20,15,5,14,10,2]，新增21到位置7。
2. 21>父5，5移至7，空位移3。
3. 21>父20，20移至3，空位移1。
4. 21寫入1，得[21,15,20,14,10,2,5]。

網站提供樹形與陣列同步追蹤；依據5-2 PDF pp.29–30，代理拆分動畫。

## 引線右插入

舊局部中序：B → E → D → F。插X後：B → X → E → D → F。
X.left是指B的引線；X.right繼承舊D子樹；E.left由B改X。箭頭表示順序，不全是子鏈。依據5-2 PDF pp.20–23。

## 結構比較

見[Wiki比較](../../../wiki/comparisons/Heap與BST及選擇樹.md)：heap維護父子偏序，BST維護左右範圍，選擇樹維護run候選的比賽結果。
