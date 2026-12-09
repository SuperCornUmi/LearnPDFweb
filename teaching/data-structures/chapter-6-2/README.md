# 第六章6-2：來源、重建與維護

[逐頁教材](../../../notes/data-structures/chapter-6-2.md) · [網站](../../../index.html#/data-structures/chapter-6-2/pages/1) · [驗收](delivery.md)

本單元依統一標準1.1，來源為raw/pdfs/CH6-2_2026.pdf（39頁）。SHA-256與版本見manifest.json及raw/metadata/src-20261125-ds-ch6-2.json。作者、授課日未知，不使用PDF屬性猜測。原檔不可改寫。

- author_content.py：39頁翻譯／具體講解與可選補充的維護原稿；執行後產生content.json，勿只修改生成檔。
- config.json：獨立單元與來源／下載／文獻／目錄設定。
- slides.json：16張簡報與對應講稿。prepare.py只供首次準備；後續修改JSON，不重跑覆寫手改。
- check_models.py：建立model-data.json並用獨立枚舉核對原例與邊界。
- algorithms_harness.c、check_c.py：原核心加型別、建圖及安全處理的C11整合測試，不等於原圖片片段可單獨編譯。
- build.py：從以上已核對資料生成notes、簡報／講稿、三份下載、lesson.json、網站腳本及manifest。
- write_wiki.py與integrate.py：首次整合工具；重建一般只需build.py，不覆寫使用者後續Wiki筆記。
- website/path-diagrams.js：新單元的Dijkstra/Floyd/拓樸/AOE互動，既有單元使用原圖解。

由專案根目錄依序執行（Python需pypdf、Pillow；擷取另需Poppler，測試另需GCC與Playwright）：

```text
python teaching/data-structures/chapter-6-2/check_models.py
python teaching/data-structures/chapter-6-2/check_c.py
python teaching/data-structures/chapter-6-2/build.py
node work/src-20261125-ds-ch6-2/check-browser.cjs
node work/src-20261125-ds-ch6-2/check-paths.cjs
python work/src-20261125-ds-ch6-2/check-files.py
python teaching/data-structures/chapter-6-2/build.py
```

最後一次build收錄實際驗證結果，不會自動執行或假造檢查。reading-progress.json記錄實際閱讀與視覺範圍。前一輪GitHub Pages的縮放排查與本次新增分開，未調整共用reader.css/styles.css、未部署。
