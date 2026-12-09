"""Rebuild this unit only; config/content/slides/model data are explicit inputs."""
from pathlib import Path
from urllib.parse import quote
import json,hashlib,runpy
U=Path(__file__).resolve().parent;R=U.parents[2]
runpy.run_path(str(U/'author_content.py'),run_name='__main__')
P=json.loads((U/'content.json').read_text(encoding='utf-8'));M=json.loads((U/'config.json').read_text(encoding='utf-8'));S=json.loads((U/'slides.json').read_text(encoding='utf-8'));models=json.loads((U/'model-data.json').read_text(encoding='utf-8'))
assert len(P)==M['expectedPages']==39 and [p['page'] for p in P]==list(range(1,40))
assert [s['number'] for s in S]==list(range(1,len(S)+1))
def w(path,text):
 p=R/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8',newline='\n')
title='資料結構第六章（6-2）：'+M['title']
notes=f'''---
title: "{title}"
course: data-structures
unit: chapter-6-2
created: 2026-11-25
updated: 2026-11-25
status: reviewed
standard_version: "1.1"
source_ids: [src-20261125-ds-ch6-2, web-20261125-graph-paths-verification]
coverage: "PDF pp.1–39，完整閱讀、翻譯及講解"
---

# {title}

[網站入口](../../index.html#/data-structures/chapter-6-2/pages/1) · [原PDF](../../{M['pdf']}) · [Wiki來源](../../{M['sourceWiki']}) · [資料結構](../../wiki/topics/資料結構.md)

## 來源與閱讀說明

依實體頁序一頁一節，39頁全部保留；原小節標號如22/19不是PDF頁碼。本份直接從最短路徑開始，網站第一頁採自製封面，翻譯仍交代原頁問題與圖示。文字、公式、圖片式C程式及表格逐頁核對；原文、代理展開與必要補充分開。row稱橫列、column稱直欄，圖的成本／工期沒有單位時不自行添加。

原六點矩陣與圖的30邊指向不同，分版本保留，並明列Floyd中間表、typedef及count用途。原片段與補齊安全檢查的C測試版分開，實際驗證見交付紀錄。6-1的MST是先備，遞移閉包在本份未另提供完整程式，不補造。

## 逐頁目錄

'''
notes+='\n'.join(f'- [PDF p. {p["page"]}：{p["title"]}](#pdf-p-{p["page"]})' for p in P)+'\n\n'
for p in P:
 n=p['page'];notes+=f'<a id="pdf-p-{n}"></a>\n## PDF p. {n}｜{p["title"]}\n\n來源：[原PDF第{n}頁](../../{M["pdf"]}#page={n}) · [Wiki來源](../../{M["sourceWiki"]})\n\n### 中文翻譯\n\n{p["translation"]}\n\n### 觀念講解\n\n{p["explanation"]}\n\n'
 if p['supplement']:notes+='### 教學補充／提醒\n\n'+p['supplement']+'\n\n'
notes+='## 參考文獻\n\n### 已使用並納入Wiki\n\n'
for r in M['references']:
 url=r['url'] if '://' in r['url'] else '../../'+quote(r['url'],safe='/');notes+=f'- [{r["title"]}]({url})：{r["detail"]}。\n'
notes+='\n[外部查閱實際範圍](../../wiki/sources/web-20261125-graph-paths-verification.md)，查閱日2026-11-25，未完整匯入外部課程，連結需連網。\n\n### 延伸閱讀／待匯入\n\n本版沒有另列未核對來源作正文證據。原第四章依賴與遞移閉包完整教材未提供。\n\n## 進度與限制\n\n39頁已完成；來源矛盾保留原狀並分別計算，不猜教師原意。原片段與補齊測試版的差別、模型及網站實測結果見[交付紀錄](../../teaching/data-structures/chapter-6-2/delivery.md)。\n'
w('notes/data-structures/chapter-6-2.md',notes)
deck=f'# {title}｜精簡簡報\n\n[完整教材](../../../notes/data-structures/chapter-6-2.md)，依主題合併原頁。\n\n';speaker=f'# {title}｜逐張講稿\n\n每張與slides.md編號一致。\n\n'
for s in S:
 back=f'../../../notes/data-structures/chapter-6-2.md#pdf-p-{s["pageStart"]}'
 deck+=f'## 投影片 {s["number"]}｜{s["title"]}\n\n'+'\n'.join('- '+b for b in s['bullets'])+f'\n\n依據：{s["sourceRefs"]}；[逐頁講解]({back})。\n\n'
 speaker+=f'## 投影片 {s["number"]}｜{s["title"]}\n\n{s["speaker"]}\n\n回查：{s["sourceRefs"]}；[逐頁講解]({back})。\n\n'
for name,body in [('slides',deck),('speaker-notes',speaker)]:w(f'presentations/data-structures/chapter-6-2/{name}.md',body)
downloadTexts=dict(notes=notes,slides=deck.replace('../../../','../../'),**{'speaker-notes':speaker.replace('../../../','../../')})
for name,text in downloadTexts.items():w(f'website/downloads/data-structures-ch6-2-{name}.md',text)
data=dict(meta=M,pages=P,slides=S,notes=notes,references=M['references'],downloadTexts=downloadTexts,models=models)
w('teaching/data-structures/chapter-6-2/lesson.json',json.dumps(data,ensure_ascii=False,indent=2));w(M['script'],'window.LESSONS=window.LESSONS||{};window.LESSONS['+json.dumps(M['key'])+']='+json.dumps(data,ensure_ascii=False)+';\n')
files=list(U.glob('*.py'))+[U/f for f in ['config.json','content.json','slides.json','model-data.json','algorithms_harness.c']]+[R/M['pdf'],R/'index.html',R/'website/app.js',R/'website/path-diagrams.js',R/'website/styles.css',R/'website/reader.css',R/'website/assets/data-structures-ch6-2/cover-1.svg',R/'wiki/standards/PDF課程教材製作標準.md',R/'raw/web/graph-paths-verification-20261125.md']+list((R/'wiki').glob('**/*最短*md'))+list((R/'wiki').glob('**/*活動*md'))+[R/'wiki/sources/src-20261125-ds-ch6-2.md',R/'wiki/sources/web-20261125-graph-paths-verification.md']
records=list(U.glob('*results.json'))+list((R/'work/src-20261125-ds-ch6-2').glob('*results.json'))
manifest=dict(standard_version='1.1',updated='2026-11-25',source_ids=['src-20261125-ds-ch6-2','web-20261125-graph-paths-verification'],pdf_pages=39,slides=len(S),coverage='PDF pp.1–39',unread_pages=[],inputs={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files if p.exists()},validation_records={p.relative_to(R).as_posix():json.loads(p.read_text(encoding='utf-8')) for p in records})
w('teaching/data-structures/chapter-6-2/manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2));print('Built 39 pages and',len(S),'slides')
