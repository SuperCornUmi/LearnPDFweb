from pathlib import Path
from urllib.parse import unquote
import json,hashlib,re
R=Path.cwd();U=R/'teaching/data-structures/chapter-6-1';errors=[];checks=[]
meta=json.loads((R/'raw/metadata/src-20261110-ds-ch6-1.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(Path(meta['original_path']))==sha(R/meta['source_file'])==meta['sha256'];assert meta['pages']==60
checks.append('original and saved PDF SHA-256 match metadata; 60 source pages')
D=json.loads((U/'lesson.json').read_text(encoding='utf-8'));assert len(D['pages'])==60 and len(D['slides'])==20
for n,p in enumerate(D['pages'],1):
 assert p['page']==p['sourcePage']==n and p['translation'] and p['explanation']
 assert (R/D['meta']['assetBase']/(f'cover-{n}.svg' if p['cover'] else f'{n:03}.webp')).exists()
notes=(R/'notes/data-structures/chapter-6-1.md').read_text(encoding='utf-8')
assert notes==D['notes']==(R/'website/downloads/data-structures-ch6-1-notes.md').read_text(encoding='utf-8')
assert notes.count('### 中文翻譯')==notes.count('### 觀念講解')==60
for name in ['slides','speaker-notes']:
 body=(R/f'presentations/data-structures/chapter-6-1/{name}.md').read_text(encoding='utf-8');assert body.count('## 投影片 ')==20
 assert body.replace('../../../','../../')==(R/f'website/downloads/data-structures-ch6-1-{name}.md').read_text(encoding='utf-8')
checks.append('all 60 sections/source mappings/assets and 20 slide/speaker pairs, downloads identical')
paths=list((R/'notes/data-structures').glob('*.md'))+list((R/'presentations/data-structures/chapter-6-1').glob('*.md'))+list(U.glob('*.md'))
paths +=[R/'wiki/index.md',R/'wiki/overview.md',R/'wiki/topics/資料結構.md',R/'wiki/concepts/樹的表示與走訪.md',R/'wiki/comparisons/Heap與BST及選擇樹.md']
paths +=[R/'wiki'/f for f in ['sources/src-20261110-ds-ch6-1.md','sources/web-20261110-graphs-verification.md','concepts/圖的表示與連通.md','concepts/圖的DFS與BFS.md','concepts/關節點與雙連通.md','comparisons/三種最小生成樹演算法.md']]
index=(R/'wiki/index.md').read_text(encoding='utf-8')
for p in paths:
 text=p.read_text(encoding='utf-8')
 for href in re.findall(r'\]\(([^\n]+?)\)',text):
  if href.startswith(('https:','http:','#','mailto:')):continue
  href=unquote(href.split('#')[0]).strip('<>')
  if href and not (p.parent/href).resolve().exists():errors.append(f'{p.relative_to(R)} -> {href}')
 if p.is_relative_to(R/'wiki') and p.name not in ['index.md','overview.md']:
  assert p.relative_to(R/'wiki').as_posix() in index,p
checks.append('new/updated Markdown links resolve; formal Wiki pages indexed')
assert not errors,errors
# Persist what was actually read without claiming OCR as independent evidence.
review=dict(source_id=meta['source_id'],read_text_pages=list(range(1,61)),contact_sheet_visual_pages=list(range(1,61)),full_size_visual_pages=[7,8,14,22,23,27,29,30,33,35,39,41,44,45,48,49,50,51,55,56,58,59],unread_pages=[],extraction='pypdf layout; Poppler JPEG 1600px; images checked against text and model reconstruction',limitations=['Symbol/ArialUnicode substitution warnings','Original Chapter4 queue library not provided','Outline-only future topics excluded'])
(R/'work/src-20261110-ds-ch6-1/reading-progress.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
result=dict(date='2026-11-10',checks=checks,errors=errors)
(R/'work/src-20261110-ds-ch6-1/file-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
