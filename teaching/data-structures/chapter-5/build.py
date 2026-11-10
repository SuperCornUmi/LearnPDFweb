"""Build the two-source chapter without changing originals. Run from any cwd."""
from pathlib import Path
import json,hashlib,re,runpy
from urllib.parse import quote
U=Path(__file__).resolve().parent;R=U.parents[2]
runpy.run_path(str(U/'author_content.py'),run_name='__main__')
P=json.loads((U/'content.json').read_text(encoding='utf-8'))
M=json.loads((U/'config.json').read_text(encoding='utf-8'))
S=json.loads((U/'slides.json').read_text(encoding='utf-8'))
def write(path,text):
 p=R/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
assert len(P)==82 and [p['page'] for p in P]==list(range(1,83))
assert [(p['part'],p['sourcePage']) for p in P]==[(part,n) for part,count in [(1,32),(2,50)] for n in range(1,count+1)]
assert all(p['translation'] and p['explanation'] for p in P)
ids=[s['id'] for s in M['sources']]+['web-20261110-trees-verification']
notes='''---
title: "資料結構第五章：樹（5-1、5-2 整合）"
course: data-structures
unit: chapter-5
created: 2026-11-10
updated: 2026-11-10
standard_version: "1.1"
status: reviewed
source_ids: [src-20261110-ds-ch5-1, src-20261110-ds-ch5-2, web-20261110-trees-verification]
coverage: "5-1 PDF pp. 1–32；5-2 PDF pp. 1–50，全部 82 頁"
---

# 資料結構第五章：樹

[Wiki 索引](../../wiki/index.md) · [整章來源與勘誤](../../wiki/topics/資料結構.md) · [網站閱讀](../../index.html#/data-structures/chapter-5/pages/1)

## 來源與閱讀說明

兩份 PDF 合成一個學習單元，未改寫或合併原始 PDF。連續閱讀頁 1–32 對應 5-1 PDF pp.1–32；33–82 對應 5-2 PDF pp.1–50。正式引用始終列原檔及原檔實體頁序；小節標示如 (6/9) 是原簡報序號，並非 PDF 頁碼。

繁體中文完整意譯；保留圖中節點、公式、程式的實質流程。翻譯、代理教學展開與選用補充分開。圖片式程式碼已視覺讀取，原例缺依賴或有排字／配置問題時明示；未宣稱原頁 C 片段已原生編譯。動畫疊印拆成前後狀態，不把重疊字誤作額外節點。兩張原封面在網站改用自製封面。PDF 中沒有提供的備忘稿與末張，不補造。

## 逐頁目錄

'''
notes+='\n'.join(f'- [{p["sourceLabel"]}：{p["title"]}](#pdf-p-{p["page"]})' for p in P)+'\n\n'
for p in P:
 n=p['page'];sp=p['sourcePage'];pdf=quote(p['sourcePdf'],safe='/')
 notes+=f'<a id="pdf-p-{n}"></a>\n## {p["sourceLabel"]}｜{p["title"]}（連續頁 {n}）\n\n來源：[原 PDF 第 {sp} 頁](../../{pdf}#page={sp}) · [Wiki 來源](../../wiki/sources/{p["sourceId"]}.md)\n\n### 中文翻譯\n\n{p["translation"]}\n\n### 觀念講解\n\n{p["explanation"]}\n\n'
 if p['supplement']:notes+='### 教學補充／提醒\n\n'+p['supplement']+'\n\n'
notes+='## 參考文獻\n\n### 已使用並納入 Wiki\n\n'
for r in M['references']:
 url=r['url'] if '://' in r['url'] else '../../'+quote(r['url'],safe='/')
 notes+=f'- [{r["title"]}]({url})：{r["detail"]}。\n'
notes+='\n[外部實際閱讀範圍與查證紀錄](../../wiki/sources/web-20261110-trees-verification.md)。外部連結需連網。\n\n### 延伸閱讀／待匯入\n\n其他章節、影片、原始簡報備忘稿未匯入，不作已讀證據。\n\n## 進度與限制\n\n82頁文字與影像全部讀取；程式教學模型另有測試，不等同原頁缺依賴片段的原生C編譯。完整操作驗收見 [交付紀錄](../../teaching/data-structures/chapter-5/delivery.md)。\n'
write('notes/data-structures/chapter-5.md',notes)
deck='# 資料結構第五章｜精簡簡報\n\n[完整逐頁教材](../../../notes/data-structures/chapter-5.md) · 兩份PDF整合，依教學主線合併頁面。\n\n'
speaker='# 資料結構第五章｜逐張講解稿\n\n每張對應 slides.md；來源保留原檔頁碼。\n\n'
for s in S:
 p=P[s['pageStart']-1];back=f'../../../notes/data-structures/chapter-5.md#pdf-p-{s["pageStart"]}'
 deck+=f'## 投影片 {s["number"]}｜{s["title"]}\n\n'+'\n'.join('- '+b for b in s['bullets'])+f'\n\n依據：{s["sourceRefs"]}；[逐頁教材]({back})。\n\n'
 speaker+=f'## 投影片 {s["number"]}｜{s["title"]}\n\n{s["speaker"]}\n\n回查：{s["sourceRefs"]}；[逐頁教材]({back})。\n\n'
for name,body in [('slides',deck),('speaker-notes',speaker)]:
 write(f'presentations/data-structures/chapter-5/{name}.md',body)
 write(f'website/downloads/data-structures-ch5-{name}.md',body.replace('../../../','../../'))
write('website/downloads/data-structures-ch5-notes.md',notes)
data=dict(meta=M,pages=P,slides=S,notes=notes,references=M['references'],downloadTexts={'notes':notes,'slides':deck.replace('../../../','../../'),'speaker-notes':speaker.replace('../../../','../../')})
write('teaching/data-structures/chapter-5/lesson.json',json.dumps(data,ensure_ascii=False,indent=2))
write(M['script'],'window.LESSONS=window.LESSONS||{};window.LESSONS['+json.dumps(M['key'])+']='+json.dumps(data,ensure_ascii=False)+';\n')
inputs=[U/'config.json',U/'author_content.py',U/'content.json',U/'slides.json',U/'build.py',R/'index.html',R/'website/app.js',R/'website/tree-diagrams.js',R/'wiki/standards/PDF課程教材製作標準.md']
inputs +=[R/s['pdf'] for s in M['sources']]+[R/'wiki/sources'/f'{sid}.md' for sid in ids]
inputs += [R/'raw/web/trees-verification-20261110.md',U/'check_models.py',R/'website/assets/data-structures-ch5/cover-1.svg',R/'website/assets/data-structures-ch5/cover-33.svg']
inputs += [R/'wiki'/p for p in ['topics/資料結構.md','concepts/樹的表示與走訪.md','concepts/引線樹與中序後繼.md','comparisons/Heap與BST及選擇樹.md','questions/後序求值與可滿足性有何不同.md']]
manifest=dict(standard_version='1.1',updated='2026-11-10',source_ids=ids,pdf_pages=82,source_pages={'5-1':32,'5-2':50},coverage='5-1 pp.1–32; 5-2 pp.1–50',unread_pages=[],slides=len(S),original_c_compiled=False,inputs={p.relative_to(R).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs})
manifest['validation_records']={}
for path in [U/'model-results.json']+[R/'work/data-structures-ch5'/name for name in ['browser-results.json','path-results.json','file-results.json','final-smoke-results.json']]:
 if path.exists():manifest['validation_records'][path.relative_to(R).as_posix()]=json.loads(path.read_text(encoding='utf-8'))
write('teaching/data-structures/chapter-5/manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2))
print('Built',len(P),'pages and',len(S),'slides')
