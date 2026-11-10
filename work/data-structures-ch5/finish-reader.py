from pathlib import Path
p=Path('website/app.js');t=p.read_text(encoding='utf-8')
t=t.replace('`PDF p. ${v} · ${v===1?\'自製學習封面\':D.pages[v-1].title}`','`${sourceLabel(D.pages[v-1])} · ${D.pages[v-1].cover||v===1?\'自製學習封面\':D.pages[v-1].title}`')
p.write_text(t,encoding='utf-8')
