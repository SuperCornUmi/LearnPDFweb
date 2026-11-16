from pathlib import Path
R=Path(__file__).resolve().parents[3]
p=R/'index.html';t=p.read_text(encoding='utf-8');script='<script src="website/lessons/data-structures-ch6-1.js" defer></script><script src="website/graph-diagrams.js" defer></script>'
if script not in t:t=t.replace('<script src="website/app.js" defer>',script+'<script src="website/app.js" defer>')
p.write_text(t,encoding='utf-8')
p=R/'website/app.js';t=p.read_text(encoding='utf-8')
old="function diagramsView(){if(M.diagrams==='trees')";new="function diagramsView(){if(M.diagrams==='graphs')graphDiagramsView();else if(M.diagrams==='trees')"
if new not in t:
 assert old in t;t=t.replace(old,new)
p.write_text(t,encoding='utf-8')
p=R/'website/reader.css';t=p.read_text(encoding='utf-8')
rule='\n/* Graph lesson controls stay readable at narrow widths. */\n.graph-controls{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.graph-controls select{max-width:100%;min-width:0}.diagram-card p{overflow-wrap:anywhere}\n'
if '.graph-controls{' not in t:p.write_text(t+rule,encoding='utf-8')
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1200" viewBox="0 0 1600 1200"><rect width="1600" height="1200" fill="#f8f7ed"/><path d="M100 100H1500" stroke="#187c6b" stroke-width="5"/><g font-family="Microsoft JhengHei,sans-serif" fill="#173849"><text x="110" y="215" font-size="28" letter-spacing="4">DATA STRUCTURES / CHAPTER 06-1</text><text x="110" y="350" font-size="84" font-weight="bold">圖的表示、走訪與最小生成樹</text><text x="110" y="430" font-size="32">Graph · DFS / BFS · Connectivity · MST</text></g><g fill="none" stroke="#a1bfb0" stroke-width="5"><path d="M800 560L520 720L340 930L800 1040L1250 930L1100 720L800 560M520 720L800 1040L1100 720M340 930L1100 720"/></g><g fill="#e4efe6" stroke="#187c6b" stroke-width="3">'''+''.join(f'<circle cx="{x}" cy="{y}" r="38"/>' for x,y in [(800,560),(520,720),(340,930),(800,1040),(1250,930),(1100,720)])+'''</g><text x="110" y="1140" fill="#587a6c" font-family="Microsoft JhengHei,sans-serif" font-size="24">知識課堂 ／ 自製學習封面 · 對應6-1 PDF p.1</text></svg>'''
(R/'website/assets/data-structures-ch6-1/cover-1.svg').write_text(svg,encoding='utf-8')
