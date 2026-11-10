from pathlib import Path
from pypdf import PdfReader
from PIL import Image,ImageDraw
import subprocess,json,hashlib
R=Path.cwd(); W=R/'work/data-structures-ch5'; A=R/'website/assets/data-structures-ch5'
pages=[]
for part,name in enumerate(['CH5-1-2026.pdf','CH5-2_2026.pdf'],1):
 p=R/'raw/pdfs'/name; reader=PdfReader(p)
 for n,page in enumerate(reader.pages,1):
  text=page.extract_text(extraction_mode='layout'); pages.append(dict(page=len(pages)+1,part=part,sourcePage=n,text=text))
 (W/f'part{part}.txt').write_text('\n\n'.join(f'=== PDF p. {i+1} ===\n'+x.extract_text(extraction_mode='layout') for i,x in enumerate(reader.pages)),encoding='utf-8')
 subprocess.run(['pdftoppm','-scale-to','1400','-jpeg','-jpegopt','quality=90',str(p),str(W/f'part{part}')],check=True)
 sid=f'src-20261110-ds-ch5-{part}'
 meta=dict(source_id=sid,imported='2026-11-10',original_path=f'C:/Users/miu99/Desktop/中央大學/資料結構(張貴雲)/資料結構pdf/{name}',source_file=f'raw/pdfs/{name}',sha256=hashlib.sha256(p.read_bytes()).hexdigest(),pages=len(reader.pages),authors=[],published=None,pdf_metadata={str(k):str(v) for k,v in reader.metadata.items()})
 (R/'raw/metadata'/f'{sid}.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
for p in pages:
 im=Image.open(W/f'part{p["part"]}-{p["sourcePage"]:02}.jpg').convert('RGB');im.save(A/f'{p["page"]:03}.webp',quality=88)
for start in range(0,len(pages),12):
 sheet=Image.new('RGB',(1200,1000),'#ddd');draw=ImageDraw.Draw(sheet)
 for j,p in enumerate(pages[start:start+12]):
  im=Image.open(A/f'{p["page"]:03}.webp');im.thumbnail((390,225));x=(j%3)*400;y=(j//3)*250;sheet.paste(im,(x,y+22));draw.text((x+5,y+3),f'{p["page"]} | 5-{p["part"]} PDF p.{p["sourcePage"]}',fill='black')
 sheet.save(W/f'contact-{start+1:02}.jpg')
(W/'extracted.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
print('Extracted',len(pages),'pages')
