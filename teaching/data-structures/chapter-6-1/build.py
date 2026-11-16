"""Build reviewed course sources to Markdown, offline web data and manifest."""
from pathlib import Path
from urllib.parse import quote
import json,hashlib,runpy
U=Path(__file__).resolve().parent;R=U.parents[2]
runpy.run_path(str(U/'author_content.py'),run_name='__main__')
P=json.loads((U/'content.json').read_text(encoding='utf-8'));M=json.loads((U/'config.json').read_text(encoding='utf-8'));S=json.loads((U/'slides.json').read_text(encoding='utf-8'))
assert len(P)==M['expectedPages']==60 and [p['page'] for p in P]==list(range(1,61))
assert all(p['translation'] and p['explanation'] for p in P)
def w(path,text):
 p=R/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8',newline='\n')
notes='''---
title: "資料結構第六章（6-1）：圖的表示、走訪與最小生成樹"
course: data-structures
unit: chapter-6-1
created: 2026-11-10
updated: 2026-11-10
status: reviewed
standard_version: "1.1"
source_ids: [src-20261110-ds-ch6-1, web-20261110-graphs-verification]
coverage: "PDF pp.1–60，全部已讀與逐頁講解"
---

# 資料結構第六章（6-1）：圖的表示、走訪與最小生成樹

[網站入口](../../index.html#/data-structures/chapter-6-1/pages/1) · [Wiki來源](../../wiki/sources/src-20261110-ds-ch6-1.md) · [課程主題](../../wiki/topics/資料結構.md) · [原始PDF](../../raw/pdfs/CH6-1_2026.pdf)

## 來源與閱讀說明

按PDF實體頁序1–60一頁一節，含封面與目錄。英文小節如(1/20)不是PDF頁碼；本檔引用採實體頁序。根據原文完整意譯，圖的頂點、邊、權重、公式與程式流程均保留，講解另補推理與狀態。只有直接有助理解時才加補充，無補充不顯示空標題。圖用「橫列row、直欄column」區分。

本份6-1止於Sollin；最短路徑、遞移閉包、拓樸排序、活動網路與關鍵路徑只列於目錄，不冒充已有完整教材。原PDF不改寫，自製網站封面不取代來源紀錄。原碼、教學修正與補齊依賴的測試程式分開，原片段仍需佇列等外部依賴；實際編譯範圍見交付紀錄。

## 逐頁目錄

'''
notes+='\n'.join(f'- [PDF p. {p["page"]}：{p["title"]}](#pdf-p-{p["page"]})' for p in P)+'\n\n'
for p in P:
 n=p['page'];notes+=f'<a id="pdf-p-{n}"></a>\n## PDF p. {n}｜{p["title"]}\n\n來源：[原PDF第{n}頁](../../{M["pdf"]}#page={n}) · [Wiki來源](../../{M["sourceWiki"]})\n\n### 中文翻譯\n\n{p["translation"]}\n\n### 觀念講解\n\n{p["explanation"]}\n\n'
 if p['supplement']:notes+='### 教學補充／提醒\n\n'+p['supplement']+'\n\n'
notes+='## 參考文獻\n\n### 已使用並納入Wiki\n\n'
for r in M['references']:
 url=r['url'] if '://' in r['url'] else '../../'+quote(r['url'],safe='/');notes+=f'- [{r["title"]}]({url})：{r["detail"]}。\n'
notes+='\n[實際閱讀範圍與查證](../../wiki/sources/web-20261110-graphs-verification.md)，外部連結需連網。\n\n### 延伸閱讀／待匯入\n\n未採用Princeton搜尋摘要：頁面403，未以摘要作正文證據。6-2及原第四章佇列教材未提供。\n\n## 進度與限制\n\n60頁全部讀取及核對；原程式的整合測試、模型與網站驗收各自記錄，見[交付紀錄](../../teaching/data-structures/chapter-6-1/delivery.md)。\n'
w('notes/data-structures/chapter-6-1.md',notes)
deck='# 資料結構第六章（6-1）｜精簡簡報\n\n[完整教材](../../../notes/data-structures/chapter-6-1.md)，依教學主線合併PDF多頁。\n\n';speaker='# 資料結構第六章（6-1）｜逐張講稿\n\n與slides.md編號相同；原文、教學推理與外部補充分開。\n\n'
for s in S:
 back=f'../../../notes/data-structures/chapter-6-1.md#pdf-p-{s["pageStart"]}'
 deck+=f'## 投影片 {s["number"]}｜{s["title"]}\n\n'+'\n'.join('- '+b for b in s['bullets'])+f'\n\n依據：{s["sourceRefs"]}；[逐頁講解]({back})。\n\n'
 speaker+=f'## 投影片 {s["number"]}｜{s["title"]}\n\n{s["speaker"]}\n\n回查：{s["sourceRefs"]}；[逐頁講解]({back})。\n\n'
for name,body in [('slides',deck),('speaker-notes',speaker)]:w(f'presentations/data-structures/chapter-6-1/{name}.md',body)
downloadTexts=dict(notes=notes,slides=deck.replace('../../../','../../'),**{'speaker-notes':speaker.replace('../../../','../../')})
for name,text in downloadTexts.items():w(f'website/downloads/data-structures-ch6-1-{name}.md',text)
models=json.loads((U/'model-data.json').read_text(encoding='utf-8'))
data=dict(meta=M,pages=P,slides=S,notes=notes,references=M['references'],downloadTexts=downloadTexts,models=models)
w('teaching/data-structures/chapter-6-1/lesson.json',json.dumps(data,ensure_ascii=False,indent=2));w(M['script'],'window.LESSONS=window.LESSONS||{};window.LESSONS['+json.dumps(M['key'])+']='+json.dumps(data,ensure_ascii=False)+';\n')
inputs=[U/f for f in ['config.json','author_content.py','content.json','slides.json','build.py','check_models.py','model-data.json','traversal_harness.c']]
inputs +=[R/M['pdf'],R/'index.html',R/'website/app.js',R/'website/graph-diagrams.js',R/'website/assets/data-structures-ch6-1/cover-1.svg',R/'wiki/standards/PDF課程教材製作標準.md',R/'raw/web/graphs-verification-20261110.md']
inputs +=[R/'wiki'/f for f in ['sources/src-20261110-ds-ch6-1.md','sources/web-20261110-graphs-verification.md','topics/資料結構.md','concepts/圖的表示與連通.md','concepts/圖的DFS與BFS.md','concepts/關節點與雙連通.md','comparisons/三種最小生成樹演算法.md']]
manifest=dict(standard_version='1.1',updated='2026-11-10',source_ids=['src-20261110-ds-ch6-1','web-20261110-graphs-verification'],pdf_pages=60,slides=len(S),coverage='PDF pp.1–60',unread_pages=[],inputs={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs if p.exists()},validation_records={})
for p in [U/'model-results.json',U/'c-results.json']+list((R/'work/src-20261110-ds-ch6-1').glob('*results.json')):
 if p.exists():manifest['validation_records'][p.relative_to(R).as_posix()]=json.loads(p.read_text(encoding='utf-8'))
w('teaching/data-structures/chapter-6-1/manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2));print('Built 60 pages and',len(S),'slides')
