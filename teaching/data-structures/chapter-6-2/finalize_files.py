"""One-time final review corrections and factual delivery record."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[3]
def edit(p,fn):
 q=R/p;t=q.read_text(encoding='utf-8');u=fn(t)
 if u!=t:q.write_text(u,encoding='utf-8',newline='\n')
edit('teaching/data-structures/chapter-6-2/author_content.py',lambda t:t.replace('原頁結構（第二個typedef未給別名，是原稿宣告缺漏）：','原頁結構（第二個typedef未給別名，且右大括號後缺分號；下列轉錄補上分號便於辨讀，別名缺漏仍保留）：').replace('但換來源4時答案不同，測試亦分別檢查。','但換來源4時答案不同：矩陣版為[50,65,30,45,0,∞]，圖版為[85,50,65,30,0,∞]。這些為代理按兩組邊重算，測試亦分別檢查。'))
edit('website/path-diagrams.js',lambda t:t.replace('markerWidth="6" markerHeight="6"','markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12"').replace("${a.slack===0?'（關鍵）':''}</th>","${a.slack===0?'（關鍵）':''}<small style=\"display:block;font-weight:normal\">${a.u}→${a.v}，工期${a.duration}</small></th>"))
edit('wiki/sources/src-20261125-ds-ch6-2.md',lambda t:t.replace('p.19的typedef struct node沒有別名；','p.19的typedef struct node沒有別名且結尾缺分號；'))
for p in ['wiki/sources/src-20261110-ds-ch6-1.md','wiki/concepts/圖的DFS與BFS.md','wiki/comparisons/三種最小生成樹演算法.md']:
 edit(p,lambda t:t.replace('updated: 2026-11-10','updated: 2026-11-25'))
edit('wiki/overview.md',lambda t:t.replace('研究入口為[組合語言]','研究入口為[資料結構](topics/資料結構.md)、[組合語言]'))
append='''

## 資料結構第六章（6-2）

新增39頁、16張簡報及講稿，含Dijkstra、Floyd、拓樸排序及AOE雙向時間／關鍵活動互動；既有5、6-1保留。來源分歧、重建與實際驗收見[單元說明](../teaching/data-structures/chapter-6-2/README.md)。本機內容已整合，未推送或部署。
'''
edit('website/README.md',lambda t:t if '## 資料結構第六章（6-2）' in t else t+append)
results=R/'work/src-20261125-ds-ch6-2'
browser=json.loads((results/'browser-results.json').read_text(encoding='utf-8'));paths=json.loads((results/'path-results.json').read_text(encoding='utf-8'));files=json.loads((results/'file-results.json').read_text(encoding='utf-8'))
assert not browser['errors'] and not paths['errors'] and not files['errors']
validation='''操作與檔案驗收已完成，實際證據位於work/src-20261125-ds-ch6-2：

- browser-results.json：Chrome實測39張影像／原檔頁碼、自製封面、可選補充、程式碼；收合／展開保留頁碼與相對閱讀位置、偏好重載、獨立滾輪、目錄／搜尋、跳頁同步、鍵盤與放大均通過。
- 16張簡報連點不跳頂、按鈕位置穩定，講稿回鏈、鍵盤及全螢幕通過；39節筆記、Markdown切換、實際離線下載位元組及列印版面通過。
- Dijkstra兩版追蹤、Floyd精確終態、拓樸輸出、AOE兩方向時間及兩條關鍵路、回上一步與重設通過。
- 1882×960、1255×640、390×844、768×900的五種模式無文件橫向溢出；投影片未裁切，桌面原頁完整適高。截圖已人工檢視。手機程式區可水平捲動，長文字沿原閱讀區繼續向下閱讀。
- 五個舊單元頁面影像、圖解與簡報換張回歸通過；未改共用reader.css/styles.css。無JavaScript錯誤或失敗資源。
- path-results.json：/sample-repo/子路徑模擬59個本地資源全HTTP200，簡報及講稿實際下載內容一致；未連到外部伺服器部署。
- file-results.json：原檔雜湊、39頁對應、16組簡報／講稿、三份下載、Markdown連結與正式Wiki索引通過。
- reading-progress.json：39頁逐頁核對項目、文字／聯絡表／放大閱讀頁段，非僅檢查欄位非空。

初次瀏覽器測試的文獻卡片數預期漏算額外提醒卡，修正測試預期為6後全部通過；不是刪除文獻。GCC使用相對路徑避開Windows中文絕對路徑問題後通過。這些不作未修改原片段可編譯的宣稱。'''
edit('teaching/data-structures/chapter-6-2/delivery.md',lambda t:t.replace('操作驗收進行中；未以本段代替通過證據。完成後依work/src-20261125-ds-ch6-2的實際結果補記。',validation))
log='''

## [2026-11-25] ingest | 資料結構第六章（6-2）：最短路徑、拓樸排序與關鍵路徑

- 依AGENTS與統一標準1.1先讀索引／總覽／近期日誌與6-1教材。從Downloads複製CH6-2_2026.pdf至raw/pdfs，原檔／保存檔／metadata的SHA-256一致；來源src-20261125-ds-ch6-2，未知作者與授課／發布日不猜測。
- 完整讀取實體39頁，pypdf文字、39張Poppler JPEG／WebP、四張聯絡表與放大頁核對存work/src-20261125-ds-ch6-2；圖片式C程式、公式、Floyd與AOE表均另外視覺閱讀。逐頁實質核對項目保存reading-progress.json，無未讀頁段。
- 新增來源摘要、外部有限查證、最短路徑／鬆弛、拓樸／活動網路、MST／最短／關鍵路徑比較及多關鍵路縮工期問答。Cornell、Stanford、Gordon僅採指定已讀段落，紀錄raw/web與Wiki；未上傳私人PDF。更新索引、總覽、資料結構主題及6-1／DFS／MST的雙向連結。
- 完成39頁notes與網站翻譯／具體講解、16張簡報及逐張講稿、自製封面、四類狀態追蹤與關鍵活動圖。原矩陣4→2與圖4→3成本30分版本、原Floyd final中間表另給完整終態；列明負環語意、typedef缺漏、哨兵、n−2輪及count覆寫。原PDF不動，不補造未提供的遞移閉包程式。
- 模型以原六點兩版本／六來源、三點Floyd、120張非負圖及40張負邊DAG、64張四點DAG、兩組十五門課序列、全部AOE完整路線交叉驗算。C11／GCC在Wall/Wextra/Werror/pedantic下補齊版編譯執行通過，含不可達／0權／單點、環／孤立／空拓樸與十一浮時；修改範圍見c-results與harness，非原片段獨立編譯。
- Chrome實際驗收39張影像／來源頁碼、收合位置與偏好、連續獨立滾輪、頁碼同步／跳轉、目錄／搜尋、鍵盤／放大、16張連點位置／全螢幕、筆記／Markdown／實際下載與列印。四類互動終態及重設／上一步通過。
- 1882×960、1255×640、390×844、768×900各模式無文件橫向溢出或投影片裁切；截圖已檢視。五個既有單元頁面、圖解、簡報回歸通過，無瀏覽器錯誤。/sample-repo/模擬59個本地資源全200，簡報／講稿下載位元組一致；檔案連結、索引與雜湊健檢通過。
- 證據見work/src-20261125-ds-ch6-2的browser-results、path-results、file-results、reading-progress及teaching/data-structures/chapter-6-2的model-results、c-results、manifest、delivery。共用閱讀區樣式未變；原稿分歧及未附先備依賴保留限制。本機已整合，未推送、上傳或部署。
'''
edit('wiki/log.md',lambda t:t if '## [2026-11-25] ingest | 資料結構第六章（6-2）' in t else t+log)
print('Recorded actual validation and final review corrections')
