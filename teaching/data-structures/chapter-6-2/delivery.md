# 資料結構6-2｜交付與驗收

標準1.1，單元data-structures/chapter-6-2，製作日期2026-11-25。來源src-20261125-ds-ch6-2，原名CH6-2_2026.pdf，39頁完整閱讀。SHA-256：`2269ec5ca50fcd45ad3f3ebc1865fabdda0c37be4e4fd7c3f75d83239e7c2f2d`；保存原檔及輸入雜湊見metadata與manifest。

[網站入口](../../../index.html#/data-structures/chapter-6-2/pages/1) · [39頁notes](../../../notes/data-structures/chapter-6-2.md) · [16張簡報](../../../presentations/data-structures/chapter-6-2/slides.md) · [逐張講稿](../../../presentations/data-structures/chapter-6-2/speaker-notes.md) · [圖解](../../../presentations/data-structures/chapter-6-2/diagrams.md)

## 內容與證據

- 39頁逐頁實質翻譯、觀念講解、必要補充與來源頁碼；圖片式程式、Floyd矩陣、AOE十一活動及雙向表皆保留。自製封面對應原p.1提問，不造成頁碼位移。
- 原矩陣4→2與圖4→3成本30分歧分別保留；Floyd原final表只是k=0，完整終態另外重算。typed結構缺別名、choose邊界、n−2輪與count覆寫均列明。
- Wiki新增來源、有限外部查證、最短路徑、活動網路、三類目標比較與縮工期問答；更新索引、總覽、資料結構主題與6-1交叉連結。外部Cornell／Stanford／Gordon只讀指定段落，實際範圍見來源頁，未完整匯入課程。
- 原生C測試為補齊版：新增標頭、型別、建圖及錯誤回傳；Dijkstra採n輪並檢查不可達，Floyd避免∞加法；保留count作堆疊核心。GCC C11、Wall/Wextra/Werror/pedantic編譯與執行通過，範圍見c-results.json。
- 模型通過原圖／矩陣六個來源、不可達、同分、三點Floyd每階段、120張非負圖與40張含負邊DAG、64張四點DAG及環／孤立點；AOE每個事件E/L與十一浮時由完整路線獨立枚舉交叉核對。詳見model-results.json。

## 網站驗收

操作與檔案驗收已完成，實際證據位於work/src-20261125-ds-ch6-2：

- browser-results.json：Chrome實測39張影像／原檔頁碼、自製封面、可選補充、程式碼；收合／展開保留頁碼與相對閱讀位置、偏好重載、獨立滾輪、目錄／搜尋、跳頁同步、鍵盤與放大均通過。
- 16張簡報連點不跳頂、按鈕位置穩定，講稿回鏈、鍵盤及全螢幕通過；39節筆記、Markdown切換、實際離線下載位元組及列印版面通過。
- Dijkstra兩版追蹤、Floyd精確終態、拓樸輸出、AOE兩方向時間及兩條關鍵路、回上一步與重設通過。
- 1882×960、1255×640、390×844、768×900的五種模式無文件橫向溢出；投影片未裁切，桌面原頁完整適高。截圖已人工檢視。手機程式區可水平捲動，長文字沿原閱讀區繼續向下閱讀。
- 五個舊單元頁面影像、圖解與簡報換張回歸通過；未改共用reader.css/styles.css。無JavaScript錯誤或失敗資源。
- path-results.json：/sample-repo/子路徑模擬59個本地資源全HTTP200，簡報及講稿實際下載內容一致；未連到外部伺服器部署。
- file-results.json：原檔雜湊、39頁對應、16組簡報／講稿、三份下載、Markdown連結與正式Wiki索引通過。
- reading-progress.json：39頁逐頁核對項目、文字／聯絡表／放大閱讀頁段，非僅檢查欄位非空。

初次瀏覽器測試的文獻卡片數預期漏算額外提醒卡，修正測試預期為6後全部通過；不是刪除文獻。GCC使用相對路徑避開Windows中文絕對路徑問題後通過。這些不作未修改原片段可編譯的宣稱。

## 限制與未讀

本份39頁無未讀。六點原圖與矩陣的意圖無法確認，保留兩版；原n−2輪片段與安全教學版分開。遞移閉包完整演算法、原第四章依賴與資源容量排程未提供，不冒充已完成。作者及授課日未知。沿用原閱讀版面；本機修改不代表已推送或部署。
