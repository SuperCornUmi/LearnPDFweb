from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[3]
for n,part,sub in [(1,'5-1','樹的表示 · 二元樹性質 · 走訪'),(33,'5-2','引線樹 · Heap · BST · 選擇樹')]:
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1050" viewBox="0 0 1400 1050"><rect width="1400" height="1050" fill="#f8f7ed"/><path d="M80 90H1320" stroke="#1d7d6c" stroke-width="5"/><g font-family="Microsoft JhengHei, sans-serif" fill="#173849"><text x="100" y="190" font-size="24" letter-spacing="5">DATA STRUCTURES / CHAPTER 05</text><text x="100" y="330" font-size="82" font-weight="bold">資料結構 · 樹</text><text x="100" y="408" font-size="34">{part}　{sub}</text></g><g fill="none" stroke="#a1bfb0" stroke-width="5"><path d="M700 550L470 700L340 870M470 700L570 870M700 550L940 700L820 870M940 700L1080 870"/></g><g fill="#e4efe6" stroke="#1d7d6c" stroke-width="3">{''.join(f'<circle cx="{x}" cy="{y}" r="40"/>' for x,y in [(700,550),(470,700),(940,700),(340,870),(570,870),(820,870),(1080,870)])}</g><text x="100" y="985" fill="#587a6c" font-family="Microsoft JhengHei,sans-serif" font-size="22">知識課堂　／　自製學習封面　·　對應 {part} 原 PDF p.1</text></svg>'''
 (R/f'website/assets/data-structures-ch5/cover-{n}.svg').write_text(svg,encoding='utf-8')
p=R/'wiki/index.md';t=p.read_text(encoding='utf-8')
entry='''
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
'''
if '## 資料結構第五章' not in t:p.write_text(t+'\n'+entry,encoding='utf-8')
p=R/'wiki/overview.md';t=p.read_text(encoding='utf-8').replace('updated: 2026-11-05','updated: 2026-11-10').replace('tags: [線性代數, 組合語言]','tags: [線性代數, 組合語言, 資料結構]').replace('src-20261105-assembly-ch8, web-20261105-microsoft-masm-procedures]','src-20261105-assembly-ch8, web-20261105-microsoft-masm-procedures, src-20261110-ds-ch5-1, src-20261110-ds-ch5-2, web-20261110-trees-verification]').replace('目前已匯入 3 份 PDF，共 290 頁','目前已匯入 5 份 PDF，共 372 頁')
if '## 資料結構第五章新增範圍' not in t:t+='''

## 資料結構第五章新增範圍

[資料結構](topics/資料結構.md)第五章整合5-1的32頁與5-2的50頁，完成82頁逐頁翻譯講解、23張簡報與講稿，以及走訪、heap上濾與引線插入圖解。兩份原檔獨立保存、來源頁碼獨立引用；閱讀頁33對應5-2 p.1。

主要結論：走訪順序由V的位置與堆疊／佇列決定（[5-1](sources/src-20261110-ds-ch5-1.md)，PDF pp.24–32）；heap與BST及選擇樹各維持不同不變量，須依操作需求選擇（[5-2](sources/src-20261110-ds-ch5-2.md)，PDF pp.24–50）。PQ非heap唯一實作、原碼配置疑點及用語差異已列來源勘誤。

缺口：原始備忘稿、堆疊／佇列依賴與平衡樹完整演算法未提供；原頁C片段未原生編譯，模型測試不能替代該驗證。外部三個大學頁面只採已讀段落。
'''
p.write_text(t,encoding='utf-8')
p=R/'wiki/concepts/堆疊框架與呼叫慣例.md';t=p.read_text(encoding='utf-8')
if '資料結構第五章' not in t:t+='\n\n## 跨課程連結\n\n[資料結構第五章](../topics/資料結構.md)的[樹走訪](樹的表示與走訪.md)以顯式堆疊模擬遞迴，對照尚未完成的呼叫工作；不把本頁特定x86框架套成所有語言實作。\n'
p.write_text(t,encoding='utf-8')
diagrams='''# 資料結構第五章｜圖解與追蹤

[網站互動](../../../index.html#/data-structures/chapter-5/diagrams/) · [完整教材](../../../notes/data-structures/chapter-5.md)

## 算術樹的同形四序

```text
          +
        /   \\
       *     E
     /   \\
    *     D
   / \\
  /   C
 / \\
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
'''
p=R/'presentations/data-structures/chapter-5/diagrams.md';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(diagrams,encoding='utf-8')
for path,title in [('README.md','資料結構第五章'),('website/README.md','資料結構第五章')]:
 p=R/path;t=p.read_text(encoding='utf-8')
 if 'data-structures/chapter-5' not in t:t+=f'\n\n## {title}\n\n新增5-1、5-2整合單元：82頁、23張簡報；來源頁碼按原檔獨立保留。教材與重建說明見 '+('[teaching/data-structures/chapter-5](teaching/data-structures/chapter-5/README.md)' if path=='README.md' else '[重建說明](../teaching/data-structures/chapter-5/README.md)')+'。\n'
 p.write_text(t,encoding='utf-8')
