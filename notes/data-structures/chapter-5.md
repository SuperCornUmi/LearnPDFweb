---
title: "資料結構第五章：樹（5-1、5-2 整合）"
course: data-structures
unit: chapter-5
created: 2026-11-10
updated: 2026-11-10
standard_version: "1.1"
status: reviewed
source_ids: [src-20261110-ds-ch5-1, src-20261110-ds-ch5-2, web-20261110-trees-verification]
coverage: "5-1 PDF pp. 1–32；5-2 PDF pp. 1–50，全部 82 頁"
---

# 資料結構第五章：樹

[Wiki 索引](../../wiki/index.md) · [整章來源與勘誤](../../wiki/topics/資料結構.md) · [網站閱讀](../../index.html#/data-structures/chapter-5/pages/1)

## 來源與閱讀說明

兩份 PDF 合成一個學習單元，未改寫或合併原始 PDF。連續閱讀頁 1–32 對應 5-1 PDF pp.1–32；33–82 對應 5-2 PDF pp.1–50。正式引用始終列原檔及原檔實體頁序；小節標示如 (6/9) 是原簡報序號，並非 PDF 頁碼。

繁體中文完整意譯；保留圖中節點、公式、程式的實質流程。翻譯、代理教學展開與選用補充分開。圖片式程式碼已視覺讀取，原例缺依賴或有排字／配置問題時明示；未宣稱原頁 C 片段已原生編譯。動畫疊印拆成前後狀態，不把重疊字誤作額外節點。兩張原封面在網站改用自製封面。PDF 中沒有提供的備忘稿與末張，不補造。

## 逐頁目錄

- [5-1 PDF p. 1：第五章：樹（5-1）](#pdf-p-1)
- [5-1 PDF p. 2：樹的遞迴定義](#pdf-p-2)
- [5-1 PDF p. 3：由階層圖辨認根與子樹](#pdf-p-3)
- [5-1 PDF p. 4：樹的術語與九節點範例](#pdf-p-4)
- [5-1 PDF p. 5：節點、度數、葉與父子](#pdf-p-5)
- [5-1 PDF p. 6：兄弟、祖先、層與高度](#pdf-p-6)
- [5-1 PDF p. 7：串列表示：先寫根再寫子樹](#pdf-p-7)
- [5-1 PDF p. 8：串列表示：完整巢狀結構](#pdf-p-8)
- [5-1 PDF p. 9：一般樹的多重鏈結表示](#pdf-p-9)
- [5-1 PDF p. 10：左子右兄弟表示](#pdf-p-10)
- [5-1 PDF p. 11：兩連結樹的重畫](#pdf-p-11)
- [5-1 PDF p. 12：二元樹的遞迴定義](#pdf-p-12)
- [5-1 PDF p. 13：左子樹與右子樹不可互換](#pdf-p-13)
- [5-1 PDF p. 14：每層與全樹的節點數上限](#pdf-p-14)
- [5-1 PDF p. 15：葉數與雙子節點的關係](#pdf-p-15)
- [5-1 PDF p. 16：葉數公式：兩種邊數計法](#pdf-p-16)
- [5-1 PDF p. 17：本講義的 full binary tree](#pdf-p-17)
- [5-1 PDF p. 18：完全二元樹的連續編號](#pdf-p-18)
- [5-1 PDF p. 19：完全二元樹的高度](#pdf-p-19)
- [5-1 PDF p. 20：陣列表示與索引公式](#pdf-p-20)
- [5-1 PDF p. 21：陣列表示的空間代價](#pdf-p-21)
- [5-1 PDF p. 22：鏈結二元樹的 C 結構](#pdf-p-22)
- [5-1 PDF p. 23：鏈結表示的空指標](#pdf-p-23)
- [5-1 PDF p. 24：六種順序與三種常用走訪](#pdf-p-24)
- [5-1 PDF p. 25：算術運算式樹與四種順序](#pdf-p-25)
- [5-1 PDF p. 26：遞迴中序走訪](#pdf-p-26)
- [5-1 PDF p. 27：以堆疊模擬中序遞迴](#pdf-p-27)
- [5-1 PDF p. 28：中序走訪的時間與空間](#pdf-p-28)
- [5-1 PDF p. 29：遞迴前序走訪](#pdf-p-29)
- [5-1 PDF p. 30：遞迴後序走訪](#pdf-p-30)
- [5-1 PDF p. 31：佇列版層序走訪](#pdf-p-31)
- [5-1 PDF p. 32：層序的順序規則](#pdf-p-32)
- [5-2 PDF p. 1：第五章：樹（5-2）](#pdf-p-33)
- [5-2 PDF p. 2：用後序結構複製二元樹](#pdf-p-34)
- [5-2 PDF p. 3：樹的相等判斷](#pdf-p-35)
- [5-2 PDF p. 4：命題邏輯運算式](#pdf-p-36)
- [5-2 PDF p. 5：給定賦值後的真假](#pdf-p-37)
- [5-2 PDF p. 6：邏輯式樹與後序依賴](#pdf-p-38)
- [5-2 PDF p. 7：邏輯樹的節點結構](#pdf-p-39)
- [5-2 PDF p. 8：由葉向根計算邏輯值](#pdf-p-40)
- [5-2 PDF p. 9：後序求值函式與可滿足性](#pdf-p-41)
- [5-2 PDF p. 10：為何要使用引線](#pdf-p-42)
- [5-2 PDF p. 11：引線範例的原始二元樹](#pdf-p-43)
- [5-2 PDF p. 12：建立中序引線的規則](#pdf-p-44)
- [5-2 PDF p. 13：引線圖的實線與虛線](#pdf-p-45)
- [5-2 PDF p. 14：left_thread 與 right_thread](#pdf-p-46)
- [5-2 PDF p. 15：用表頭節點封閉邊界](#pdf-p-47)
- [5-2 PDF p. 16：不使用堆疊的中序走訪](#pdf-p-48)
- [5-2 PDF p. 17：中序後繼的兩種情況](#pdf-p-49)
- [5-2 PDF p. 18：insucc：找下一個中序節點](#pdf-p-50)
- [5-2 PDF p. 19：tinorder：以 header 結束走訪](#pdf-p-51)
- [5-2 PDF p. 20：右插入：原本沒有右子樹](#pdf-p-52)
- [5-2 PDF p. 21：右插入：原本已有右子樹](#pdf-p-53)
- [5-2 PDF p. 22：insert_right：指標更新與第一情況](#pdf-p-54)
- [5-2 PDF p. 23：insert_right：第二情況的後繼修補](#pdf-p-55)
- [5-2 PDF p. 24：max/min tree 與 heap 定義](#pdf-p-56)
- [5-2 PDF p. 25：heap 的基本操作](#pdf-p-57)
- [5-2 PDF p. 26：max heap 圖例](#pdf-p-58)
- [5-2 PDF p. 27：min heap 圖例](#pdf-p-59)
- [5-2 PDF p. 28：priority queue 與實作比較](#pdf-p-60)
- [5-2 PDF p. 29：max heap 插入的上濾路徑](#pdf-p-61)
- [5-2 PDF p. 30：insert_max_heap 的空位上移](#pdf-p-62)
- [5-2 PDF p. 31：max heap 刪除與下濾路徑](#pdf-p-63)
- [5-2 PDF p. 32：delete_max_heap 的較大孩子選擇](#pdf-p-64)
- [5-2 PDF p. 33：為何需要二元搜尋樹](#pdf-p-65)
- [5-2 PDF p. 34：BST 的遞迴排序條件](#pdf-p-66)
- [5-2 PDF p. 35：BST 正反例](#pdf-p-67)
- [5-2 PDF p. 36：BST 搜尋 25 與 76](#pdf-p-68)
- [5-2 PDF p. 37：遞迴 BST 搜尋](#pdf-p-69)
- [5-2 PDF p. 38：迭代 BST 搜尋](#pdf-p-70)
- [5-2 PDF p. 39：BST 插入 26 與 74](#pdf-p-71)
- [5-2 PDF p. 40：BST 插入與雙重指標](#pdf-p-72)
- [5-2 PDF p. 41：BST 刪除 60 的圖例](#pdf-p-73)
- [5-2 PDF p. 42：BST 刪除的三種情況](#pdf-p-74)
- [5-2 PDF p. 43：BST 高度的最壞與平均](#pdf-p-75)
- [5-2 PDF p. 44：BST 複雜度與避免退化](#pdf-p-76)
- [5-2 PDF p. 45：多路合併的問題](#pdf-p-77)
- [5-2 PDF p. 46：winner tree 的第一輪](#pdf-p-78)
- [5-2 PDF p. 47：winner tree 定義與規則](#pdf-p-79)
- [5-2 PDF p. 48：輸出一筆後只更新一條路](#pdf-p-80)
- [5-2 PDF p. 49：loser tree：內部保存敗者](#pdf-p-81)
- [5-2 PDF p. 50：選擇樹合併的複雜度](#pdf-p-82)

<a id="pdf-p-1"></a>
## 5-1 PDF p. 1｜第五章：樹（5-1）（連續頁 1）

來源：[原 PDF 第 1 頁](../../raw/pdfs/CH5-1-2026.pdf#page=1) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

CS235102 資料結構（Data Structures），第五章：樹（Trees）。

### 觀念講解

這一部分依序建立樹的語言、儲存表示與走訪方法。先學會辨認根、子樹與層，再理解二元樹如何以陣列或指標表示，最後比較堆疊和佇列如何控制拜訪順序。網站使用自製封面，來源 PDF 不變。

<a id="pdf-p-2"></a>
## 5-1 PDF p. 2｜樹的遞迴定義（連續頁 2）

來源：[原 PDF 第 2 頁](../../raw/pdfs/CH5-1-2026.pdf#page=2) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

樹是由一個以上節點構成的有限集合，具有一個根（root），以及 n≥0 棵根的子樹；各子樹是不相交的樹。

### 觀念講解

定義把大問題拆成同類小問題：選一個根，剩下的節點分組，每組又是一棵樹。n=0 時只有根，仍是樹。本頁的一般樹定義不含空樹；後面的二元樹定義另外允許空樹。子樹不相交，所以節點不能同時屬於兩棵子樹。

<a id="pdf-p-3"></a>
## 5-1 PDF p. 3｜由階層圖辨認根與子樹（連續頁 3）

來源：[原 PDF 第 3 頁](../../raw/pdfs/CH5-1-2026.pdf#page=3) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

圖中 Dusty 位於頂端，是根。第一層分支連至 Honey Bear 與 Brandy；Honey Bear 下有 Brunhilde、Terry，Brandy 下有 Coyote、Nugget。最下層依序有 Gill、Tansey、Tweed、Zoe、Crocus、Primrose、Nous、Belle。虛線框標示根下方的兩棵子樹。

### 觀念講解

從根沿分支往下讀，表示由整體走入更小的部分。Honey Bear 與它下方全部後代合成一棵子樹，不能只把 Honey Bear 單獨當成那一整棵子樹。兩個框沒有共享節點，正好對應上一頁的不相交條件。圖示是階層關係，不是依名稱排序。

<a id="pdf-p-4"></a>
## 5-1 PDF p. 4｜樹的術語與九節點範例（連續頁 4）

來源：[原 PDF 第 4 頁](../../raw/pdfs/CH5-1-2026.pdf#page=4) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

A 是根；B 是 D、E 的父節點；C 與 B 是兄弟；D、E 是 B 的子節點。D、E、F、G、I 是外部節點／葉；A、B、C、H 是內部節點。E 在第 3 層；樹高為 4。B 的度數為 2，全樹度數為 3。I 的祖先是 A、C、H；C 的後代是 F、G、H、I。樹的邊數＝節點數−1。

### 觀念講解

依圖重建：A 的子節點是 B、C；B 接 D、E；C 接 F、G、H；H 接 I。逐節點數子節點，最大值來自 C 的 3，因此樹度數為 3。由 A→C→H→I 經過四層，所以樹高 4。共有 9 節點、8 條邊：除根之外每個節點恰有一條連入的父子邊。

<a id="pdf-p-5"></a>
## 5-1 PDF p. 5｜節點、度數、葉與父子（連續頁 5）

來源：[原 PDF 第 5 頁](../../raw/pdfs/CH5-1-2026.pdf#page=5) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

節點包含資訊項目，以及連到各子節點的分支。節點度數是子樹數；樹的度數是所有節點度數的最大值。度數 0 稱終端節點／葉，其餘稱非終端節點。X 的子樹之根稱 X 的子節點，X 是它們的父節點。

### 觀念講解

「度數」在此數的是向下的子節點數，不是把父邊一起計入的無向圖度數。以 B 為例，下方有 D、E，所以度數 2；D 沒有子節點，所以是葉。非終端節點可能只有一個子節點，不必每次都分叉。

<a id="pdf-p-6"></a>
## 5-1 PDF p. 6｜兄弟、祖先、層與高度（連續頁 6）

來源：[原 PDF 第 6 頁](../../raw/pdfs/CH5-1-2026.pdf#page=6) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

同一父節點的子節點互為兄弟。祖先是從根到該節點路徑上的節點。根定為第 1 層；父節點在第 i 層，其子節點在第 i+1 層。樹的高度／深度是任一節點層數的最大值。

### 觀念講解

本章採「根在第 1 層」的計法。路徑 A→C→H→I 中，I 在第 4 層；本教材依 p.4 範例把祖先解作不含節點自己，因此 I 的祖先只有 A、C、H。其他教材常以邊數定義高度，會少 1，計算前先確認慣例。

<a id="pdf-p-7"></a>
## 5-1 PDF p. 7｜串列表示：先寫根再寫子樹（連續頁 7）

來源：[原 PDF 第 7 頁](../../raw/pdfs/CH5-1-2026.pdf#page=7) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

樹可用串列表示：根先出現，後接子樹串列。完整範例為 (A(B(E(K,L),F),C(G),D(H(M),I,J)))。圖中 A 接 B、C、D；B 接 E、F；C 接 G；D 接 H、I、J；E 接 K、L；H 接 M。本頁以彩色空格強調子樹分組。

### 觀念講解

先只看最外層：A 後的三組為 B(...)、C(...)、D(...)。再展開 B，才看到 E(K,L) 與 F。括號描述歸屬，逗號分隔同層子樹；不能因字母連續排列就把 E、K、L、F 都當作 A 的子節點。

<a id="pdf-p-8"></a>
## 5-1 PDF p. 8｜串列表示：完整巢狀結構（連續頁 8）

來源：[原 PDF 第 8 頁](../../raw/pdfs/CH5-1-2026.pdf#page=8) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

完整串列：(A(B(E(K,L),F),C(G),D(H(M),I,J)))。根先寫，再列各子樹；圖示四層依序為 A；B,C,D；E,F,G,H,I,J；K,L,M。

### 觀念講解

可由內往外驗證括號：E 的括號包 K,L，H 的括號包 M；B 包 E 子樹與 F，D 包 H 子樹與 I,J；最後 A 包 B,C,D 三棵子樹。這種文字表示可序列化樹，但解析時必須保留括號與子節點順序。

<a id="pdf-p-9"></a>
## 5-1 PDF p. 9｜一般樹的多重鏈結表示（連續頁 9）

來源：[原 PDF 第 9 頁](../../raw/pdfs/CH5-1-2026.pdf#page=9) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

鏈結表示的節點格式為 data、link1、link2、…、link n。每個連結對應一棵子樹。範例仍是 A 為根、B,C,D 為其三個子節點的樹。

### 觀念講解

若每個節點都預留全樹最大度數個指標，葉節點會浪費許多空欄；若每個節點指標數不同，配置與存取又較複雜。下一頁因此改用固定兩個指標，但這兩個欄位的意思不是一般的左右子樹。

<a id="pdf-p-10"></a>
## 5-1 PDF p. 10｜左子右兄弟表示（連續頁 10）

來源：[原 PDF 第 10 頁](../../raw/pdfs/CH5-1-2026.pdf#page=10) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

左子節點－右兄弟（Left Child–Right Sibling）表示法：節點保存 data、left child、right sibling。任何一般樹都可轉成每個節點最多兩個連結的表示。圖中 A 向左接 B，B 向右接 C，C 向右接 D；各組子節點同樣串接。

### 觀念講解

left child 只指向第一個子節點；想找 A 的所有子節點，先由 A 到 B，再沿 right sibling 找 C、D。E 的右連結指 F，K 的右連結指 L，H 的右連結指 I 再到 J。右兄弟不是原樹的子節點，因此轉換後的深度不能直接當原樹層數。

<a id="pdf-p-11"></a>
## 5-1 PDF p. 11｜兩連結樹的重畫（連續頁 11）

來源：[原 PDF 第 11 頁](../../raw/pdfs/CH5-1-2026.pdf#page=11) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

圖將前頁的左子右兄弟結構重畫成二度樹：A 左接 B；B 左接 E、右接 C；C 左接 G、右接 D；E 左接 K、右接 F；K 右接 L；D 左接 H；H 左接 M、右接 I；I 右接 J。

### 觀念講解

重畫只改線條方向，沒有改指標意義。從 B 沿右邊走會到 C，是同一父節點 A 的下一個子節點；從 B 沿左邊走到 E，才進入 B 的子女串列。這個映射讓多叉樹用固定大小節點儲存，仍需依映射規則還原一般樹。

<a id="pdf-p-12"></a>
## 5-1 PDF p. 12｜二元樹的遞迴定義（連續頁 12）

來源：[原 PDF 第 12 頁](../../raw/pdfs/CH5-1-2026.pdf#page=12) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

二元樹可以是空樹；非空時由一個根及兩棵不相交的二元子樹組成，分別稱左子樹與右子樹。

### 觀念講解

「兩棵」包含空子樹，因此根可有 0、1、2 個實際子節點。空樹是遞迴停止點：處理 NULL 時直接返回，才能讓葉節點的左右遞迴結束。左右位置屬於定義的一部分。

<a id="pdf-p-13"></a>
## 5-1 PDF p. 13｜左子樹與右子樹不可互換（連續頁 13）

來源：[原 PDF 第 13 頁](../../raw/pdfs/CH5-1-2026.pdf#page=13) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

左子樹和右子樹必須區分。圖左為 A 只有左子 B，圖右為 A 只有右子 B，兩者是不同二元樹。

### 觀念講解

兩張圖的節點集合與邊數相同，但 B 的位置不同。若以陣列表示，B 分別在索引 2 和 3；若以指標表示，分別存在 left_child 與 right_child。因此不能把單一子節點一律擺左邊而聲稱樹不變。

<a id="pdf-p-14"></a>
## 5-1 PDF p. 14｜每層與全樹的節點數上限（連續頁 14）

來源：[原 PDF 第 14 頁](../../raw/pdfs/CH5-1-2026.pdf#page=14) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

引理 5.1：二元樹第 i 層最多 2^(i−1) 個節點（i≥1）；深度 k 的二元樹最多 2^k−1 個節點（k≥1）。原頁要求用歸納法證明，並列 Σ(i=1..k)2^(i−1)=2^k−1。圖例三層最多 1、2、4 個。

### 觀念講解

基底 i=1 只有根，即 1=2^0。若第 i 層最多 2^(i−1)，每個節點最多生兩個孩子，下一層至多 2×2^(i−1)=2^i。把第 1 到 k 層相加，S=1+2+…+2^(k−1)，則 2S−S=2^k−1，得到總上限。

<a id="pdf-p-15"></a>
## 5-1 PDF p. 15｜葉數與雙子節點的關係（連續頁 15）

來源：[原 PDF 第 15 頁](../../raw/pdfs/CH5-1-2026.pdf#page=15) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

令 n0 為葉節點數，n1 為度數 1 的節點數，n2 為度數 2 的節點數。任意非空二元樹都有 n0=n2+1。圖中 A、B 度數 2，C 度數 1，D、E、F 度數 0。

### 觀念講解

例圖 n0=3、n1=1、n2=2，確有 3=2+1。這不是只適用於每層填滿的樹，單鏈也適用：n2=0、n0=1。關鍵是每個節點最多兩個孩子，下一頁用邊數消去 n1。

<a id="pdf-p-16"></a>
## 5-1 PDF p. 16｜葉數公式：兩種邊數計法（連續頁 16）

來源：[原 PDF 第 16 頁](../../raw/pdfs/CH5-1-2026.pdf#page=16) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

令總節點數為 n，邊數為 B。B=n−1，同時 B=n1+2n2，所以 n=n1+2n2+1。又 n=n0+n1+n2，因此 n1+2n2+1=n0+n1+n2，化簡得 n0=n2+1。原頁印刷頁碼 17。

### 觀念講解

第一種計法：根以外每個節點接一條父邊，共 n−1。第二種計法：依父節點貢獻，度數 0 貢獻 0，度數 1 貢獻 1，度數 2 貢獻 2。將兩式相等，再扣掉共同的 n1 和一份 n2，就剩 n0=n2+1；空樹不符合非空前提。

<a id="pdf-p-17"></a>
## 5-1 PDF p. 17｜本講義的 full binary tree（連續頁 17）

來源：[原 PDF 第 17 頁](../../raw/pdfs/CH5-1-2026.pdf#page=17) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

深度 k 的 full binary tree 定義為恰有 2^k−1 節點的二元樹（原文 k≥0）。圖示三層，依層從左至右編號 1 到 7。

### 觀念講解

這裡 full 指所有層完全填滿，非空時每層都達上一頁的上限；現代教材也常稱 perfect binary tree。k=0 對應 0 節點的空樹；非空範例 k=3，節點數 7。不要把「每個非葉恰有兩個孩子」與「所有層填滿」混為同一條件。

### 教學補充／提醒

術語對照屬代理釐清：Cornell 的 full 用於每個內部節點恰有兩個孩子；本講義採更強的 2^k−1 定義。來源及已讀範圍見外部查證頁。

<a id="pdf-p-18"></a>
## 5-1 PDF p. 18｜完全二元樹的連續編號（連續頁 18）

來源：[原 PDF 第 18 頁](../../raw/pdfs/CH5-1-2026.pdf#page=18) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

有 n 節點、深度 k 的 complete binary tree，其節點恰對應同深度 full binary tree 的編號 1 到 n。右圖 A,B,C,D,E,F 依序佔編號 1 到 6，第 7 位置空缺。

### 觀念講解

先按層由左至右編號，完全二元樹必須沒有中間缺號。因此最後一層可以未滿，但只能缺右側尾端。例如 1,2,3,4,6 有缺號 5，不是完全二元樹。這個連續性是 heap 能緊密存在陣列的基礎。

<a id="pdf-p-19"></a>
## 5-1 PDF p. 19｜完全二元樹的高度（連續頁 19）

來源：[原 PDF 第 19 頁](../../raw/pdfs/CH5-1-2026.pdf#page=19) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

n 個節點的完全二元樹高度／深度為 ⌈log2(n+1)⌉。圖中 n=6，深度為 3。

### 觀念講解

深度 k 時，上面 k−1 層全滿且第 k 層非空，所以 2^(k−1)≤n≤2^k−1。等價地 2^(k−1)<n+1≤2^k，取 log 再向上取整得 k。對 n=6，log2(7) 約 2.807，向上取整為 3；也等於 ⌊log2 n⌋+1（n≥1）。

<a id="pdf-p-20"></a>
## 5-1 PDF p. 20｜陣列表示與索引公式（連續頁 20）

來源：[原 PDF 第 20 頁](../../raw/pdfs/CH5-1-2026.pdf#page=20) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

以 1 為根索引：i≠1 時 parent(i)=⌊i/2⌋，根沒有父節點；左子位置 2i，右子位置 2i+1。超出範圍則不存在。圖示陣列 [A,B,C,空,D,空,E]，D 在 5、E 在 7。原文右子不存在的句尾誤寫 left child。

### 觀念講解

B 的索引 2，所以左、右位置為 4、5；因 4 是空格，實際只有右子 D。圖中的 n 若解作實際節點數 5，就無法容納索引 7，故稀疏表示應以已配置槽位上界判斷，並另外檢查槽位是否空；只有完全二元樹才可用 1..n 的實際節點數直接判斷存在。

### 教學補充／提醒

勘誤：2i+1 超界代表沒有「右」子節點。原式保留於原圖，教材明示修正。

<a id="pdf-p-21"></a>
## 5-1 PDF p. 21｜陣列表示的空間代價（連續頁 21）

來源：[原 PDF 第 21 頁](../../raw/pdfs/CH5-1-2026.pdf#page=21) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

陣列可能浪費空間。原文說深度 k 的歪斜樹最壞需要 2^k−1 個槽位，其中只有 k 個有資料。中間插入／刪除若改變節點層數，可能要搬移很多節點。圖為 A,B,C,D 的左斜鏈，索引 1,2,4,8。

### 觀念講解

依圖 k=4，最大索引是 8，只用了 4 格。若是一路向右的鏈，索引 1,3,7,15，才達最壞的 2^4−1=15。因此原文上界與配圖例子不是同一種斜向；兩者都說明空間會隨高度指數成長，而節點數只有 k。

<a id="pdf-p-22"></a>
## 5-1 PDF p. 22｜鏈結二元樹的 C 結構（連續頁 22）

來源：[原 PDF 第 22 頁](../../raw/pdfs/CH5-1-2026.pdf#page=22) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

鏈結節點含 left_child、data、right_child。原碼：
```c
typedef struct node *tree_pointer;
typedef struct node {
    int data;
    tree_pointer left_child, right_child;
};
```
圖示 data 與左右指標；沒有子節點時指標為 NULL。

### 觀念講解

tree_pointer 是指向 struct node 的指標別名。左右欄位可各指另一節點，節點不必在連續記憶體。原頁第二個 typedef 沒提供別名，實作宜寫 struct node { ... };，或以 } node; 明確建立 node 別名；後者才支援其他頁的 sizeof(node)。此處是原頁轉錄與語法釐清，尚非完整可執行程式。

<a id="pdf-p-23"></a>
## 5-1 PDF p. 23｜鏈結表示的空指標（連續頁 23）

來源：[原 PDF 第 23 頁](../../raw/pdfs/CH5-1-2026.pdf#page=23) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

圖左 root 指向 A，A、B、C、D 各自只有左子，依序形成 A→B→C→D→E 的左斜鏈；E 左右皆 NULL，各上層右欄亦 NULL。圖右 A 左右為 B、C；B 左右為 D、E；C 左右為 F、G；D 左右為 H、I。E、F、G、H、I 為葉，左右欄皆 NULL。

### 觀念講解

畫圖時把每個節點想成三格：左指標、資料、右指標。NULL 是缺少子樹，不是另有資料節點。從 root 出發沿實際連結即可還原結構，不需要由所在畫面位置推算索引。每節點保留兩個指標，稍後會計算全樹共有 n+1 個空連結。

<a id="pdf-p-24"></a>
## 5-1 PDF p. 24｜六種順序與三種常用走訪（連續頁 24）

來源：[原 PDF 第 24 頁](../../raw/pdfs/CH5-1-2026.pdf#page=24) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

L 是走訪左子樹，V 是拜訪當前節點，R 是走訪右子樹。排列有 LVR、LRV、VLR、VRL、RVL、RLV 六種。若固定左先於右，剩 LVR 中序、LRV 後序、VLR 前序。

### 觀念講解

V 才代表實際輸出或計算；走入子樹只是遞迴控制。記憶方法是看 V：最前是前序、中間是中序、最後是後序。L、R 本身各自代表完整的子樹走訪，不是只印出左右孩子。

<a id="pdf-p-25"></a>
## 5-1 PDF p. 25｜算術運算式樹與四種順序（連續頁 25）

來源：[原 PDF 第 25 頁](../../raw/pdfs/CH5-1-2026.pdf#page=25) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

圖的根是 +，右子 E，左子是 *；該 * 左子為另一個 *、右子 D；再往左是 / 與 C，/ 的左右為 A、B。中序／中綴：A / B * C * D + E。前序／前綴：+ * * / A B C D E。後序／後綴：A B / C * D * E +。層序：+ * E * D / C A B。

### 觀念講解

這棵樹完整括號表示為 (((A/B)*C)*D)+E。前綴先遇運算子，再讀它的兩個運算元子樹；後綴先準備兩個運算元，再套運算子。中序若只輸出符號，一般會丟失括號；本例剛好可由既有優先序和左結合規則讀回，不能推廣到所有樹。

<a id="pdf-p-26"></a>
## 5-1 PDF p. 26｜遞迴中序走訪（連續頁 26）

來源：[原 PDF 第 26 頁](../../raw/pdfs/CH5-1-2026.pdf#page=26) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

中序 LVR：左子樹 → 輸出節點 → 右子樹。原碼核心：
```c
void inorder(tree_pointer ptr) {
    if (ptr) {
        inorder(ptr->left_child);
        printf("%d", ptr->data);
        inorder(ptr->right_child);
    }
}
```
圖示輸出 A / B * C * D + E。

### 觀念講解

由 + 不斷遞迴左側到 A；A 的左子為 NULL 返回後輸出 A，再處理它的右空子樹。回到 / 後才印 /，接著印 B；逐層返回，得到兩個 *、D、+、E 的正確位置。if(ptr) 避免解參考 NULL；呼叫堆疊保存尚未完成右半工作的祖先。

### 教學補充／提醒

原程式 %d 對 int 印整數；要呈現圖中的字元需採 %c 或 token 格式化。這是顯示型別差異，不改走訪順序。

<a id="pdf-p-27"></a>
## 5-1 PDF p. 27｜以堆疊模擬中序遞迴（連續頁 27）

來源：[原 PDF 第 27 頁](../../raw/pdfs/CH5-1-2026.pdf#page=27) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

非遞迴中序使用 stack。top=-1 初始化；沿左鏈把每個節點 push；從堆疊 pop，若空則停止；輸出該節點，再令 node 指向其右子，重複。
```c
void iter_inorder(tree_pointer node) {
    int top = -1;
    tree_pointer stack[MAX_STACK_SIZE];
    for (;;) {
        for (; node; node = node->left_child)
            add(&top, node);
        node = delete(&top);
        if (!node) break;
        printf("%d", node->data);
        node = node->right_child;
    }
}
```

### 觀念講解

第一次推入由底到頂為 +、*、*、/、A。彈出 A 並輸出，右子空；再彈出 / 並輸出，轉到 B，推入及彈出 B。接著彈上一個 *，進入 C，故結果仍是 A / B * C * D + E。堆疊只放「左側尚未完成、自己尚未拜訪」的祖先。原碼宣告局部 stack，但 add/delete 的介面沒有傳 stack，實作須補介面或明確採全域堆疊。

### 教學補充／提醒

原碼 delete 是 C++ 關鍵字，若移植 C++ 須改名。add/delete 與滿／空處理未提供，這段不能單獨編譯。

<a id="pdf-p-28"></a>
## 5-1 PDF p. 28｜中序走訪的時間與空間（連續頁 28）

來源：[原 PDF 第 28 頁](../../raw/pdfs/CH5-1-2026.pdf#page=28) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

令 n 為節點數。非遞迴中序時間 O(n)，因每節點恰推入、彈出一次。空間原頁寫 O(n)，所需堆疊深度等於樹的深度，歪斜樹為最壞情況。

### 觀念講解

外層迴圈內雖有另一個迴圈，總 push 次數仍只有 n，不是 n²。更精確的輔助空間為 O(h)：平衡樹 h 約 log n，斜鏈 h 可等於 n。程式用固定 MAX_STACK_SIZE 是容量策略，必須大於實際所需深度，不能把固定宣告當成任意輸入都安全。

<a id="pdf-p-29"></a>
## 5-1 PDF p. 29｜遞迴前序走訪（連續頁 29）

來源：[原 PDF 第 29 頁](../../raw/pdfs/CH5-1-2026.pdf#page=29) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

前序 VLR：先節點、再左子樹、再右子樹。
```c
void preorder(tree_pointer ptr) {
    if (ptr) {
        printf("%d", ptr->data);
        preorder(ptr->left_child);
        preorder(ptr->right_child);
    }
}
```
輸出 + * * / A B C D E。

### 觀念講解

根 + 第一個印出，接著整棵左子樹 * * / A B C D，最後才是根的右子 E。因資料先輸出，能先知道子樹根的運算子，再知道它的運算元。若用前序序列儲存一般樹形，還需空子樹標記或其他結構資訊；單一序列通常不足以唯一重建。

<a id="pdf-p-30"></a>
## 5-1 PDF p. 30｜遞迴後序走訪（連續頁 30）

來源：[原 PDF 第 30 頁](../../raw/pdfs/CH5-1-2026.pdf#page=30) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

後序 LRV：先左子樹、再右子樹、最後節點。
```c
void postorder(tree_pointer ptr) {
    if (ptr) {
        postorder(ptr->left_child);
        postorder(ptr->right_child);
        printf("%d", ptr->data);
    }
}
```
輸出 A B / C * D * E +。

### 觀念講解

先處理 A、B，才能計算 A/B；再配 C 做乘法，再配 D；最後配 E 做加法。每個運算子都在所需子結果之後，所以後序特別適合運算式求值。若用來釋放樹，也是先釋放孩子再釋放父節點，避免失去子樹入口。

<a id="pdf-p-31"></a>
## 5-1 PDF p. 31｜佇列版層序走訪（連續頁 31）

來源：[原 PDF 第 31 頁](../../raw/pdfs/CH5-1-2026.pdf#page=31) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

層序使用 FIFO 佇列。原碼先令 front=rear=0；空樹直接返回；將根加入佇列。反覆 deleteq 取出 ptr，若非空則輸出，先加入左子再加入右子；空佇列則結束。輸出 + * E * D / C A B。
```c
/* 原頁流程，addq/deleteq 需另提供 */
if (!ptr) return;
addq(front, &rear, ptr);
for (;;) {
    ptr = deleteq(&front, rear);
    if (!ptr) break;
    printf("%d", ptr->data);
    if (ptr->left_child) addq(front, &rear, ptr->left_child);
    if (ptr->right_child) addq(front, &rear, ptr->right_child);
}
```

### 觀念講解

以隊首在左追蹤：[+] → 輸出 +、留下 [*,E] → 輸出 *、留下 [E,*,D] → 輸出 E、留下 [*,D]。新孩子排在既有節點後，因此上一層永遠先於下一層。同一父節點先放左再放右，保證同層由左到右。原頁局部 queue 與函式介面也需整合，完整可執行版本須自行提供佇列實作。

<a id="pdf-p-32"></a>
## 5-1 PDF p. 32｜層序的順序規則（連續頁 32）

來源：[原 PDF 第 32 頁](../../raw/pdfs/CH5-1-2026.pdf#page=32) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-1.md)

### 中文翻譯

先拜訪根，再拜訪根的左子、根的右子；持續以同樣方式，依各層從最左到最右拜訪。此走訪需要佇列。

### 觀念講解

這一頁是上一頁程式的語意說明；PDF 實體順序先放程式、後放概念，教材保留此順序。若換成 LIFO 堆疊，新加入的孩子會先於尚未處理的同層節點，因而不再是層序。每節點入列出列一次，時間 O(n)，空間受最大同時待處理節點數限制。

<a id="pdf-p-33"></a>
## 5-2 PDF p. 1｜第五章：樹（5-2）（連續頁 33）

來源：[原 PDF 第 1 頁](../../raw/pdfs/CH5-2_2026.pdf#page=1) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

Data Structures：Chapter 5 Trees。資料結構第五章：樹，第二部分。

### 觀念講解

承接 5-1 的二元樹與走訪，這部分把走訪用於複製、相等判斷及邏輯求值，再介紹引線樹、heap、BST 與多路合併選擇樹。本頁對應 5-2 原 PDF p.1；網站連續閱讀頁為 33，自此頁起不把連續序號當作來源頁碼。

<a id="pdf-p-34"></a>
## 5-2 PDF p. 2｜用後序結構複製二元樹（連續頁 34）

來源：[原 PDF 第 2 頁](../../raw/pdfs/CH5-2_2026.pdf#page=2) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

稍微修改後序演算法可複製二元樹。copy(original) 回傳原樹的獨立副本；空樹回傳 NULL。非空時配置 temp，配置失敗印出記憶體已滿並結束；複製左右子樹，再複製資料，回傳 temp。
```c
tree_pointer copy(tree_pointer original) {
    tree_pointer temp;
    if (original) {
        temp = (tree_pointer)malloc(sizeof(node));
        if (IS_FULL(temp)) {
            fprintf(stderr, "The memory is full\n");
            exit(1);
        }
        temp->left_child = copy(original->left_child);
        temp->right_child = copy(original->right_child);
        temp->data = original->data;
        return temp;
    }
    return NULL;
}
```

### 觀念講解

輸入是原根指標，輸出是新根指標；只寫 temp=original 會共享同一組節點，並非副本。此程式先配置父節點的空殼，但孩子複製完成後才填 data，故工作依賴仍是後序。每節點配置一次，時間與新節點空間 O(n)，遞迴額外 O(h)。sizeof(node) 要有 node 型別別名；若 data 自身含指標，單純指定資料仍需另定深複製規則。

<a id="pdf-p-35"></a>
## 5-2 PDF p. 3｜樹的相等判斷（連續頁 35）

來源：[原 PDF 第 3 頁](../../raw/pdfs/CH5-2_2026.pdf#page=3) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

兩棵二元樹相等，必須拓樸相同，且對應節點的資訊相同。
```c
int equal(tree_pointer first, tree_pointer second) {
    return ((!first && !second) ||
        (first && second &&
         first->data == second->data &&
         equal(first->left_child, second->left_child) &&
         equal(first->right_child, second->right_child)));
}
```

### 觀念講解

兩者皆空是真；只有一者空是假；皆非空才比較資料、左子樹、右子樹。&& 的由左到右短路確保指標不空才讀 data，也可在發現不同後提早停止。左右不能交叉交換，因為相同鍵值集合不代表相同二元樹。原圖上下樹的其中一棵子樹形狀不同，因此不相等。

<a id="pdf-p-36"></a>
## 5-2 PDF p. 4｜命題邏輯運算式（連續頁 36）

來源：[原 PDF 第 4 頁](../../raw/pdfs/CH5-2_2026.pdf#page=4) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

變數 x1,x2,…,xn 的值為 true 或 false；運算子 ∧ 表 AND、∨ 表 OR、¬ 表 NOT。¬x、x∧y、x∨y 都是運算式，例如 x1∨(x2∧¬x3)。

### 觀念講解

葉節點放變數，內部放運算子。AND 和 OR 需要兩個子結果，NOT 只需一個。先決定括號結構，再決定求值順序；不能只從字串出現的先後推測樹的父子關係。後序會使孩子的真假值先準備好。

<a id="pdf-p-37"></a>
## 5-2 PDF p. 5｜給定賦值後的真假（連續頁 37）

來源：[原 PDF 第 5 頁](../../raw/pdfs/CH5-2_2026.pdf#page=5) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原文問：此賦值是否使運算式為真？例 x1∨(x2∧¬x3)，若 x1、x3 為假且 x2 為真，則 false∨(true∧¬false)=false∨true=true。圖下另畫 OR 的兩個運算元與 NOT 的單一右運算元。

### 觀念講解

按依賴順序：x3=false，故 ¬x3=true；x2=true，故 x2∧¬x3=true；最後 x1=false，false∨true=true。這只證明「這一組」賦值能成立。判斷是否存在任何成立賦值是可滿足性問題，與單次求值不同。

<a id="pdf-p-38"></a>
## 5-2 PDF p. 6｜邏輯式樹與後序依賴（連續頁 38）

來源：[原 PDF 第 6 頁](../../raw/pdfs/CH5-2_2026.pdf#page=6) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

運算式：(x1∧¬x2)∨(¬x1∧x3)∨(¬x3)。根為 OR，左子樹為前兩項的 OR，右子樹為 NOT x3；左 OR 之下有兩個 AND。圖以三塊顏色圈出各析取項，節點另有 data 與 value。

### 觀念講解

把三個子式命名 P=x1∧¬x2、Q=¬x1∧x3、R=¬x3。先求 P、Q，再求 P∨Q，最後與 R 做 OR，對應 ((P∨Q)∨R) 的樹形。data 是運算種類／葉的真假標記，value 是算完的結果，兩者用途不同。NOT 在本章存右子，左子留空。

<a id="pdf-p-39"></a>
## 5-2 PDF p. 7｜邏輯樹的節點結構（連續頁 39）

來源：[原 PDF 第 7 頁](../../raw/pdfs/CH5-2_2026.pdf#page=7) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

節點包含 left_child、data、value、right_child。原頁 C 宣告：
```c
typedef enum {not,and,or,true,false} logical;
typedef struct node *tree_pointer;
typedef struct node {
    tree_pointer left_child;
    logical data;
    short int value;
    tree_pointer right_child;
};
```

### 觀念講解

logical 是節點種類；value 是實際布林結果。列舉名稱 true 的數值不保證為 1，因此不能直接把 data 當 value 使用，下一頁以 switch 明確指定 TRUE/FALSE。原碼依賴 C 方言、額外型別與巨集；移植宜改名 OP_NOT、OP_AND、OP_OR、LIT_TRUE、LIT_FALSE，並補完整型別宣告。

<a id="pdf-p-40"></a>
## 5-2 PDF p. 8｜由葉向根計算邏輯值（連續頁 40）

來源：[原 PDF 第 8 頁](../../raw/pdfs/CH5-2_2026.pdf#page=8) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

圖用遞迴後序求值，葉的賦值為 x1=true、x2=false、x3=true；同變數每次出現取相同值。¬x2=true，x1∧¬x2=true；¬x1=false，¬x1∧x3=false；¬x3=false。左側 OR 為 true，根的 OR 最終為 TRUE。

### 觀念講解

先做最下層 NOT，再處理 AND，最後處理 OR：P=T∧T=T，Q=F∧T=F，R=F，因此 (P∨Q)∨R=(T∨F)∨F=T。原圖的多色 T/F 是動畫狀態疊印，不能把重疊文字視為額外節點。每個運算子只在所需孩子 value 已更新後才計算。

<a id="pdf-p-41"></a>
## 5-2 PDF p. 9｜後序求值函式與可滿足性（連續頁 41）

來源：[原 PDF 第 9 頁](../../raw/pdfs/CH5-2_2026.pdf#page=9) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原頁標題為 Satisfiability function，程式實際做固定賦值的求值：
```c
void post_order_eval(tree_pointer node) {
    if (node) {
        post_order_eval(node->left_child);
        post_order_eval(node->right_child);
        switch (node->data) {
        case not: node->value = !node->right_child->value; break;
        case and: node->value = node->right_child->value && node->left_child->value; break;
        case or: node->value = node->right_child->value || node->left_child->value; break;
        case true: node->value = TRUE; break;
        case false: node->value = FALSE;
        }
    }
}
```

### 觀念講解

輸入根節點；輸出寫回每節點 value，根值就是整式結果。左右遞迴先完成，switch 才消費孩子值；NOT 只讀右子。變數賦值必須事先轉成葉的真假種類或另提供查表。它沒有枚舉不同賦值，因此本身不是完整 SAT 求解器；暴力可滿足性需另外檢查至多 2^m 組 m 變數賦值。左右子樹已先求值，所以此演算法不因 C 的 &&/|| 短路而省掉子樹計算。

<a id="pdf-p-42"></a>
## 5-2 PDF p. 10｜為何要使用引線（連續頁 42）

來源：[原 PDF 第 10 頁](../../raw/pdfs/CH5-2_2026.pdf#page=10) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

n 節點的二元樹共有 2n 個子指標，其中 n−1 個為實際邊，所以空連結數為 2n−(n−1)=n+1。解法是把空指標改放有用的 thread（引線）。圖示六節點樹 A,B,C,D,E,F。

### 觀念講解

每個節點兩個子欄位，總共 2n；每條父子邊只使用一個欄位，所以扣掉 n−1。n=6 時有 12−5=7 個空指標。引線利用這些空位記錄走訪鄰居；它不新增原樹的父子關係，但需要額外標記區分指標語意。

<a id="pdf-p-43"></a>
## 5-2 PDF p. 11｜引線範例的原始二元樹（連續頁 43）

來源：[原 PDF 第 11 頁](../../raw/pdfs/CH5-2_2026.pdf#page=11) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

A 為根，左右 B、C；B 左右 D、E；C 左右 F、G；D 左右 H、I。中序順序 H D I B E A F C G。

### 觀念講解

從 A 先進 B，再進 D，到 H 才開始輸出。D 之後為 I，再回 B，接 E；左半完成才輸出 A。這個序列定義後面每個 thread 的前驅和後繼，不是依字母大小決定。

<a id="pdf-p-44"></a>
## 5-2 PDF p. 12｜建立中序引線的規則（連續頁 44）

來源：[原 PDF 第 12 頁](../../raw/pdfs/CH5-2_2026.pdf#page=12) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

若 ptr->left_child 為空，改指向中序走訪中 ptr 前一個節點；若 ptr->right_child 為空，改指向中序走訪中 ptr 後一個節點。

### 觀念講解

以序列 H,D,I,B,E,A,F,C,G 為準：I 的左空指標指 D，右空指標指 B；E 左指 B、右指 A；F 左指 A、右指 C。D 原本已有 H、I 兩個孩子，不能把它們覆寫成引線。首尾的外側鄰居還要另定 NULL 或 header 規則。

<a id="pdf-p-45"></a>
## 5-2 PDF p. 13｜引線圖的實線與虛線（連續頁 45）

來源：[原 PDF 第 13 頁](../../raw/pdfs/CH5-2_2026.pdf#page=13) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

引線二元樹圖仍保留 A,B,C,D,E,F,G,H,I 的原始父子結構。t／true 表引線；f／false 表真正子節點。中序 H D I B E A F C G。H 左側與 G 右側的外端連結在圖上標為 dangling。

### 觀念講解

先讀旗標再跟指標：若 E 的右欄標 t，走到 A 是中序後繼；若 B 的右欄標 f，走到 E 是真的右孩子。此處 dangling 用來形容尚未接妥的外端，不應照搬成 C 中「已釋放物件的懸空指標」概念；安全實作要以 NULL 或有效 header 表達邊界。

<a id="pdf-p-46"></a>
## 5-2 PDF p. 14｜left_thread 與 right_thread（連續頁 46）

來源：[原 PDF 第 14 頁](../../raw/pdfs/CH5-2_2026.pdf#page=14) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

每個節點增加 left_thread、right_thread。若 ptr->left_thread=TRUE，left_child 裝的是引線；否則裝真正左子指標。right_thread 同理。圖示欄位順序為 left_thread、left_child、data、right_child、right_thread。

### 觀念講解

指標值本身無法可靠告訴你它指孩子還是前驅，因此必須保留旗標。一般二元樹的「指標非空就遞迴」在這裡失效：引線可能回到祖先造成循環。要沿子樹遞迴必須先確認旗標是 FALSE。

<a id="pdf-p-47"></a>
## 5-2 PDF p. 15｜用表頭節點封閉邊界（連續頁 47）

來源：[原 PDF 第 15 頁](../../raw/pdfs/CH5-2_2026.pdf#page=15) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原文說若不想讓 H 的左指標與 G 的右指標懸在外端，可新增 root node，令兩者指回此節點。圖頂端是額外的表頭，下面 A 才是資料樹之根。

### 觀念講解

這個新增節點是 header／哨兵，不是把 A 的資料改掉。採本章圖的慣例：header 左欄接資料根，右欄接自己；第一個中序節點的左引線及最後一個的右引線都回 header。這讓走訪遇到 header 就能結束。空樹時 header 左欄回自己，並標為引線。

<a id="pdf-p-48"></a>
## 5-2 PDF p. 16｜不使用堆疊的中序走訪（連續頁 48）

來源：[原 PDF 第 16 頁](../../raw/pdfs/CH5-2_2026.pdf#page=16) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

引線能讓中序走訪不使用堆疊，簡化逐節點取得下一個節點的工作。

### 觀念講解

普通中序需要記住「走完這棵子樹後回到哪裡」，引線已把部分答案存入節點。只要反覆取 insucc，就能由最左節點一路前進。這省的是走訪時的輔助堆疊，節點本身仍有 O(n) 儲存成本和引線維護成本。

<a id="pdf-p-49"></a>
## 5-2 PDF p. 17｜中序後繼的兩種情況（連續頁 49）

來源：[原 PDF 第 17 頁](../../raw/pdfs/CH5-2_2026.pdf#page=17) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

若 ptr->right_thread=TRUE，中序後繼依定義就是 ptr->right_child。否則從真正的右孩子出發，沿真正左子鏈前進，直到 left_thread=TRUE 的節點。

### 觀念講解

第一種表示右子樹不存在，直接用已存的後繼。例如 E 的後繼 A。第二種表示右子樹非空，它的第一個中序節點是最左端，例如 A 的右子樹根 C，沿左子到 F，所以後繼是 F。停止條件必須看 left_thread，不能看 left_child 是否 NULL。

<a id="pdf-p-50"></a>
## 5-2 PDF p. 18｜insucc：找下一個中序節點（連續頁 50）

來源：[原 PDF 第 18 頁](../../raw/pdfs/CH5-2_2026.pdf#page=18) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原碼：
```c
threaded_pointer insucc(threaded_pointer tree) {
    threaded_pointer temp;
    temp = tree->right_child;
    if (!tree->right_thread)
        while (!temp->left_thread)
            temp = temp->left_child;
    return temp;
}
```

### 觀念講解

輸入 tree 是有效資料節點或依約定建立的 header；回傳中序後繼。先抓右欄 temp，若該欄是 thread 就直接回傳；否則一路沿真正左子。對 B 而言，右孩子 E 已無左子，因此回 E；對 A 回 F；對 G 回 header。單次最壞可走 O(h)，完整一輪才是 O(n)。

<a id="pdf-p-51"></a>
## 5-2 PDF p. 19｜tinorder：以 header 結束走訪（連續頁 51）

來源：[原 PDF 第 19 頁](../../raw/pdfs/CH5-2_2026.pdf#page=19) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原碼從表頭 tree 開始，反覆找後繼，回到表頭就結束，否則輸出資料。
```c
void tinorder(threaded_pointer tree) {
    threaded_pointer temp = tree;
    for (;;) {
        temp = insucc(temp);
        if (temp == tree) break;
        printf("%3c", temp->data);
    }
}
```
輸出 H D I B E A F C G；時間 O(n)。

### 觀念講解

insucc(header) 先由 header 的右自環回自己，再沿左欄進資料根並一路向左，得到 H。之後逐一回傳 D,I,B,E,A,F,C,G，最後回 header。雖然某次 insucc 可能走很多層，一整輪每條有用鏈只被有限次經過，因此總 O(n)，額外走訪空間 O(1)。

<a id="pdf-p-52"></a>
## 5-2 PDF p. 20｜右插入：原本沒有右子樹（連續頁 52）

來源：[原 PDF 第 20 頁](../../raw/pdfs/CH5-2_2026.pdf#page=20) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

在引線二元樹中，把新節點 X 插成 parent 的右子。第一張圖中 parent 為 B，左子 C，右側原本是指向後繼的引線；新增後右邊接 X。

### 觀念講解

原先中序局部為 C、B、B 的後繼；加入 X 後應是 C、B、X、原後繼。X 左引線指 B，右引線繼承 B 原右引線；B 的右欄改指 X，並標成真正孩子。此情況沒有舊右子樹要搬接。

<a id="pdf-p-53"></a>
## 5-2 PDF p. 21｜右插入：原本已有右子樹（連續頁 53）

來源：[原 PDF 第 21 頁](../../raw/pdfs/CH5-2_2026.pdf#page=21) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

第二張圖仍把 X 插成 B 的右子，但 B 原右子樹以 D 為根，D 有 E、F。X 接替原右子位置，舊 D 子樹成為 X 的右子樹。

### 觀念講解

原局部中序 C、B、E、D、F，插入後成 C、B、X、E、D、F。X 左引線指 B，右欄接 D 並標為真正子鏈。E 是舊右子樹的最左節點，它原先的左引線指 B，現在必須改指 X；否則反向中序就會跳過新節點。

<a id="pdf-p-54"></a>
## 5-2 PDF p. 22｜insert_right：指標更新與第一情況（連續頁 54）

來源：[原 PDF 第 22 頁](../../raw/pdfs/CH5-2_2026.pdf#page=22) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原頁右插入程式如下（保留原拼字）：
```c
void insert_right(thread_pointer parent, threaded_pointer child) {
    threaded_pointer temp;
    child->right_child = parent->right_child;
    child->right_thread = parent->right_thread;
    child->left_child = parent;
    child->left_thread = TRUE;
    parent->right_child = child;
    parent->right_thread = FALSE;
    If (!child->right_thread) {
        temp = insucc(child);
        temp->left_child = child;
    }
}
```
本頁標 First Case。

### 觀念講解

先複製 parent 舊右欄及旗標，才能保留原有後繼／右子樹。接著建立 child 的左引線，再把 parent 接到 child。第一情況 child->right_thread 為 TRUE，表示繼承的是後繼引線，因此不進最後 if；局部中序是 parent、child、舊後繼。新 child 必須是已配置、未屬於樹的節點。

### 教學補充／提醒

原文 If 應為小寫 if；thread_pointer 與 threaded_pointer 應統一型別。這是排字修正，不更動原 PDF。

<a id="pdf-p-55"></a>
## 5-2 PDF p. 23｜insert_right：第二情況的後繼修補（連續頁 55）

來源：[原 PDF 第 23 頁](../../raw/pdfs/CH5-2_2026.pdf#page=23) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

本頁重列前頁 insert_right 程式，標為 Second Case。child 繼承 parent 原本的右子樹；若 !child->right_thread，temp=insucc(child)，再令 temp->left_child=child。圖中 parent=B，child=X，右子樹 D 之最左節點 E 為 successor。

### 觀念講解

因 X 右欄是真正的 D，insucc(X) 向 D 的左邊走到 E；E 的左欄是引線，原指 B，現在指 X。E 的 left_thread 已經 TRUE，不需再改旗標。這個修補保持正向與反向中序相容；若只接 B→X→D 卻漏掉 E，順向可能看似正常，反向就會錯。原碼同樣需修正 If 與型別名。

<a id="pdf-p-56"></a>
## 5-2 PDF p. 24｜max/min tree 與 heap 定義（連續頁 56）

來源：[原 PDF 第 24 頁](../../raw/pdfs/CH5-2_2026.pdf#page=24) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

max tree 每個節點的鍵不小於其孩子；min tree 每個節點的鍵不大於其孩子。max heap／min heap 是同時符合 max／min tree 性質的完全二元樹。

### 觀念講解

Heap 同時有形狀與順序兩個不變量：形狀是最後一層向左靠齊；順序只約束父子。max heap 的根最大，但左右兄弟彼此沒有大小要求。只滿足父子大小、卻在中間缺一格的樹，是 max tree 而不是本章的 max heap。

<a id="pdf-p-57"></a>
## 5-2 PDF p. 25｜heap 的基本操作（連續頁 57）

來源：[原 PDF 第 25 頁](../../raw/pdfs/CH5-2_2026.pdf#page=25) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

基本操作包括建立空 heap、插入新元素，以及從 max／min heap 刪除最大／最小元素。

### 觀念講解

建立空 heap 可令元素數 n=0。插入任意鍵，但刪除操作特別針對根的極值；這與任意指定鍵的搜尋刪除不同。要保持完全形狀，插入先佔 n+1 位置，刪除後移除最後位置，再修復父子順序。

<a id="pdf-p-58"></a>
## 5-2 PDF p. 26｜max heap 圖例（連續頁 58）

來源：[原 PDF 第 26 頁](../../raw/pdfs/CH5-2_2026.pdf#page=26) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

max heap 的根含有最大元素。圖例一：根 14，孩子 12、7；12 下有 10、8；7 下有 6。圖例二：根 9、左右 6、3、6 左子 5。圖例三：根 30、左子 25。

### 觀念講解

逐條邊檢查父≥子即可：14≥12,7，12≥10,8，7≥6。第二例左側 6 大於右側 3 也合法，不需左小右大。各例節點都按層向左填入，因此同時滿足完全二元樹；沿根到任一後代的不等式傳遞，根必為全樹最大。

<a id="pdf-p-59"></a>
## 5-2 PDF p. 27｜min heap 圖例（連續頁 59）

來源：[原 PDF 第 27 頁](../../raw/pdfs/CH5-2_2026.pdf#page=27) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

min heap 的根含有最小元素。圖例一根 2、左右 7、4，7 左右 10、8，4 左子 6。圖例二根 10、左右 20、83，20 左子 50。圖例三根 11、左子 21。

### 觀念講解

這裡把上一頁的不等號反向：2≤7,4；7≤10,8；4≤6。右孩子可以比左孩子小，不影響 min heap。要找 8 仍不能由一次根比較決定只走哪一側，因 heap 未建立左右子樹的全域排序。

<a id="pdf-p-60"></a>
## 5-2 PDF p. 28｜priority queue 與實作比較（連續頁 60）

來源：[原 PDF 第 28 頁](../../raw/pdfs/CH5-2_2026.pdf#page=28) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

優先佇列刪除最高／最低優先元素，並可插入任意優先度。原表：無序陣列插入 Θ(1)、刪除 O(n)；無序鏈結串列 Θ(1)、O(n)；有序陣列 O(n)、Θ(1)；有序鏈結串列 O(n)、Θ(1)；max heap O(log n)、O(log n)。原句稱 heap 是唯一的 priority queue 實作。

### 觀念講解

表格本身已列出多種實作，故「唯一」不成立。Priority queue 是操作介面，heap 是其中一種資料結構。表中的有序陣列常數刪除假設極值放在可直接移除的尾端，若放首端且每次搬移其餘元素，就不是 Θ(1)。無序陣列常數插入也需有可用容量，擴容另計。

### 教學補充／提醒

已以 Oregon State 與 Cornell 官方課程交叉核對多種實作；使用範圍與查閱日見外部查證來源。

<a id="pdf-p-61"></a>
## 5-2 PDF p. 29｜max heap 插入的上濾路徑（連續頁 61）

來源：[原 PDF 第 29 頁](../../raw/pdfs/CH5-2_2026.pdf#page=29) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

插入 max heap 的時間為 O(log2 n)。原頁疊印展示插入 2、5、21 等狀態；圖的最後狀態為 [21,15,20,14,10,2,5]（1 起算）。

### 觀念講解

將動畫分開看：從 [20,15,5,14,10] 插入 2，在索引 6，父在 3 且 5≥2，直接停。再插入 21，位於 7；21>5，把 5 下移至 7，空位上移到 3；21>20，把 20 下移至 3，再把 21 放根。最多跨樹高層數，所以 O(log n)。重疊的綠黃數字不是同節點同時存多個鍵。

<a id="pdf-p-62"></a>
## 5-2 PDF p. 30｜insert_max_heap 的空位上移（連續頁 62）

來源：[原 PDF 第 30 頁](../../raw/pdfs/CH5-2_2026.pdf#page=30) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原碼先檢查容量，滿則印錯誤並 exit。核心：
```c
void insert_max_heap(element item, int *n) {
    int i;
    if (HEAP_FULL(*n)) {
        fprintf(stderr, "The heap is full.\n"); exit(1);
    }
    i = ++(*n);
    while ((i != 1) && (item.key > heap[i/2].key)) {
        heap[i] = heap[i/2];
        i /= 2;
    }
    heap[i] = item;
}
```
箭頭標記 parent sink、item upheap。

### 觀念講解

輸入 item 與元素數的位址 n；heap 為外部陣列。++(*n) 先增計數，i 是新空位。每次把父複製到空位，而 item 暫存在區域變數，沒有每次真的交換兩個位置。i/=2 把空位上移，最後只寫一次 item。i!=1 先檢查，使程式不讀 heap[0]；輸出是更新後的 heap 與 *n。

<a id="pdf-p-63"></a>
## 5-2 PDF p. 31｜max heap 刪除與下濾路徑（連續頁 63）

來源：[原 PDF 第 31 頁](../../raw/pdfs/CH5-2_2026.pdf#page=31) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

刪除後仍須保持完全二元樹，刪除時間 O(log2 n)。圖中以原 heap [20,15,2,14,10] 示範移除最大 20，最後元素 10 暫存，剩四個節點；下濾後為 [15,14,2,10]。

### 觀念講解

根形成空位，但不能單純刪根後把兩棵子樹任意接起。先取走最後葉 10，節點數 5→4，形狀仍完全。根的孩子 15 與 2 中選較大 15 上移，空位到 2；10<14，再讓 14 上移，最後把 10 放在 4。每層只比較常數次。

<a id="pdf-p-64"></a>
## 5-2 PDF p. 32｜delete_max_heap 的較大孩子選擇（連續頁 64）

來源：[原 PDF 第 32 頁](../../raw/pdfs/CH5-2_2026.pdf#page=32) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原頁程式：
```c
element delete_max_heap(int *n) {
    int parent, child;
    element item, temp;
    if (HEAP_EMPTY(*n)) {
        fprintf(stderr, "The heap is empty\n"); exit(1);
    }
    item = heap[1];
    temp = heap[(*n)--];
    parent = 1; child = 2;
    while (child <= *n) {
        if ((child < *n) && (heap[child].key < heap[child+1].key))
            child++;
        if (temp.key >= heap[child].key) break;
        heap[parent] = heap[child];
        parent = child;
        child *= 2;
    }
    heap[parent] = temp;
    return item;
}
```
圖標 item.key=20、temp.key=10。

### 觀念講解

item 保存要回傳的舊根；temp 取最後元素後 *n 減 1。child 先指左子，只有 child<*n 才確定右子存在；若右子較大就 child++。選較大者上移才能同時壓住左右兩邊。temp 若已不小於最大孩子便可停。parent=child 後 child*=2 指向新空位的左子；單元素刪除會令 n=0，最後寫回未使用的槽 1，但邏輯 heap 已空，呼叫端須依 n 判斷。

<a id="pdf-p-65"></a>
## 5-2 PDF p. 33｜為何需要二元搜尋樹（連續頁 65）

來源：[原 PDF 第 33 頁](../../raw/pdfs/CH5-2_2026.pdf#page=33) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

heap 不適合任意元素刪除：刪 min／max 元素 O(log n)，刪任意元素 O(n)，搜尋任意元素 O(n)。

### 觀念講解

這裡的任意刪除 O(n) 包含「先找目標位置」；若額外有位置索引，修復 heap 本身可較快。根大於孩子並不告訴你目標在左還是右。BST 加入左右子樹範圍條件，使每次比較能排除一整側；代價是必須管理樹高。

<a id="pdf-p-66"></a>
## 5-2 PDF p. 34｜BST 的遞迴排序條件（連續頁 66）

來源：[原 PDF 第 34 頁](../../raw/pdfs/CH5-2_2026.pdf#page=34) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

每個元素有唯一鍵。非空左子樹所有鍵小於根，非空右子樹所有鍵大於根；左右子樹也必須各自是 BST。

### 觀念講解

條件約束的是「整棵」子樹，不只直接孩子。例如根 20 的左子樹任何後代都必須小於 20。鍵唯一讓小於／大於的分流無歧義；若需要重複鍵，須另定計數或固定放置規則。本章程式遇重複鍵不插入。

<a id="pdf-p-67"></a>
## 5-2 PDF p. 35｜BST 正反例（連續頁 67）

來源：[原 PDF 第 35 頁](../../raw/pdfs/CH5-2_2026.pdf#page=35) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

(a) 根20，左15、右25，15 左12、右10，25 右22，不是 BST。(b) 根30，左5、右40，5 左2，是 BST。(c) 根60、右70，70 左65、右80，也是 BST。圖下注 smaller／medium／larger 表示左側較小、根、右側較大。

### 觀念講解

(a) 右孩子10比15小，22在25右側卻小於25，兩處均違反。對 (b) 所有左值2,5<30，40>30，子樹亦合法；(c) 左空不影響，65雖在70左邊，仍大於祖先60，符合兩層範圍限制。「medium」表示相對分界，不保證是整組資料的統計中位數。

<a id="pdf-p-68"></a>
## 5-2 PDF p. 36｜BST 搜尋 25 與 76（連續頁 68）

來源：[原 PDF 第 36 頁](../../raw/pdfs/CH5-2_2026.pdf#page=36) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

圖以根44，左17、右88；17 右32，32 左28，28 右29；88 左65、右97；65 左54、右82；82 左76，76 右80。要求 Search(25)、Search(76)。

### 觀念講解

25：25<44→17；25>17→32；25<32→28；25<28→左空，失敗。76：76>44→88；76<88→65；76>65→82；76<82→76，相等成功。每次只保留一條路，因此成本取決於路長，不是走完整棵樹。

<a id="pdf-p-69"></a>
## 5-2 PDF p. 37｜遞迴 BST 搜尋（連續頁 69）

來源：[原 PDF 第 37 頁](../../raw/pdfs/CH5-2_2026.pdf#page=37) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

search 回傳含 key 的節點指標，找不到回 NULL。
```c
tree_pointer search(tree_pointer root, int key) {
    if (!root) return NULL;
    if (key == root->data) return root;
    if (key < root->data)
        return search(root->left_child, key);
    return search(root->right_child, key);
}
```

### 觀念講解

第一個 if 處理空樹與搜尋失敗，必須在讀 root->data 之前。相等就回傳目前節點；較小只遞迴左側，否則只遞迴右側。return 必須一路傳回上層，否則呼叫端拿不到結果。時間 O(h)，遞迴堆疊 O(h)。

<a id="pdf-p-70"></a>
## 5-2 PDF p. 38｜迭代 BST 搜尋（連續頁 70）

來源：[原 PDF 第 38 頁](../../raw/pdfs/CH5-2_2026.pdf#page=38) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

search2 以 while 取代遞迴，時間 O(h)。
```c
tree_pointer search2(tree_pointer tree, int key) {
    while (tree) {
        if (key == tree->data) return tree;
        if (key < tree->data) tree = tree->left_child;
        else tree = tree->right_child;
    }
    return NULL;
}
```

### 觀念講解

tree 是目前尚未排除的子樹根，每次把它移到左或右孩子。找76的 tree 依序44、88、65、82、76，與遞迴版相同；找25走到NULL才離開。只保留一個游標，額外空間 O(1)，這不會把歪斜樹的時間自動改善成 O(log n)。

<a id="pdf-p-71"></a>
## 5-2 PDF p. 39｜BST 插入 26 與 74（連續頁 71）

來源：[原 PDF 第 39 頁](../../raw/pdfs/CH5-2_2026.pdf#page=39) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

本頁標題 Insert，標示 insert(26)、Search(74)，沿用 p.36 的樹並以箭頭顯示路徑。

### 觀念講解

插26：44→17→32→28→左空，所以把26接為28左子。若意圖插74，則44→88→65→82→76→左空，接為76左子；若照原字 Search(74)，同一路徑會回報不存在，並不修改樹。教材同時保留原標示與插入情境，不能把 Search 靜默改成已插入。

<a id="pdf-p-72"></a>
## 5-2 PDF p. 40｜BST 插入與雙重指標（連續頁 72）

來源：[原 PDF 第 40 頁](../../raw/pdfs/CH5-2_2026.pdf#page=40) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原碼 insert_node(tree_pointer *node,int num)：先 modified_search(*node,num) 取得 temp；若 temp 非空或原樹空，配置 ptr，配置失敗印錯誤結束；設定 data=num、左右NULL。原樹非空時依 num 與 temp->data 比較掛左／右，否則 *node=ptr。若 num 已存在，不做事。
```c
/* 原頁關鍵流程；modified_search 的契約見講解 */
tree_pointer ptr, temp = modified_search(*node, num);
if (temp || !(*node)) {
    ptr = (tree_pointer)malloc(sizeof(node));
    if (IS_FULL(ptr)) {
        fprintf(stderr,"The memory is full\n"); exit(1);
    }
    ptr->data = num;
    ptr->left_child = ptr->right_child = NULL;
    if (*node) {
        if (num < temp->data) temp->left_child = ptr;
        else temp->right_child = ptr;
    } else *node = ptr;
}
```

### 觀念講解

node 是「呼叫者根指標的位址」，所以空樹插入時 *node=ptr 能更新呼叫者。modified_search 未在 PDF 提供：依此用法，找到重複值應回NULL；找不到且非空應回最後父節點。原頁叫讀者看備忘稿，但 PDF 沒附，不能假裝已讀。另有實際配置疑點：參數名 node 會遮蔽同名 typedef，sizeof(node) 在此成為指標大小；應改 malloc(sizeof *ptr) 並以有效 Node 宣告配置完整節點。這是教學修正版建議，原碼未原生執行。

<a id="pdf-p-73"></a>
## 5-2 PDF p. 41｜BST 刪除 60 的圖例（連續頁 73）

來源：[原 PDF 第 41 頁](../../raw/pdfs/CH5-2_2026.pdf#page=41) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

原圖以根40，左子20（孩子10、30），右子60（左50、右70）；50 左45、右55，55 左52。刪60後以55取代，右子樹根變55，左50、右70；50 右子改接52。

### 觀念講解

60 有兩個孩子，可選左子樹最大55作前驅。先把55的鍵移到60所在位置，再刪原本的55節點；原55只有左子52，因此令50的右欄接52。不能直接丟掉整棵60子樹，也不能複製55後留下原55，否則會產生重複鍵。

<a id="pdf-p-74"></a>
## 5-2 PDF p. 42｜BST 刪除的三種情況（連續頁 74）

來源：[原 PDF 第 42 頁](../../raw/pdfs/CH5-2_2026.pdf#page=42) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

刪除分三種：葉，直接刪除；只有一個孩子，刪節點並將原指標改接該孩子；有兩個孩子，選右子樹最小值或左子樹最大值替代。下圖同樣示範刪60後以55替代。

### 觀念講解

葉：父欄改NULL再釋放。單子：父欄直接接孩子，整棵子樹仍維持範圍。雙子：前驅是左邊最大，它大於其他左值且仍小於右側；後繼則對稱。實際移除替代來源時只剩葉／單子情況，因最右節點不可能還有右子。刪根時要更新外部根指標。

<a id="pdf-p-75"></a>
## 5-2 PDF p. 43｜BST 高度的最壞與平均（連續頁 75）

來源：[原 PDF 第 43 頁](../../raw/pdfs/CH5-2_2026.pdf#page=43) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

n 元素 BST 高度可達 n。原文說隨機插入及刪除時平均高度 O(log2 n)。最壞高度保證 O(log2 n) 的搜尋樹稱平衡搜尋樹。

### 觀念講解

依序插1,2,3,…,n 會形成右斜鏈，根算第1層，高度就是n。隨機平均需要指定生成／更新模型；這頁未證明任意長期隨機刪除策略都保持該平均保證，因此不把它當普遍定理。若需要確定最壞上界，必須用維護平衡的不變量，而不是期望輸入碰巧打散。

<a id="pdf-p-76"></a>
## 5-2 PDF p. 44｜BST 複雜度與避免退化（連續頁 76）

來源：[原 PDF 第 44 頁](../../raw/pdfs/CH5-2_2026.pdf#page=44) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

搜尋、插入、刪除均為 O(h)，h 是樹高；歪斜二元樹最壞 O(n)。原文把 n 寫作 internal nodes 數。可用重平衡方案避免最壞情況，例如 AVL、2-3、紅黑樹。

### 觀念講解

比較與指標更新沿單一路徑，長度最多h，所以三者均依h計費。此處 n 應理解為實際儲存的資料節點數，否則只有根時「非葉內部節點為0」會使表述不自然。AVL／紅黑樹用旋轉等操作維持高度；2-3樹屬多路搜尋樹，本章只列名稱，未提供完整演算法。

<a id="pdf-p-77"></a>
## 5-2 PDF p. 45｜多路合併的問題（連續頁 77）

來源：[原 PDF 第 45 頁](../../raw/pdfs/CH5-2_2026.pdf#page=45) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

輸入 k 條已排序序列，稱 runs，輸出一條排序序列。圖有8條：10,15,16,…；9,20,38,…；20,20,30,…；6,15,25,28,…；8,15,50,…；9,11,16,…；90,95,99,…；17,18,20,…。直接找目前最小／最大需 k−1 次比較；原頁把 selection tree 寫成 ⌈log2 k⌉+1。

### 觀念講解

因每條run內部已排序，下一個全域最小值必定在8個首元素中。初次找最小仍需建立比賽樹，k−1次比較；輸出一筆後只有一條run的首值變動，可沿該葉到根更新，耗 O(log k)。原頁的 +1 對應含葉的層數，不宜直接當作每輪精確比較次數。

<a id="pdf-p-78"></a>
## 5-2 PDF p. 46｜winner tree 的第一輪（連續頁 78）

來源：[原 PDF 第 46 頁](../../raw/pdfs/CH5-2_2026.pdf#page=46) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

8個目前首值為10,9,20,6,8,9,90,17。第一輪兩兩較小者為9,6,8,17；下一輪為6,8；根為6。圖中綠線標示6從第4條run一路獲勝。

### 觀念講解

每個內部節點保留兩側候選的勝者。先比較10與9→9、20與6→6、8與9→8、90與17→17，再9與6→6、8與17→8，最後6與8→6，共7次。實作應同時記錄run編號，因為輸出6後必須知道要從第4條補值。

<a id="pdf-p-79"></a>
## 5-2 PDF p. 47｜winner tree 定義與規則（連續頁 79）

來源：[原 PDF 第 47 頁](../../raw/pdfs/CH5-2_2026.pdf#page=47) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

勝者樹是每個內部節點代表兩個孩子較小者的二元選擇樹，根保存全體最小值。winner 是鍵較小的紀錄；比賽發生在兄弟之間，X被放到父位置表示X獲勝。

### 觀念講解

這裡的內部節點是比賽結果，葉是各run的當前候選。相同值可以重複存在，如兩個9，必須以run ID決定穩定的勝者，而非刪除重複紀錄。這與BST的唯一鍵規則不同，也與heap每份紀錄只存一個位置的表示不同。

<a id="pdf-p-80"></a>
## 5-2 PDF p. 48｜輸出一筆後只更新一條路（連續頁 80）

來源：[原 PDF 第 48 頁](../../raw/pdfs/CH5-2_2026.pdf#page=48) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

輸出6後，第4條run補入15。葉候選變10,9,20,15,8,9,90,17；第4葉的父結果由6變15，上一層由6變9，根由6變8。下一筆輸出為8。

### 觀念講解

只重比三場：20對15→15；9對15→9；9對右半既有8→8。沒有變動的右半不用重算，這就是保留樹的價值。8個候選的樹共有4層但更新3場比較，說明前頁層數和比較次數要分清。

<a id="pdf-p-81"></a>
## 5-2 PDF p. 49｜loser tree：內部保存敗者（連續頁 81）

來源：[原 PDF 第 49 頁](../../raw/pdfs/CH5-2_2026.pdf#page=49) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

敗者樹可由勝者樹轉換。圖把總冠軍6額外放索引0；內部1..7依序保存8,9,17,10,20,9,90。葉為各run候選10,9,20,6,8,9,90,17。右圖run7後續資料改畫100、110，與前頁95、99不同。

### 觀念講解

以第4葉6追蹤：它先勝20，再勝左半9，最後勝右半8；這三位敗者分別留在沿途內部節點，6存總冠軍欄。補入新首值後，新候選依次與沿途舊敗者比較，較小者繼續上行。這些內部值不是一般父子排序，不能用BST或heap規則解讀；前後圖run7的尾值不同不影響目前首值90的比賽。

<a id="pdf-p-82"></a>
## 5-2 PDF p. 50｜選擇樹合併的複雜度（連續頁 82）

來源：[原 PDF 第 50 頁](../../raw/pdfs/CH5-2_2026.pdf#page=50) · [Wiki 來源](../../wiki/sources/src-20261110-ds-ch5-2.md)

### 中文翻譯

使用勝者樹合併：層數 ⌈log2 K⌉+1；重整時間 O(log2 K)；合併時間 O(n log2 K)。本頁是 PDF 最後一頁，標題為 Selection Trees (6/7)，未附(7/7)。

### 觀念講解

K 是run數，n是所有run合計輸出紀錄數。先建樹 O(K)，之後每筆只沿一條高 O(log K) 的路更新，總計更完整可寫 O(K+n log K)（K≥2）。K=1 時直接輸出即可 O(n)，不能因 log1=0 說成本0。run耗盡可用大於所有合法鍵的哨兵或顯式耗盡旗標。PDF在本頁結束，不自行假造缺少的第7張。

## 參考文獻

### 已使用並納入 Wiki

- [5-1 原始 PDF](../../raw/pdfs/CH5-1-2026.pdf)：主要來源：32頁全部閱讀；作者與發布日未知，PDF屬性Author=Gary不逕認為作者。
- [5-2 原始 PDF](../../raw/pdfs/CH5-2_2026.pdf)：主要來源：50頁全部閱讀；講義備忘稿未包含於PDF。
- [Gordon College｜Threaded Binary Trees](https://www.cs.gordon.edu/courses/cs321/lectures/threaded.html)：2026-11-10有限閱讀 I.A–F；引線、header、後繼與攤銷分析。
- [Oregon State｜Priority Queue and Binary Heap](https://web.engr.oregonstate.edu/~huanlian/algorithms_course/1-datastructures/pq_heap.html)：有限閱讀 Operations、Non-Heap Implementations、Binary Heap as Trees、Array indexing；修正唯一實作誤述。
- [Cornell CS312 Lecture 25](https://www.cs.cornell.edu/courses/cs312/2007sp/lectures/lec25.html)：有限閱讀 Priority queues、Binary heaps 與 Prefix Codes 的full用語；未匯入Huffman其餘內容。

[外部實際閱讀範圍與查證紀錄](../../wiki/sources/web-20261110-trees-verification.md)。外部連結需連網。

### 延伸閱讀／待匯入

其他章節、影片、原始簡報備忘稿未匯入，不作已讀證據。

## 進度與限制

82頁文字與影像全部讀取；程式教學模型另有測試，不等同原頁缺依賴片段的原生C編譯。完整操作驗收見 [交付紀錄](../../teaching/data-structures/chapter-5/delivery.md)。
