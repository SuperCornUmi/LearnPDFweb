from pathlib import Path
from urllib.parse import unquote
import json,hashlib,re
R=Path.cwd();U=R/'teaching/data-structures/chapter-6-2';W=R/'work/src-20261125-ds-ch6-2';errors=[];checks=[]
meta=json.loads((R/'raw/metadata/src-20261125-ds-ch6-2.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(Path(meta['original_path']))==sha(R/meta['source_file'])==meta['sha256'];assert meta['pages']==39
checks.append('original and saved PDF SHA-256 match metadata; 39 source pages')
D=json.loads((U/'lesson.json').read_text(encoding='utf-8'));assert len(D['pages'])==39 and len(D['slides'])==16
for n,p in enumerate(D['pages'],1):
 assert p['page']==p['sourcePage']==n and p['translation'] and p['explanation']
 assert (R/D['meta']['assetBase']/(f'cover-{n}.svg' if p['cover'] else f'{n:03}.webp')).exists()
notes=(R/'notes/data-structures/chapter-6-2.md').read_text(encoding='utf-8')
assert notes==D['notes']==(R/'website/downloads/data-structures-ch6-2-notes.md').read_text(encoding='utf-8')
assert notes.count('### 中文翻譯')==notes.count('### 觀念講解')==39
for name in ['slides','speaker-notes']:
 body=(R/f'presentations/data-structures/chapter-6-2/{name}.md').read_text(encoding='utf-8');assert body.count('## 投影片 ')==16
 assert body.replace('../../../','../../')==(R/f'website/downloads/data-structures-ch6-2-{name}.md').read_text(encoding='utf-8')
checks.append('39 sequential sections/source mappings/assets; 16 paired slides/speakers; all generated download text matches')
paths=list((R/'notes/data-structures').glob('*.md'))+list((R/'presentations/data-structures/chapter-6-2').glob('*.md'))+list(U.glob('*.md'))
paths +=[R/'wiki/index.md',R/'wiki/overview.md',R/'wiki/topics/資料結構.md',R/'wiki/concepts/圖的DFS與BFS.md',R/'wiki/comparisons/三種最小生成樹演算法.md']
paths +=[R/'wiki'/f for f in ['sources/src-20261125-ds-ch6-2.md','sources/web-20261125-graph-paths-verification.md','concepts/最短路徑與鬆弛.md','concepts/拓樸排序與活動網路.md','comparisons/MST與最短路徑及關鍵路徑.md','questions/縮短關鍵活動是否一定縮短工期.md']]
index=(R/'wiki/index.md').read_text(encoding='utf-8')
for p in paths:
 text=p.read_text(encoding='utf-8')
 for href in re.findall(r'\]\(([^\n]+?)\)',text):
  if href.startswith(('https:','http:','#','mailto:')):continue
  href=unquote(href.split('#')[0]).strip('<>')
  if href and not (p.parent/href).resolve().exists():errors.append(f'{p.relative_to(R)} -> {href}')
 if p.is_relative_to(R/'wiki') and p.name not in ['index.md','overview.md']:
  assert p.relative_to(R/'wiki').as_posix() in index,p
for p in paths:
 if p.is_relative_to(R/'wiki') and ('20261125' in p.name or p.name in ['最短路徑與鬆弛.md','拓樸排序與活動網路.md','MST與最短路徑及關鍵路徑.md','縮短關鍵活動是否一定縮短工期.md']):
  text=p.read_text(encoding='utf-8');assert text.startswith('---\n')
  for field in ['title','type','created','updated','status','tags','source_ids']:assert re.search('^'+field+':',text,re.M),p
checks.append('new/updated Markdown links resolve, formal Wiki pages indexed, new YAML fields present')
assert not errors,errors
reviewNotes=[
 '原提問與網路圖無權重答案；自製封面保留提問',
 '六點箭頭／十一邊與非負／來源0；4→3圖與後頁矩陣分開',
 'dist定義及六個初值，區分暫定／定案與1000',
 '完整六乘六矩陣轉錄，30欄位分歧，非對稱讀法',
 'found圖格與文字定義釐清，非路線清單',
 '疊印50→45、1000→25還原各輪與同分順序',
 '圖片choose完整轉錄，min/minpos/INT_MAX/回−1邊界',
 '圖片主函式完整轉錄，初始化／n−2／兩層鬆弛，追蹤與前提',
 '重複n次單源O(n³)，非負前提仍保留',
 '負環箭頭、矩陣、重複序列與無下界語意',
 'Aᵏ子問題、端點／中繼點與索引語意',
 '遞迴公式、圖中k−1兩段、序列漏印與終階',
 '三點圖、cost、k0更新7及原比較提問反向',
 '圖片allcosts完整轉錄、k外層、真正終態與原final中間表',
 'AOV活動／專案原三項文字與依賴模型',
 '十五門課所有邊、兩組原序列；逐邊模型核對',
 '有向／點活動／邊優先與predecessor可含間接路徑',
 '六點八邊與原拓樸序；堆疊次序推導',
 '型別／欄位完整轉錄，缺別名／分號及常數釐清',
 '六個入度／全部出鏈與鏈順序',
 'count疊印／ptr／O(n+e)；count改存棧鏈',
 '完整topsort核心與函式宣告／出棧／消邊／失敗／破壞性',
 '同程式框選、原輸出／topjk疊印以確定狀態拆解',
 'AOE邊／點／時間三項定義，與AOV區分',
 '九點十一活動方向／工期、五個事件解釋表',
 '績效／最少工期／縮活動／最長路三項與條件',
 '兩條原關鍵路與各18，另算非關鍵路',
 'early/late／差值／a5與a7例，邊索引',
 'earliest/latest事件定義、兩活動公式與兩階段',
 'max公式及P(j)、forward圖，多前驅須全部滿足',
 '前推初始／0／3／5三列所有E與Stack值',
 '前推2／1／4／7／6各列所有E與Stack值、終點18',
 '含duration的全部鄰接鏈與入度，總11驗算',
 '內層C、完整前推表、max必須每邊更新與缺外層前提',
 '後推初值／min公式／S(j)方向／單終點條件',
 '後推初始至3所有L與Stack，8疊印格釐清',
 '反向鏈全轉錄、count為原出度、程式、完整後推表',
 '事件E/L與十一活動early/late完整保留、逐邊代入',
 '五欄十一活動浮時／yes-no表完整保留、兩路結論'
]
assert len(reviewNotes)==39
review=dict(source_id=meta['source_id'],read_text_pages=list(range(1,40)),contact_sheet_visual_pages=list(range(1,40)),full_size_visual_pages=[4,7,8,10,12,14,16,19,22,23,25,30,31,32,33,34,35,36,37,38,39],unread_pages=[],page_review=[dict(page=i+1,review=msg,translation_complete=True,explanation_reviewed=True) for i,msg in enumerate(reviewNotes)],extraction='pypdf layout + Poppler1600px；圖片式程式／表另視覺核對，不把擷取當獨立證據',limitations=['Matrix/picture30-edge conflict retained separately','Original C snippets lack complete build environment; harness modifications explicit','No separate transitive-closure program in provided PDF'])
(W/'reading-progress.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
result=dict(date='2026-11-25',checks=checks,errors=errors)
(W/'file-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print('File, link, source hash and structured coverage checks passed')
