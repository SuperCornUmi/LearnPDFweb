# 資料結構第五章｜精簡簡報

[完整逐頁教材](../../../notes/data-structures/chapter-5.md) · 兩份PDF整合，依教學主線合併頁面。

## 投影片 1｜一章的學習路線

- 表示 → 走訪 → 操作 → 特化結構
- 5-1建立二元樹基礎；5-2用樹解決問題
- 引用保留兩份原檔頁碼

依據：5-1 PDF p. 1–2；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-1)。

## 投影片 2｜樹的語言

- 根、父子、兄弟、祖先、後代
- 節點度數＝孩子數；樹度數＝最大度數
- 根在第1層；邊數 n−1

依據：5-1 PDF p. 3–6；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-3)。

## 投影片 3｜一般樹的兩種表示

- 巢狀串列：根先出現，再列子樹
- 多連結欄位可能浪費空間
- 左子右兄弟：固定兩個連結

依據：5-1 PDF p. 7–11；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-7)。

## 投影片 4｜二元樹的左右位置

- 允許空樹；非空由根、左子樹、右子樹構成
- 只有左子與只有右子是不同結構
- 第i層最多2^(i−1)，深度k最多2^k−1

依據：5-1 PDF p. 12–14；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-12)。

## 投影片 5｜為何葉數等於雙子節點數加一

- n=n0+n1+n2
- 邊數 n−1=n1+2n2
- 消去n與n1：n0=n2+1

依據：5-1 PDF p. 15–16；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-15)。

## 投影片 6｜填滿與完全：先確認用語

- 本講義full：每層全滿，2^k−1節點
- complete：按層編號連續1..n
- 完全樹高⌈log2(n+1)⌉

依據：5-1 PDF p. 17–19；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-17)。

## 投影片 7｜陣列與指標表示

- 1起算：父⌊i/2⌋、左2i、右2i+1
- 稀疏樹需檢查空槽，不只比較節點數
- 斜鏈浪費空間；鏈結節點保留左右指標

依據：5-1 PDF p. 20–23；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-20)。

## 投影片 8｜三種深度走訪

- VLR前序：先根
- LVR中序：根在左右之間
- LRV後序：孩子先完成

依據：5-1 PDF p. 24–26；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-24)。

## 投影片 9｜堆疊讓遞迴狀態可見

- 左鏈全部push → pop與輸出 → 進右子
- 每節點入出堆疊各一次：O(n)
- 輔助空間O(h)，最壞O(n)

依據：5-1 PDF p. 27–28；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-27)。

## 投影片 10｜層序為何使用佇列

- 先根、同層由左到右
- 取隊首、輸出、左子入隊、右子入隊
- FIFO保留上一層優先

依據：5-1 PDF p. 29–32；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-29)。

## 投影片 11｜複製與相等的遞迴契約

- copy：空回NULL，配置獨立節點，複製左右與資料
- equal：皆空真；皆非空才比較資料與左右
- 相同鍵集合不保證相同樹

依據：5-2 PDF p. 2–3；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-34)。

## 投影片 12｜邏輯運算式的後序求值

- data存種類，value存結果
- 先算子式，再用NOT／AND／OR組合
- 固定賦值求值不同於尋找可滿足賦值

依據：5-2 PDF p. 4–9；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-36)。

## 投影片 13｜用n+1個空連結保存走訪鄰居

- 2n子指標減n−1條邊＝n+1個空位
- 左空欄存中序前驅；右空欄存後繼
- thread旗標區分孩子；header封閉首尾

依據：5-2 PDF p. 10–15；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-42)。

## 投影片 14｜中序後繼與整輪成本

- 右欄是引線：直接跟隨
- 右欄是子樹：進右側，再一路真左子
- 單次O(h)，一整輪O(n)，額外O(1)

依據：5-2 PDF p. 16–19；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-48)。

## 投影片 15｜右插入必須修補引線

- child先繼承parent舊右欄與旗標
- child左引線指parent；parent右欄改真孩子
- 有舊右子樹時，後繼左引線改指child

依據：5-2 PDF p. 20–23；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-52)。

## 投影片 16｜heap的不變量

- 形狀：完全二元樹
- 順序：max父≥子，min父≤子
- 根是極值；兄弟與左右子樹無全域排序

依據：5-2 PDF p. 24–28；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-56)。

## 投影片 17｜heap插入：空位上移

- 新元素先取得末端位置n+1
- 若大於父，父下移、空位上移
- 最後寫item；最壞O(log n)

依據：5-2 PDF p. 29–30；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-61)。

## 投影片 18｜heap刪極值：空位下移

- 保存舊根作回傳值；取末葉temp，n減一
- 選較大孩子上移；temp可壓住孩子就停
- 最後放temp；最壞O(log n)

依據：5-2 PDF p. 31–32；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-63)。

## 投影片 19｜BST用全域範圍支援搜尋

- 左子樹所有鍵<根<右子樹所有鍵
- 本章鍵唯一；左右遞迴都須合法
- search一次比較只走一側，時間O(h)

依據：5-2 PDF p. 33–38；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-65)。

## 投影片 20｜BST插入與刪除

- 插入：找失敗位置，接新葉；重複值忽略
- 刪除：葉／單子／雙子三種
- 雙子用前驅或後繼替代，再刪原來源

依據：5-2 PDF p. 39–42；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-71)。

## 投影片 21｜O(h)不等於永遠O(log n)

- 有序插入可形成h=n的斜鏈
- 平均界需指定隨機模型
- AVL、紅黑、2-3以平衡機制控制高度

依據：5-2 PDF p. 43–44；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-75)。

## 投影片 22｜winner tree維護各run的首值

- 8個候選：10,9,20,6,8,9,90,17
- 建樹7次比較，勝者6來自run4
- 補15後只重比三場，下一勝者8

依據：5-2 PDF p. 45–48；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-77)。

## 投影片 23｜loser tree與多路合併成本

- 內部存敗者，總勝者另存
- 更新沿路與舊敗者重賽
- 建樹O(K)，總合併O(K+n log K)

依據：5-2 PDF p. 49–50；[逐頁教材](../../../notes/data-structures/chapter-5.md#pdf-p-81)。

