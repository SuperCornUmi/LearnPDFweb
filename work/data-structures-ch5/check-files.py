from pathlib import Path
import json,re,hashlib
from urllib.parse import unquote
R=Path.cwd();U=R/'teaching/data-structures/chapter-5'
D=json.loads((U/'lesson.json').read_text(encoding='utf-8'));errors=[];checks=[]
for part,count,name in [(1,32,'CH5-1-2026.pdf'),(2,50,'CH5-2_2026.pdf')]:
 meta=json.loads((R/f'raw/metadata/src-20261110-ds-ch5-{part}.json').read_text(encoding='utf-8'))
 assert hashlib.sha256(Path(meta['original_path']).read_bytes()).hexdigest()==meta['sha256']==hashlib.sha256((R/meta['source_file']).read_bytes()).hexdigest()
 assert meta['pages']==count
checks.append('two original and saved PDFs match metadata SHA-256')
assert len(D['pages'])==82 and len(D['slides'])==23
for n,p in enumerate(D['pages'],1):
 assert p['page']==n and p['sourcePage']==(n if n<=32 else n-32)
 assert p['part']==(1 if n<=32 else 2)
 assert p['translation'] and p['explanation']
 assert (R/D['meta']['assetBase']/(f'cover-{n}.svg' if p['cover'] else f'{n:03}.webp')).exists()
notes=(R/'notes/data-structures/chapter-5.md').read_text(encoding='utf-8')
assert notes==D['notes']==(R/'website/downloads/data-structures-ch5-notes.md').read_text(encoding='utf-8')
assert notes.count('### 中文翻譯')==notes.count('### 觀念講解')==82
for name in ['slides','speaker-notes']:
 text=(R/f'presentations/data-structures/chapter-5/{name}.md').read_text(encoding='utf-8')
 assert text.count('## 投影片 ')==23
 assert text.replace('../../../','../../')==(R/f'website/downloads/data-structures-ch5-{name}.md').read_text(encoding='utf-8')
checks.append('82 ordered source mappings/images/notes and 23 matched slide/speaker blocks, downloads identical')
paths=list((R/'notes/data-structures').rglob('*.md'))+list((R/'presentations/data-structures').rglob('*.md'))+list(U.glob('*.md'))
paths+=[R/'wiki/index.md',R/'wiki/overview.md']+[p for p in (R/'wiki').rglob('*.md') if any(s in p.name for s in ['ds-ch5','trees-verification','資料結構','樹的表示','引線樹','Heap與BST','後序求值'])]
index=(R/'wiki/index.md').read_text(encoding='utf-8')
for p in paths:
 text=p.read_text(encoding='utf-8')
 for href in re.findall(r'\]\(([^\n]+?)\)',text):
  if href.startswith(('https:','http:','#','mailto:')):continue
  href=unquote(href.split('#')[0]).strip('<>')
  if not href:continue
  if not (p.parent/href).resolve().exists():errors.append(f'{p.relative_to(R)} -> {href}')
 if p.is_relative_to(R/'wiki') and p not in [R/'wiki/index.md',R/'wiki/overview.md']:
  assert p.relative_to(R/'wiki').as_posix() in index,p
checks.append('new Markdown local links resolve and formal Wiki pages are indexed')
assert not errors,errors
out=dict(date='2026-11-10',checks=checks,errors=errors)
(R/'work/data-structures-ch5/file-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(out,ensure_ascii=False,indent=2))
