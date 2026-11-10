"""Persist source evidence and reusable concepts before generating teaching outputs."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[3]
def w(p,t):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding='utf-8')
def front(title,kind,ids,status='reviewed'):
 return f'---\ntitle: "{title}"\ntype: {kind}\ncreated: 2026-11-10\nupdated: 2026-11-10\nstatus: {status}\ntags: [資料結構, 樹]\nsource_ids: [{", ".join(ids)}]\n'
ids=['src-20261110-ds-ch5-1','src-20261110-ds-ch5-2'];ext='web-20261110-trees-verification'
for i,name,count in [(1,'CH5-1-2026.pdf',32),(2,'CH5-2_2026.pdf',50)]:
 sid=ids[i-1];meta=json.loads((R/'raw/metadata'/f'{sid}.json').read_text(encoding='utf-8'))
 points=('''- 樹是非空有限節點集合，以根及不相交子樹遞迴定義；根層為1。（PDF pp.2–6）
- 左子右兄弟以固定兩個指標表達多叉樹，右鏈表示兄弟而非原樹孩子。（PDF pp.7–11）
- 二元樹允許空樹；第i層最多2^(i−1)，深度k最多2^k−1。（PDF pp.12–14）
- 非空二元樹n0=n2+1，可由兩種邊數計數消去n1。（PDF pp.15–16）
- 本講義full指每層填滿；complete按層編號連續；陣列對稀疏樹可能浪費空間。（PDF pp.17–23）
- 中序、前序、後序與層序保留同一運算式樹，堆疊與佇列控制不同順序。（PDF pp.24–32）''' if i==1 else '''- copy配置新節點；equal同時比較形狀與資料；後序求值讓孩子先產出結果。（PDF pp.2–9）
- n節點有n+1個空子欄，轉為中序引線並以旗標／header辨識邊界。（PDF pp.10–19）
- 右插入分「原右欄為引線」與「原右欄為子樹」，後者須修正後繼的左引線。（PDF pp.20–23）
- heap結合完全形狀與父子偏序，插入上濾、刪根下濾各O(log n)。（PDF pp.24–32）
- BST採整棵左右子樹的範圍條件，搜尋、插入、刪除依高度O(h)，不保證一般情況的最壞O(log n)。（PDF pp.33–44）
- 選擇樹保留run首值的比賽結果，一次換葉重整O(log K)，合併O(n log K)。（PDF pp.45–50）''')
 err=('''- p.17 full用語與部分現代教材不同，教材保留原定義並對照perfect；不是默改原文。
- p.20 RightChild段尾誤寫left child；稀疏樹的n需區分實際節點數與槽位上界。
- p.21 配圖為左斜索引1,2,4,8；最壞2^k−1對應右斜，不把上界當圖中精確索引。
- p.22 結構宣告缺node別名；pp.26–31的字元圖與%d顯示格式不同；堆疊／佇列函式依賴未提供。
- 原小節(6/9)、(7/9)先於(4/9)、(5/9)，程式層序先於概念層序；保留實體頁序。''' if i==1 else '''- p.9標Satisfiability，但程式只對固定葉賦值求值，不是完整SAT求解。
- pp.22–23的If需改if，thread_pointer／threaded_pointer需統一。
- p.28「heap是唯一priority queue實作」錯誤，原表與外部大學教材均列多種實作。
- p.39標Insert但寫Search(74)，教材並列搜尋和插入情境。
- p.40 modified_search依賴未提供；PDF所說備忘稿未附。sizeof(node)被同名指標參數遮蔽，教學修正採sizeof *ptr。
- p.43隨機插刪平均界未交代模型，不推廣成任意更新序列的保證。
- p.45的⌈log2K⌉+1是含葉層數；初建需K−1比較，完整平衡樹每次更新約log2K場。
- p.49的run7尾值改100,110，前頁為95,99；當前候選90相同。p.50已為原PDF末頁，(7/7)未附。''')
 w(f'wiki/sources/{sid}.md',front(f'資料結構第五章 5-{i}：樹','source',[sid])+f'source_file: "raw/pdfs/{name}"\nauthors: []\npublished: null\ncoverage: "PDF pp.1–{count}，全部已讀，無未讀頁"\nextraction: "pypdf分頁文字、全部頁面影像與聯絡表；圖片程式另放大核對"\n---\n\n# 資料結構第五章 5-{i}：樹\n\n[索引](../index.md) · [原始PDF](../../raw/pdfs/{name}) · [整章教材](../../notes/data-structures/chapter-5.md) · [資料結構主題](../topics/資料結構.md)\n\n## 一句話摘要\n\n'+('建立樹、二元樹表示、性質與四種走訪。' if i==1 else '以二元樹處理複製與求值，並比較引線、heap、BST及選擇樹。')+'\n\n## 文件背景與來源\n\n課程投影片；使用者指定為資料結構第五章。作者未列，PDF屬性Author=Gary僅視為中繼資料，不逕認為作者；公開發布日未知。PDF建立日為2026-11-10，但不作授課／發布日。原文件標題CS235102 Data Structures。\n\nSHA-256：`'+meta['sha256']+'`。\n\n## 重點與方法\n\n'+points+'\n\n## 核對、勘誤與限制\n\n'+err+'\n\n上述修正為代理依原圖、型別解析及可重做步驟的教學核對，不改寫來源。程式片段依賴型別、巨集與容器操作，未宣稱原生C編譯通過。Poppler渲染提示Symbol／ArialUnicode替代，重要符號已以原頁影像及文字對照。\n\n## 相關知識與閱讀進度\n\n'+f'[另一份來源]({ids[1 if i==1 else 0]}.md) · [外部有限查證]({ext}.md) · [走訪](../concepts/樹的表示與走訪.md) · [資料結構比較](../comparisons/Heap與BST及選擇樹.md)。\n\n'+f'{count}頁均已讀；詳見逐頁教材。未附備忘稿、未提供章節與影片不在已讀範圍。')
external='''# 外部查證：樹、引線與優先佇列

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
'''
head=front('外部查證：樹、引線與優先佇列','source',[ext],'partial')+'source_file: "raw/web/trees-verification-20261110.md"\nauthors: []\npublished: null\ncoverage: "三個官方網頁指定段落，非完整課程"\nextraction: "網頁正文讀取"\n---\n\n'
w(f'wiki/sources/{ext}.md',head+external)
w('raw/web/trees-verification-20261110.md',external.replace('(../index.md)','(../../wiki/index.md)').replace('(../topics/資料結構.md)','(../../wiki/topics/資料結構.md)').replace('(src-20261110-ds-ch5-1.md)','(../../wiki/sources/src-20261110-ds-ch5-1.md)').replace('(src-20261110-ds-ch5-2.md)','(../../wiki/sources/src-20261110-ds-ch5-2.md)'))
w('wiki/topics/資料結構.md',front('資料結構：由樹到搜尋與合併','topic',ids+[ext])+'''---

# 資料結構：由樹到搜尋與合併

[索引](../index.md) · [網站第五章](../../index.html#/data-structures/chapter-5/pages/1) · [逐頁notes](../../notes/data-structures/chapter-5.md)

## 學習路線

1. [5-1來源](../sources/src-20261110-ds-ch5-1.md)：PDF pp.2–11的一般樹與左子右兄弟，pp.12–23的二元樹與表示，pp.24–32的走訪。
2. [5-2來源](../sources/src-20261110-ds-ch5-2.md)：PDF pp.2–9的複製／求值，pp.10–23的引線，pp.24–32的heap，pp.33–44的BST，pp.45–50的多路合併。

## 可重用觀念

- [樹的表示與走訪](../concepts/樹的表示與走訪.md)：結構與順序分開理解。
- [引線樹與中序後繼](../concepts/引線樹與中序後繼.md)：用旗標辨識子鏈與引線，插入修補前驅關係。
- [Heap、BST與選擇樹](../comparisons/Heap與BST及選擇樹.md)：依操作選擇結構。
- [為何後序求值不是SAT求解](../questions/後序求值與可滿足性有何不同.md)：固定賦值與存在量詞不同。

原文勘誤集中於兩份來源頁，逐頁講解也在對應頁明示。外部證據見[有限查證](../sources/web-20261110-trees-verification.md)。

## 與既有課程串連（代理綜合）

組合語言的[堆疊框架](../concepts/堆疊框架與呼叫慣例.md)可協助理解遞迴的未完成工作；本章5-1 pp.26–28把這些工作顯式化為中序堆疊，但未將特定x86配置當成C遞迴的通用規則。

## 範圍與缺口

82頁已完整讀取。先備的佇列／堆疊實作、原始備忘稿、AVL與紅黑樹完整演算法尚未匯入；PDF末頁未提供Selection(7/7)，不補造。程式模型測試與原生C編譯是不同驗證。
''')
w('wiki/concepts/樹的表示與走訪.md',front('樹的表示與走訪','concept',ids)+'''---

# 樹的表示與走訪

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [引線樹](引線樹與中序後繼.md)

## 結構定義與慣例

一般樹非空，二元樹允許空；二元樹左右有別。根在第1層，h為最大層數。節點度數只數孩子。來源：[5-1](../sources/src-20261110-ds-ch5-1.md)，PDF pp.2–6、12–13。

## 計數與表示

二元樹第i層至多2^(i−1)，h層至多2^h−1。以n=n0+n1+n2與n−1=n1+2n2相等，得到非空樹n0=n2+1。來源：同上，PDF pp.14–16。

1起算陣列父⌊i/2⌋、左2i、右2i+1。完全樹編號連續；稀疏樹需檢查空槽。左子右兄弟的右欄代表原樹兄弟。來源：同上，PDF pp.7–11、18–23。full在本講義指每層填滿，跨教材用語差異見[外部查證](../sources/web-20261110-trees-verification.md)。

## 順序及教學展開

VLR、LVR、LRV依V的位置命名前／中／後序。堆疊保存尚未拜訪祖先，佇列保留同層先後。一次中序每節點push/pop各一次，總O(n)，輔助O(h)。來源：同上，PDF pp.24–32。

代理教學展開：式(((A/B)*C)*D)+E的後序AB/C*D*E+讓運算元先就緒，故可用於[固定賦值求值](../questions/後序求值與可滿足性有何不同.md)；中序若無括號一般不能唯一還原樹。
''')
w('wiki/concepts/引線樹與中序後繼.md',front('引線樹與中序後繼','concept',[ids[1],ext])+'''---

# 引線樹與中序後繼

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [樹的走訪](樹的表示與走訪.md)

## 定義與證據

n節點有2n個子指標，實邊n−1，故n+1個空欄。左空欄存中序前驅，右空欄存後繼，旗標TRUE表示引線。來源：[5-2](../sources/src-20261110-ds-ch5-2.md)，PDF pp.10–14。

後繼：右欄為引線就直接跟隨；右欄為子樹，進右子後沿真正左子到底。header封閉首尾；本章採header左接資料根、右接自己的慣例。來源：同上，PDF pp.15–19；[Gordon有限查證](../sources/web-20261110-trees-verification.md)，I.B–E。

## 插入的可檢查推理

把X插在B右側時，X繼承B舊右欄及旗標，X左引線指B，B右欄改X並標真孩子。有舊右子樹時，中序第一個舊節點E的前驅由B變X，因此E.left要改X。來源：5-2，PDF pp.20–23；以上局部序列是代理依圖展開。

## 成本與限制

單次insucc最壞O(h)，整輪O(n)，額外走訪空間O(1)。不是把引線當孩子遞迴；插入後須同時驗證正向及反向順序。原碼If與型別拼字的修正記於來源頁。教材的header是哨兵，不存一般資料。
''')
w('wiki/comparisons/Heap與BST及選擇樹.md',front('Heap、BST與選擇樹的操作比較','comparison',[ids[1],ext])+'''---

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
''')
w('wiki/questions/後序求值與可滿足性有何不同.md',front('後序求值與可滿足性有何不同？','question',[ids[1]])+'''---

# 後序求值與可滿足性有何不同？

[索引](../index.md) · [資料結構](../topics/資料結構.md) · [走訪](../concepts/樹的表示與走訪.md)

後序求值接受一組已指定的葉真假值，算出整式真假；可滿足性問是否「存在」至少一組賦值使整式為真。[5-2](../sources/src-20261110-ds-ch5-2.md)，PDF pp.4–9。

原p.9函式先遞迴左右，再依運算子寫入value，沒有改變賦值或搜尋，因此標題Satisfiability function過於寬泛。這是依原碼行為的代理判讀。

代理驗算：對(x1∧¬x2)∨(¬x1∧x3)∨¬x3，指定T,F,T，得到(T∧T)∨(F∧T)∨F=T。存在此見證已足證此式可滿足，但單次回False不能證不可滿足。一般暴力法可列出m變數的2^m組，各組再以後序求值。原程式未包含枚舉與變數綁定介面，不宣稱它已實作暴力SAT。
''')
print('Persisted sources and reusable Wiki pages')
