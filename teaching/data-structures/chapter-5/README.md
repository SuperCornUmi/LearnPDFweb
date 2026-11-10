# 資料結構第五章：5-1＋5-2 整合教材

採用統一標準 **1.1**。兩份原始PDF各自保存，32＋50＝82頁；一個課程章節、23張簡報與講稿。來源頁碼始終依原檔，網站閱讀序號33對應5-2 PDF p.1。

## 編輯與重建

1. 在 `author_content.py` 維護逐頁翻譯與教學內容；`content.json` 為生成結果。
2. `config.json` 維護來源、章節群組與路徑；`slides.json` 維護23張內容、講稿、`pageStart`與`sourceRefs`。
3. 在專案根執行 `python teaching/data-structures/chapter-5/build.py`。產出 notes、簡報／講稿、下載、lesson.json、網站資料腳本與manifest。只用Python標準函式庫，建教材不需連網。
4. 模型驗證：`python teaching/data-structures/chapter-5/check_models.py`。它驗證演算法，**不是原頁C片段的原生編譯**。
5. 瀏覽器驗證：`node work/data-structures-ch5/check-browser.cjs` 與 `check-paths.cjs`；需本機Playwright及Chrome，工具路徑記在腳本內。截圖與結果在同一work資料夾。

`prepare.py`、`write_wiki.py`、`integrate.py`、`finalize_files.py`是本次初次匯入的建立腳本，會寫入編輯資料或共享檔案；日常內容維護請使用上述來源與build，不要無意重跑初始建立腳本。Wiki與使用者改寫須先核對再同步，不以重建掩蓋修訂。

## 來源與可重建資產

雜湊與原路徑在 `raw/metadata/src-20261110-ds-ch5-{1,2}.json`；原文限制及勘誤見兩份Wiki來源頁。分頁文字、全部原頁JPEG、聯絡表在 `work/data-structures-ch5/`，並保留 `extract.py`（使用pypdf、Pillow及Poppler）；網站WebP由此生成。原封面以 `cover-1.svg`、`cover-33.svg`取代。

`website/app.js`新增各頁`sourcePdf`／`sourcePage`／`sourceLabel`與第二封面支援，沒有合併原始PDF。新單元下載使用內嵌文字Blob支援file離線模式；實體Markdown仍保留相同內容。`website/tree-diagrams.js`提供四種走訪輸出、heap上濾樹形／陣列追蹤與引線插入圖解。

交付範圍、實際驗證及限制見 [delivery.md](delivery.md)；輸入SHA-256見 [manifest.json](manifest.json)。
