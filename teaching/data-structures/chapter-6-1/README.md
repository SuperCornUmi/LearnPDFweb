# 資料結構第六章（6-1）維護說明

統一標準1.1；60頁、20張精簡簡報及講稿。來源只包含本次CH6-1_2026.pdf，未擴充成未提供的6-2。網站單元ID為`data-structures/chapter-6-1`，後續6-2可獨立註冊。

## 重建

在專案根目錄依序執行：

```text
python teaching/data-structures/chapter-6-1/check_models.py
python teaching/data-structures/chapter-6-1/build.py
```

`author_content.py`是逐頁原稿，build會生成content.json；`config.json`和`slides.json`分別維護來源與簡報／講稿。修改前先檢查使用者是否另改過輸出，避免用重建覆蓋人工作品。`model-data.json`由原圖模型生成，供網站互動使用，仍以原PDF為證據。

`check_c.py`用GCC將`traversal_harness.c`編譯至work後執行。此檔保留DFS/BFS核心，補上本地型別、建圖及佇列；並非缺失的第四章原函式庫。`c-results.json`記錄實際編譯器／旗標／輸出。

初次建立用的prepare.py、write_wiki.py、integrate.py、finalize_files.py會寫設定／共享頁面，日常維護不用重跑。Wiki證據、標準與教材變更需先核對，再同步輸出。

## 資產與驗收

原PDF保存raw/pdfs，雜湊與原路徑在raw/metadata。work/src-20261110-ds-ch6-1保存分頁文字、JPEG、聯絡表、讀取核對紀錄與Chrome驗證截圖；extract.py使用pypdf/Pillow/Poppler可重建WebP。網站封面是自製cover-1.svg。

`website/graph-diagrams.js`使用本單元模型資料，提供DFS/BFS、刪點及MST追蹤；共享app只增加圖解分派，其他章節資料未重建。下載沿用本機Blob方式，實體Markdown也可直接開啟。

瀏覽器驗證腳本在work資料夾的check-browser.cjs、check-paths.cjs；需Playwright與Chrome。完整驗收與已知限制見[delivery.md](delivery.md)，輸入雜湊與實際驗證紀錄見[manifest.json](manifest.json)。
