from pathlib import Path
from pypdf import PdfReader
from PIL import Image,ImageDraw
import subprocess,json,hashlib,shutil
R=Path.cwd();W=Path(__file__).resolve().parent;A=R/'website/assets/data-structures-ch6-2';A.mkdir(parents=True,exist_ok=True)
src=Path('C:/Users/miu99/Downloads/CH6-2_2026.pdf');dest=R/'raw/pdfs'/src.name
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
if dest.exists():assert sha(dest)==sha(src),'Different existing source: preserve it'
else:shutil.copy2(src,dest)
reader=PdfReader(dest);pages=[]
for n,p in enumerate(reader.pages,1):pages.append(dict(page=n,text=p.extract_text(extraction_mode='layout')))
(W/'pages.txt').write_text('\n\n'.join(f'=== PDF p. {p["page"]} ===\n{p["text"]}' for p in pages),encoding='utf-8')
(W/'extracted.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
meta=dict(source_id='src-20261125-ds-ch6-2',imported='2026-11-25',original_path=src.as_posix(),source_file=dest.relative_to(R).as_posix(),sha256=sha(dest),pages=len(pages),authors=[],published=None,pdf_metadata={str(k):str(v) for k,v in reader.metadata.items()})
(R/'raw/metadata/src-20261125-ds-ch6-2.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
subprocess.run(['pdftoppm','-scale-to','1600','-jpeg','-jpegopt','quality=90',str(dest),str(W/'page')],check=True)
for p in pages:Image.open(W/f'page-{p["page"]:02}.jpg').convert('RGB').save(A/f'{p["page"]:03}.webp',quality=90)
for start in range(0,len(pages),12):
 sheet=Image.new('RGB',(1440,1180),'#ddd');d=ImageDraw.Draw(sheet)
 for j,p in enumerate(pages[start:start+12]):
  im=Image.open(W/f'page-{p["page"]:02}.jpg');im.thumbnail((470,264));x=j%3*480;y=j//3*295;sheet.paste(im,(x,y+24));d.text((x+5,y+4),f'PDF p. {p["page"]}',fill='black')
 sheet.save(W/f'contact-{start+1:02}.jpg')
print('Saved/extracted/rendered',len(pages),'pages')

