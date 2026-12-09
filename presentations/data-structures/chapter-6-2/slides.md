# 資料結構第六章（6-2）：最短路徑、拓樸排序與關鍵路徑｜精簡簡報

[完整教材](../../../notes/data-structures/chapter-6-2.md)，依主題合併原頁。

## 投影片 1｜6-2：路線成本與活動工期

- Dijkstra：單源最短距離
- Floyd：全點對距離
- 拓樸排序 → AOE前推／後推 → 關鍵活動

依據：6-2 PDF pp. 1–2；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-1)。

## 投影片 2｜暫定距離不等於已定案

- cost[i][j]是直接邊；dist[w]是目前最佳來源成本
- found[w]表示最短距離已定案
- 1000是例題哨兵；5對來源0不可達

依據：6-2 PDF pp. 3–5；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-3)。

## 投影片 3｜Dijkstra六點追蹤

- 選2後：dist[3]=10+15=25
- 選3後：dist[1]=25+20=45
- 同距離按索引：1再4；終態[0,45,10,25,45,∞]

依據：6-2 PDF pp. 4–8；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-4)。

## 投影片 4｜choose與主程式的不變量

- choose挑未定案的最小dist頂點
- 非負邊保證定案安全
- 矩陣版O(n²)，需檢查無候選與∞加法

依據：6-2 PDF pp. 7–9；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-7)。

## 投影片 5｜負環：路線成本沒有下界

- 0→1成本1，1→0成本−2，1→2成本1
- 每繞0→1→0一輪減1
- −∞是無下界，沒有有限路線達到−∞

依據：6-2 PDF pp. 10–10；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-10)。

## 投影片 6｜Floyd：逐次開放中繼點

- A⁻¹=cost，依序A⁰到Aⁿ⁻¹
- min（不經k，i→k加k→j）
- k是階段索引，放最外層

依據：6-2 PDF pp. 11–12；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-11)。

## 投影片 7｜三點例的完整終態

- k=0：2→0→1得到7
- k=1：0→1→2得到6
- k=2：1→2→0得到5；矩陣[0,4,6]／[5,0,2]／[3,7,0]

依據：6-2 PDF pp. 13–14；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-13)。

## 投影片 8｜AOV：先修關係的合法全序

- 活動在頂點，箭頭表依賴
- 每條u→v必須u先於v
- 多個就緒點可任選，因此序列通常不唯一

依據：6-2 PDF pp. 15–18；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-15)。

## 投影片 9｜拓樸排序：零入度堆疊

- count初值[0,1,1,1,3,2]
- 輸出0後棧[3,2,1]，頂端在左
- 最後0,3,2,5,1,4；O(n+e)

依據：6-2 PDF pp. 19–23；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-19)。

## 投影片 10｜AOV與AOE不要混淆

- AOV頂點＝活動；邊＝先後關係
- AOE邊＝活動與工期；頂點＝完成事件
- 事件必須等所有入邊活動完成

依據：6-2 PDF pp. 24–25；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-24)。

## 投影片 11｜最少工期來自最長依賴鏈

- 兩條關鍵路：0→1→4→6→8、0→1→4→7→8
- 工期分別6+1+9+2與6+1+7+4，皆18
- 只縮短其中獨有活動，另一條仍可能卡住工期

依據：6-2 PDF pp. 26–27；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-26)。

## 投影片 12｜四種時間的索引

- E/L：事件最早／最晚時間，索引頂點
- early(a)=E[尾端]
- late(a)=L[頭端]−duration；浮時late−early

依據：6-2 PDF pp. 28–29；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-28)。

## 投影片 13｜前推取max：等全部前驅

- E[j]=max(E[i]+工期)
- E[4]=max(6+1,4+1)=7
- E[8]=max(16+2,14+4)=18

依據：6-2 PDF pp. 30–34；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-30)。

## 投影片 14｜後推取min：滿足全部期限

- L[8]=18，按反向拓樸順序
- L[4]=min(16−9,14−7)=7
- 原圖出度控制就緒；反向鏈回傳期限

依據：6-2 PDF pp. 35–37；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-35)。

## 投影片 15｜十一活動表：零浮時是關鍵

- E=[0,6,4,5,7,7,16,14,18]
- L=[0,6,6,8,7,10,16,14,18]
- 零浮時a0,a3,a6,a7,a9,a10

依據：6-2 PDF pp. 38–39；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-38)。

## 投影片 16｜比較演算法先看問題與條件

- MST最小化整棵樹；Dijkstra最小化來源到各點
- Floyd開放中繼點做min；拓樸排序消依賴
- AOE前推max、後推min；本例兩關鍵路工期18

依據：6-2 PDF pp. 1–39；[逐頁講解](../../../notes/data-structures/chapter-6-2.md#pdf-p-1)。

