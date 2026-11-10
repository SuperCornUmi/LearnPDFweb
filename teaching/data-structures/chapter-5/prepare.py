"""Create chapter configuration and deck from reviewed editorial choices."""
from pathlib import Path
import json
U=Path(__file__).resolve().parent
M=dict(key='data-structures/chapter-5',course='data-structures',courseName='資料結構',courseTag='COMPUTER SCIENCE · TREES',courseDescription='從樹的表示與走訪，理解搜尋、優先權與多路合併。',unit='chapter-5',label='第五章（5-1＋5-2）',number=5,title='樹、堆積與搜尋',english='Trees, Heaps, Search and Selection',pdf='raw/pdfs/CH5-1-2026.pdf',assetBase='website/assets/data-structures-ch5/',sourceWiki='wiki/topics/資料結構.md',sourceId='src-20261110-ds-ch5-1',downloads='website/downloads/data-structures-ch5',script='website/lessons/data-structures-ch5.js',diagrams='trees',expectedPages=82,
 sources=[dict(id=f'src-20261110-ds-ch5-{i}',pdf='raw/pdfs/'+name,pages=count) for i,name,count in [(1,'CH5-1-2026.pdf',32),(2,'CH5-2_2026.pdf',50)]],
 groups=[['5-1 樹與表示',1,11],['二元樹性質',12,23],['走訪',24,32],['5-2 複製與邏輯求值',33,41],['引線樹',42,55],['Heap',56,64],['BST',65,76],['選擇樹',77,82]],
 references=[dict(title='5-1 原始 PDF',url='raw/pdfs/CH5-1-2026.pdf',detail='主要來源：32頁全部閱讀；作者與發布日未知，PDF屬性Author=Gary不逕認為作者'),dict(title='5-2 原始 PDF',url='raw/pdfs/CH5-2_2026.pdf',detail='主要來源：50頁全部閱讀；講義備忘稿未包含於PDF'),dict(title='Gordon College｜Threaded Binary Trees',url='https://www.cs.gordon.edu/courses/cs321/lectures/threaded.html',detail='2026-11-10有限閱讀 I.A–F；引線、header、後繼與攤銷分析'),dict(title='Oregon State｜Priority Queue and Binary Heap',url='https://web.engr.oregonstate.edu/~huanlian/algorithms_course/1-datastructures/pq_heap.html',detail='有限閱讀 Operations、Non-Heap Implementations、Binary Heap as Trees、Array indexing；修正唯一實作誤述'),dict(title='Cornell CS312 Lecture 25',url='https://www.cs.cornell.edu/courses/cs312/2007sp/lectures/lec25.html',detail='有限閱讀 Priority queues、Binary heaps 與 Prefix Codes 的full用語；未匯入Huffman其餘內容')],
 referenceNote='82頁整合；閱讀序號33即5-2 PDF p.1，各頁原檔頁碼獨立保留。兩張封面均自製。原文勘誤與程式限制見Wiki及notes；外部文獻需連網。')
(U/'config.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')
S=[]
def slide(title,bullets,speaker,a,b):
 def label(n):return f'5-{1 if n<=32 else 2} PDF p. {n if n<=32 else n-32}'
 refs=label(a)+('–'+str(b if b<=32 else b-32) if b!=a and (a<=32)==(b<=32) else ('；'+label(b) if a!=b else ''))
 S.append(dict(number=len(S)+1,title=title,bullets=bullets.split('|'),speaker=speaker,pageStart=a,refs=f'{a}–{b}',sourceRefs=refs))
slide('一章的學習路線','表示 → 走訪 → 操作 → 特化結構|5-1建立二元樹基礎；5-2用樹解決問題|引用保留兩份原檔頁碼', '目的：掌握全章關係。先指明根與子樹，再預告heap、BST、選擇樹各解不同問題。提醒閱讀序號33開始是5-2 p.1，不是原PDF p.33。',1,2)
slide('樹的語言','根、父子、兄弟、祖先、後代|節點度數＝孩子數；樹度數＝最大度數|根在第1層；邊數 n−1','目的：能讀圖。用A→C→H→I數出四層，再數C的三個孩子。以每個非根恰有一個父邊說明n−1。易錯是把父邊也算入此處度數。',3,6)
slide('一般樹的兩種表示','巢狀串列：根先出現，再列子樹|多連結欄位可能浪費空間|左子右兄弟：固定兩個連結','目的：理解資料表示。先把A的三個孩子B,C,D圈起，再示範A.left=B、B.right=C、C.right=D。右邊是兄弟，不是原樹孩子；轉換深度不等於原層數。',7,11)
slide('二元樹的左右位置','允許空樹；非空由根、左子樹、右子樹構成|只有左子與只有右子是不同結構|第i層最多2^(i−1)，深度k最多2^k−1','目的：由定義導出上限。先比較單子位於左右的圖，再用每層最多翻倍歸納，最後加等比級數。提醒根第1層；不要漏空子樹基底。',12,14)
slide('為何葉數等於雙子節點數加一','n=n0+n1+n2|邊數 n−1=n1+2n2|消去n與n1：n0=n2+1','目的：重做計數證明。先按接收父邊數邊，再按父節點提供孩子邊數邊；令兩式相等，逐步消去。用三葉、兩雙子、一單子的圖驗證。前提為非空二元樹。',15,16)
slide('填滿與完全：先確認用語','本講義full：每層全滿，2^k−1節點|complete：按層編號連續1..n|完全樹高⌈log2(n+1)⌉','目的：區分形狀。以7個位置中只取前6個展示complete；缺中間位置就不合法。說明full跨教材用法不同，先採本講義定義。推導2^(k−1)≤n≤2^k−1再取對數。',17,19)
slide('陣列與指標表示','1起算：父⌊i/2⌋、左2i、右2i+1|稀疏樹需檢查空槽，不只比較節點數|斜鏈浪費空間；鏈結節點保留左右指標','目的：能在兩種表示間轉換。把D放索引5、E放7，指出n個實際節點不一定只用n格。比較左右斜鏈最大索引差異；原頁右子句誤寫left，教材已列勘誤。',20,23)
slide('三種深度走訪','VLR前序：先根|LVR中序：根在左右之間|LRV後序：孩子先完成','目的：理解V的位置。固定同一棵運算式樹，三次移動輸出時機。前序+**/ABCDE，中序A/B*C*D+E，後序AB/C*D*E+；一般中序字串須加括號保存原樹形。',24,26)
slide('堆疊讓遞迴狀態可見','左鏈全部push → pop與輸出 → 進右子|每節點入出堆疊各一次：O(n)|輔助空間O(h)，最壞O(n)','目的：跟著中序程式追蹤。先列底到頂+、*、*、/、A，再彈A、彈/、轉B。說明堆疊保存尚未拜訪祖先；雙層迴圈不能直接當O(n²)。原片段的stack介面尚缺依賴。',27,28)
slide('層序為何使用佇列','先根、同層由左到右|取隊首、輸出、左子入隊、右子入隊|FIFO保留上一層優先','目的：比較資料結構如何改順序。由[+]到[*,E]再到[E,*,D]，觀察新孩子排在舊同層後。時間O(n)，空間與樹的寬度相關；不可用堆疊取代還稱層序。',29,32)
slide('複製與相等的遞迴契約','copy：空回NULL，配置獨立節點，複製左右與資料|equal：皆空真；皆非空才比較資料與左右|相同鍵集合不保證相同樹','目的：由走訪轉成操作。用一個父節點與兩片葉追蹤copy返回值；區分指標別名和副本。equal先檢查非空再解參考，&&短路可提早失敗。提醒結構內含指標資料需另外定深複製。',34,35)
slide('邏輯運算式的後序求值','data存種類，value存結果|先算子式，再用NOT／AND／OR組合|固定賦值求值不同於尋找可滿足賦值','目的：掌握資料依賴。代x1=T,x2=F,x3=T，算出P=T,Q=F,R=F，根為T。NOT採右子；葉賦值要先準備。原程式標Satisfiability但沒有枚舉賦值，不能稱完整SAT求解器。',36,41)
slide('用n+1個空連結保存走訪鄰居','2n子指標減n−1條邊＝n+1個空位|左空欄存中序前驅；右空欄存後繼|thread旗標區分孩子；header封閉首尾','目的：理解引線不是新增孩子。用序列H D I B E A F C G示範E左指B右指A。若不看旗標而遞迴就可能繞回祖先。表頭不是資料根A，首尾回表頭是終止約定。',42,47)
slide('中序後繼與整輪成本','右欄是引線：直接跟隨|右欄是子樹：進右側，再一路真左子|單次O(h)，一整輪O(n)，額外O(1)','目的：解釋insucc。分別算E→A、A→F、G→header。再由header開始反覆insucc直到回header。攤銷常數不是每次呼叫都固定一步，不能混淆最壞單次與完整走訪。',48,51)
slide('右插入必須修補引線','child先繼承parent舊右欄與旗標|child左引線指parent；parent右欄改真孩子|有舊右子樹時，後繼左引線改指child','目的：追蹤兩種情況。沒有右子樹只需接新節點；有D子樹時，X插在B和E之間，E.left必須由B改X。先保存舊欄再覆寫，避免遺失子樹。原If和型別拼字另列修正。',52,55)
slide('heap的不變量','形狀：完全二元樹|順序：max父≥子，min父≤子|根是極值；兄弟與左右子樹無全域排序','目的：區分heap和BST。逐邊檢查14、12、7範例，再問左右孩子是否必須排序：不必。priority queue可用不同資料結構實作，原頁唯一性說法錯誤，已外部交叉核對。',56,60)
slide('heap插入：空位上移','新元素先取得末端位置n+1|若大於父，父下移、空位上移|最後寫item；最壞O(log n)','目的：能重做21的上濾。從[20,15,5,14,10,2]新增21，空位7→3→1，沿途5與20下移，結果[21,15,20,14,10,2,5]。i!=1避免比較不存在父。',61,62)
slide('heap刪極值：空位下移','保存舊根作回傳值；取末葉temp，n減一|選較大孩子上移；temp可壓住孩子就停|最後放temp；最壞O(log n)','目的：解釋為何選較大孩子。從[20,15,2,14,10]刪20，15再14依序上移，10落索引4。每步同時保住兩側不等式；選較小孩子會使另一邊可能大於父。',63,64)
slide('BST用全域範圍支援搜尋','左子樹所有鍵<根<右子樹所有鍵|本章鍵唯一；左右遞迴都須合法|search一次比較只走一側，時間O(h)','目的：比較heap。用圖(a)的10、22找違規，再追25失敗與76成功的路徑。遞迴版需return子呼叫；迭代版空間O(1)，但時間仍受樹高限制。',65,70)
slide('BST插入與刪除','插入：找失敗位置，接新葉；重複值忽略|刪除：葉／單子／雙子三種|雙子用前驅或後繼替代，再刪原來源','目的：完整追蹤指標。先插26到28左側；刪60時以55替代並把原55的孩子52接回50。雙重指標用於更新空樹根；原sizeof(node)受參數遮蔽，配置應用sizeof *ptr。',71,74)
slide('O(h)不等於永遠O(log n)','有序插入可形成h=n的斜鏈|平均界需指定隨機模型|AVL、紅黑、2-3以平衡機制控制高度','目的：避免背錯複雜度。用1,2,3,4畫右鏈，再說明搜尋每次只走一側仍可能走全部節點。原頁隨機刪除平均界未交代模型，教材只保留有限主張，不給普遍保證。',75,76)
slide('winner tree維護各run的首值','8個候選：10,9,20,6,8,9,90,17|建樹7次比較，勝者6來自run4|補15後只重比三場，下一勝者8','目的：理解增量重算。先兩兩比較，再比較左右冠軍；輸出6後更新20對15、9對15、9對8。4層包含葉，但只有3場重比。候選要帶run編號，同值不應丟掉。',77,80)
slide('loser tree與多路合併成本','內部存敗者，總勝者另存|更新沿路與舊敗者重賽|建樹O(K)，總合併O(K+n log K)','目的：收束應用。沿run4的6指出留下20、9、8，6存冠軍欄。說明每筆僅換一葉，所以路長決定成本；K=1直接串流。原PDF到Selection(6/7)就結束，未提供額外末張。',81,82)
(U/'slides.json').write_text(json.dumps(S,ensure_ascii=False,indent=2),encoding='utf-8')
