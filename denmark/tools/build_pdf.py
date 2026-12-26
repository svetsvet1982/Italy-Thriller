#!/usr/bin/env python3
"""Build dialogue PDFs (per part + full volume) into denmark/pdf/.
Usage: python3 build_pdf.py   (needs pandoc, node + playwright, fonts-nanum)"""
import subprocess, glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + '/pdf'; os.makedirs(OUT, exist_ok=True)
PARTS = {1: ('Efterår', '가을', 'Cyklen og naboerne', '자전거와 이웃들', 'A2'),
         2: ('Vinter', '겨울', 'Mørke og hygge', '어둠과 휘게', 'B1'),
         3: ('Forår', '봄', 'Valg og forandring', '선택과 변화', 'B1+'),
         4: ('Sommer', '여름', 'Lyse nætter', '하얀 밤', 'B2')}
CSS = '''
body { font-family: "Liberation Serif","DejaVu Serif","NanumMyeongjo",serif; font-size: 10.5pt; line-height: 1.5; color:#111; }
h1,h2,h3 { font-family: "Liberation Sans","NanumGothic",sans-serif; }
h1.ep { font-size: 17pt; margin: 0 0 2pt; color:#9b1b30; page-break-before: always; }
h1.ep + h2 { font-size: 12pt; margin: 0 0 10pt; color:#555; font-weight:normal; }
blockquote { margin: 10pt 0 6pt; padding: 6pt 10pt; background:#f4f1ea; border-left: 3px solid #9b1b30;
  font-family:"NanumGothic",sans-serif; font-size:9.5pt; color:#333; }
blockquote p { margin:0; }
p.turn { margin: 0 0 2.5pt; padding-left: 2.2em; text-indent: -2.2em; }
p.turn .n { display:inline-block; width:2.2em; text-indent:0; color:#999; font-size:8.5pt; }
p.turn .who { font-weight:bold; font-family:"Liberation Sans",sans-serif; color:#1b4e7a; }
.notes { font-family:"NanumGothic","Liberation Sans",sans-serif; font-size:9.5pt; }
.notes h2 { font-size:12pt; border-top:1px solid #ccc; padding-top:8pt; margin-top:14pt; }
table { border-collapse: collapse; width:100%; font-size:9pt; }
td,th { border:1px solid #ccc; padding:3pt 5pt; text-align:left; } th { background:#eee; }
hr { display:none; }
.cover { height: 250mm; display:flex; flex-direction:column; justify-content:center; text-align:center; }
.cover .t { font-family:"Liberation Sans",sans-serif; font-size:34pt; font-weight:bold; color:#9b1b30; }
.cover .s { font-family:"NanumGothic",sans-serif; font-size:15pt; margin-top:8pt; }
.cover .m { font-family:"NanumGothic",sans-serif; font-size:11pt; color:#666; margin-top:30pt; line-height:1.8; }
.toc { page-break-before: always; font-family:"NanumGothic","Liberation Sans",sans-serif; }
.toc h2 { color:#9b1b30; } .toc ul { list-style:none; padding:0; } .toc li { margin:3pt 0; } .toc .pt { font-weight:bold; margin-top:10pt; }
.partpage { page-break-before: always; height: 240mm; display:flex; flex-direction:column; justify-content:center; text-align:center; font-family:"Liberation Sans","NanumGothic",sans-serif; }
.partpage .a { font-size:28pt; color:#9b1b30; font-weight:bold; } .partpage .b { font-size:14pt; margin-top:8pt; color:#444; }
'''
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
pandoc = lambda md: subprocess.run(['pandoc', '-f', 'markdown-auto_identifiers', '-t', 'html'],
                                   input=md, capture_output=True, text=True, check=True).stdout

def episode_html(path):
    head, _, notes = open(path, encoding='utf-8').read().partition('\n## 학습 노트')
    html, buf = [], []
    def flush():
        if buf: html.append(pandoc('\n\n'.join(buf))); buf.clear()
    for line in head.split('\n'):
        m = re.match(r'^(\d+)\. ([^:\[]+?): (.*)$', line)
        if m:
            flush(); n, who, txt = m.groups()
            txt = re.sub(r'\[([^\]]+)\]', r'<i>[\1]</i>', esc(txt))
            txt = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', txt)
            html.append(f'<p class="turn"><span class="n">{n}</span><span class="who">{esc(who)}:</span> {txt}</p>')
        elif line.strip():
            buf.append(line)
    flush()
    h = ''.join(html).replace('<h1', '<h1 class="ep"', 1)
    if notes: h += f'<div class="notes">{pandoc("## 학습 노트" + notes)}</div>'
    return h

def titles(path):
    L = open(path, encoding='utf-8').read().split('\n')
    return L[0].lstrip('# ').strip(), L[1].lstrip('# ').strip()

def build(parts, name, subtitle):
    body = [f'<div class="cover"><div class="t">Hverdag på Nørrebro</div><div class="s">뇌레브로의 일상 — 덴마크어 대화문</div>'
            f'<div class="s">{subtitle}</div><div class="m">코펜하겐 · 2026–2027<br>각 화 120턴</div></div>',
            '<div class="toc"><h2>차례</h2><ul>']
    eps = {}
    for p in parts:
        a, b, c, d, lv = PARTS[p]
        body.append(f'<li class="pt">{p}부 {a} ({b}) — {c} · {d} [{lv}]</li>')
        eps[p] = sorted(glob.glob(f'{ROOT}/episodes/part{p}/ep*.md'))
        for f in eps[p]:
            t, k = titles(f); body.append(f'<li>{esc(t)} · {esc(k)}</li>')
    body.append('</ul></div>')
    for p in parts:
        a, b, c, d, lv = PARTS[p]
        body.append(f'<div class="partpage"><div class="a">{p}부 · {a}</div><div class="b">{c}<br>{b} — {d} · {lv}</div></div>')
        body += [episode_html(f) for f in eps[p]]
    hp = f'{OUT}/{name}.html'
    open(hp, 'w', encoding='utf-8').write(f'<!doctype html><html lang="da"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(body)}</body></html>')
    return hp

jobs = [([1], 'Hverdag_paa_Noerrebro_1부_가을', '1부 · Efterår (1–15화)'),
        ([2], 'Hverdag_paa_Noerrebro_2부_겨울', '2부 · Vinter (16–30화)'),
        ([3], 'Hverdag_paa_Noerrebro_3부_봄', '3부 · Forår (31–45화)'),
        ([4], 'Hverdag_paa_Noerrebro_4부_여름', '4부 · Sommer (46–60화)'),
        ([1, 2, 3, 4], 'Hverdag_paa_Noerrebro_전체', '전체 1–4부 (1–60화)')]
htmls = [build(*j) for j in jobs]
subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'print_pdf.js')] + htmls, check=True)
for h in htmls: os.remove(h)
