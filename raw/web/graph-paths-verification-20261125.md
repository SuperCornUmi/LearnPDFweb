# 最短路徑與活動網路：外部有限查證

查閱日：2026-11-25。以下為來源紀錄與代理轉述，未完整匯入各課程，未上傳使用者PDF。

1. Cornell CS2110，23. Shortest Paths：<https://courses.cs.cornell.edu/courses/cs2110/2026sp/lectures/lec23/>。作者未單獨列明。實際閱讀 Weighted Graphs、Dijkstra’s Invariant（至 Coding 前），核對非負邊及最小暫定距離的定案條件；未採用Java實作與練習。
2. Jessica Su，Stanford CS161 Lecture13：<https://web.stanford.edu/class/archive/cs/cs161/cs161.1168/lecture13.pdf>。共7頁，僅閱讀PDF pp.1–2中1.1.1、1.1.2；核對Floyd的中繼點集合、二選一遞迴與O(n³)。未採用路徑矩陣及後續貪婪章節。
3. Russell C. Bjork，Gordon CS321 Graphs and Networks，頁面修訂1999-11-10：<https://cs.gordon.edu/courses/cs321/lectures/graphs.html>。僅閱讀IV.D活動排序、IV.E活動排程（網頁D/E節）；核對零入度消除與AOE前推max、後推min、零浮時。未匯入其他章節與偽碼。

三個來源只支援上述條件。原六點矩陣、三點Floyd例、九點AOE及所有數值來自CH6-2_2026.pdf，逐步重算是代理推導，不歸為外部來源的例子。
