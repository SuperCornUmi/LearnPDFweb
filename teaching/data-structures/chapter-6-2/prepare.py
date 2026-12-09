from pathlib import Path
import json
U=Path(__file__).resolve().parent
M=dict(key='data-structures/chapter-6-2',course='data-structures',courseName='資料結構',courseTag='COMPUTER SCIENCE · GRAPHS',courseDescription='從樹與圖，理解資料的關係、走訪與最佳化。',unit='chapter-6-2',label='第六章（6-2）',number=6.2,title='最短路徑、拓樸排序與關鍵路徑',english='Shortest Paths, Topological Sort and Critical Paths',pdf='raw/pdfs/CH6-2_2026.pdf',assetBase='website/assets/data-structures-ch6-2/',sourceWiki='wiki/sources/src-20261125-ds-ch6-2.md',sourceId='src-20261125-ds-ch6-2',downloads='website/downloads/data-structures-ch6-2',script='website/lessons/data-structures-ch6-2.js',diagrams='graph-paths',expectedPages=39,sources=[dict(id='src-20261125-ds-ch6-2',pdf='raw/pdfs/CH6-2_2026.pdf',pages=39)],groups=[['單源最短路徑',1,8],['全點對最短路徑',9,14],['AOV與拓樸排序',15,23],['AOE與關鍵路徑',24,29],['前推與後推',30,39]],references=[
 dict(title='資料結構6-2原始PDF',url='raw/pdfs/CH6-2_2026.pdf',detail='39頁完整核對；作者與授課／發布日未知，保留原稿分歧'),
 dict(title='Cornell CS2110｜Shortest Paths',url='https://courses.cs.cornell.edu/courses/cs2110/2026sp/lectures/lec23/',detail='2026-11-25僅Weighted Graphs與Dijkstra’s Invariant；核對非負邊與定案條件，未採Java實作'),
 dict(title='Stanford CS161｜Lecture13',url='https://web.stanford.edu/class/archive/cs/cs161/cs161.1168/lecture13.pdf',detail='Jessica Su；僅PDF pp.1–2的1.1.1／1.1.2，Floyd子問題與遞迴；未完整匯入'),
 dict(title='Gordon CS321｜Graphs and Networks',url='https://cs.gordon.edu/courses/cs321/lectures/graphs.html',detail='Russell C. Bjork；僅D/E活動排序與排程段落，核對依賴及max/min；查閱2026-11-25'),
 dict(title='第六章6-1：先備圖表示與走訪',url='wiki/sources/src-20261110-ds-ch6-1.md',detail='既有本機教材；MST與本單元最短路徑的目標不同')],referenceNote='39頁全部對應，含圖片式程式與表。矩陣4→2及原圖4→3分開處理；Floyd原final表為中間階段。遞移閉包未提供完整程式，不補造。原碼與補齊的測試版分開；外部連結需連網。')
(U/'config.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')
S=[]
def slide(t,b,s,a,z):S.append(dict(number=len(S)+1,title=t,bullets=b.split('|'),speaker=s,pageStart=a,refs=f'{a}–{z}',sourceRefs=f'6-2 PDF pp. {a}–{z}'))
slide('6-2：路線成本與活動工期','Dijkstra：單源最短距離|Floyd：全點對距離|拓樸排序 → AOE前推／後推 → 關鍵活動','教學目的：先區分兩類目標。講解順序：回顧6-1走訪與MST，再指出本份39頁由成本最小轉向專案最長依賴。易錯處：本份從最短路徑直接開始，沒有另加原PDF封面或目錄頁。',1,2)
slide('暫定距離不等於已定案','cost[i][j]是直接邊；dist[w]是目前最佳來源成本|found[w]表示最短距離已定案|1000是例題哨兵；5對來源0不可達','教學目的：能讀陣列。依次說明0→1初值50與繞路45；0→3無直接邊但仍可達。易錯處：不把found當路徑清單，不把1000當合法成本上限。',3,5)
slide('Dijkstra六點追蹤','選2後：dist[3]=10+15=25|選3後：dist[1]=25+20=45|同距離按索引：1再4；終態[0,45,10,25,45,∞]','教學目的：重算兩次有效鬆弛。逐項比較60與45所以4不改。易錯處：矩陣4→2與圖4→3是原稿差異，來源0結果相同不代表兩圖等價。',4,8)
slide('choose與主程式的不變量','choose挑未定案的最小dist頂點|非負邊保證定案安全|矩陣版O(n²)，需檢查無候選與∞加法','教學目的：由程式區塊看輸入輸出。解釋嚴格小於的同分行為，再談初始化、定案、鬆弛。易錯處：原n−2輪可能留下found為FALSE的點；安全版另有停止條件，與原碼分開。',7,9)
slide('負環：路線成本沒有下界','0→1成本1，1→0成本−2，1→2成本1|每繞0→1→0一輪減1|−∞是無下界，沒有有限路線達到−∞','教學目的：分清負邊與負環。列2,1,0,−1序列。易錯處：僅相關可達負環影響該起終點對；反覆路線與簡單路徑語意不同。',10,10)
slide('Floyd：逐次開放中繼點','A⁻¹=cost，依序A⁰到Aⁿ⁻¹|min（不經k，i→k加k→j）|k是階段索引，放最外層','教學目的：推導二選一，不背三層迴圈。解釋上標不是次方，兩段使用上一階段。易錯處：原文字序列漏A¹；負環不能用有限距離解讀。',11,12)
slide('三點例的完整終態','k=0：2→0→1得到7|k=1：0→1→2得到6|k=2：1→2→0得到5；矩陣[0,4,6]／[5,0,2]／[3,7,0]','教學目的：讓三輪各有一筆有效更新。易錯處：原final distance只畫到k=0，真正結束還有兩輪；更新條件是候選<舊值，原p.13提問順序不能照抄。',13,14)
slide('AOV：先修關係的合法全序','活動在頂點，箭頭表依賴|每條u→v必須u先於v|多個就緒點可任選，因此序列通常不唯一','教學目的：以十五課圖說明C7必等C3和C6，C9等C7和C8。易錯處：前驅可含間接路徑，入度只數直接入邊；有環便不存在拓樸全序。',15,18)
slide('拓樸排序：零入度堆疊','count初值[0,1,1,1,3,2]|輸出0後棧[3,2,1]，頂端在左|最後0,3,2,5,1,4；O(n+e)','教學目的：用count下降解釋5為何在1前輸出。依次演示3後[2,1]、2後[5,1]、1後[4]。易錯處：count就緒後改作棧鏈，重跑須重建；型別原片段缺別名。',19,23)
slide('AOV與AOE不要混淆','AOV頂點＝活動；邊＝先後關係|AOE邊＝活動與工期；頂點＝完成事件|事件必須等所有入邊活動完成','教學目的：先對應物件再帶數字。用v4等a3和a4的匯合說明。易錯處：AOE假設DAG及足夠平行資源，原例沒有工期單位。',24,25)
slide('最少工期來自最長依賴鏈','兩條關鍵路：0→1→4→6→8、0→1→4→7→8|工期分別6+1+9+2與6+1+7+4，皆18|只縮短其中獨有活動，另一條仍可能卡住工期','教學目的：解開最少與最長表面矛盾。比較15與16的非關鍵路，指出平行可提早做完支線但不能跳過依賴。',26,27)
slide('四種時間的索引','E/L：事件最早／最晚時間，索引頂點|early(a)=E[尾端]|late(a)=L[頭端]−duration；浮時late−early','教學目的：避免把邊編號與點編號混用。以a8:5→7(4)算early=7、late=14−4=10、浮時3。易錯處：early不是完成時間，浮時不是工期。',28,29)
slide('前推取max：等全部前驅','E[j]=max(E[i]+工期)|E[4]=max(6+1,4+1)=7|E[8]=max(16+2,14+4)=18','教學目的：追蹤0,3,5,2,1,4,7,6,8。先給7的11只是候選，須等4提供14才定案。易錯處：時間更新每條邊都做，不能只在入度變0時才做。',30,34)
slide('後推取min：滿足全部期限','L[8]=18，按反向拓樸順序|L[4]=min(16−9,14−7)=7|原圖出度控制就緒；反向鏈回傳期限','教學目的：說清兩種合法寫法：原出鏈逆拓樸，或反向鏈配原出度。易錯處：後推count不能沿用前推；反向箭頭只表示傳值，不是活動改方向。',35,37)
slide('十一活動表：零浮時是關鍵','E=[0,6,4,5,7,7,16,14,18]|L=[0,6,6,8,7,10,16,14,18]|零浮時a0,a3,a6,a7,a9,a10','教學目的：逐邊用兩張事件表重做活動表，至少示範a4與a6。易錯處：端點E=L不足以單獨判該邊關鍵，仍要扣工期。',38,39)
slide('比較演算法先看問題與條件','MST最小化整棵樹；Dijkstra最小化來源到各點|Floyd開放中繼點做min；拓樸排序消依賴|AOE前推max、後推min；本例兩關鍵路工期18','教學目的：回到學習地圖。用圖解模式重播各狀態，再回逐頁程式看為何成立。保留原矩陣／圖差異及未提供遞移閉包的限制，不把外部查證當新增原講義。',1,39)
(U/'slides.json').write_text(json.dumps(S,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared',len(S),'slides')
