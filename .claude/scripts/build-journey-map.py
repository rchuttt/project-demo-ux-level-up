# Tạo 03-define/journey-map-v2.html từ 03-define/journey-map-v2.md. Chạy ở thư mục gốc.
# Trang không hiện mục "Ghi chú" và hàng "Job liên quan" của file .md.
import re, html

SRC = '03-define/journey-map-v2.md'
md = open(SRC, encoding='utf-8').read()
body = md.split('\n---\n', 1)[1]
title = re.search(r'^# (.*)$', md, re.M)[1]
section = re.search(r'^## (.*)$', body, re.M)[1]
main_job = re.search(r'^\*\*Main job:\*\* (.*)$', body, re.M)[1]


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',
               lambda m: f'<a class="src" href="{html.escape(m[2])}">{m[1]}</a>', s)
    s = s.replace('&lt;br&gt;', '<br>')
    s = re.sub(r'“([^”]*)”', r'<q>\1</q>', s)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


table = [[c.strip() for c in l.strip().strip('|').split('|')] for l in body.split('\n') if l.startswith('|')]
if len(table) < 3:
    raise SystemExit(f'Không tìm thấy bảng trong {SRC}')
stages = table[0][1:]
rows = [(r[0].strip('* '), r[1:]) for r in table[2:]]
if any(len(cells) != len(stages) for _, cells in rows):
    raise SystemExit('Số ô trong các hàng không khớp số giai đoạn')

COLORS = ['#bddfff', '#c0eae8', '#e0d5f9', '#fae49a', '#ffd5de', '#d3eec3', '#ffdcc0']
# Mức cảm xúc trong .md -> (emoji, độ cao trên đồ thị cao 180, càng lớn càng thấp)
MOODS = {'Ngại phải bắt bạn dùng': ('🙁', 105), 'Khó chịu': ('😣', 118), 'Rất mệt': ('😫', 136),
         'Cẩn trọng': ('🤔', 62), 'Muốn rõ ràng; phiền khi bị hỏi lại': ('😕', 92), 'Mệt, ngại': ('😩', 134)}

NONE = 'Chưa có dữ liệu'

data = dict(rows)


def row(prefix):
    for label, cells in data.items():
        if label.startswith(prefix):
            return cells
    raise SystemExit(f'Thiếu hàng "{prefix}" trong {SRC}')


def text(value):
    return f'<span class="none">{value}</span>' if value == NONE else inline(value)


n = len(stages)
line = 0


def band(label, contents, cls):
    """Một hàng: nhãn bên trái, mỗi giai đoạn một ô màu."""
    global line
    line += 1
    out = f'<div class="label {cls}" style="grid-row:{line}">{label}</div>'
    for i, c in enumerate(contents):
        out += f'<div class="cell {cls}" style="grid-row:{line};grid-column:{i + 2};--c:{COLORS[i % len(COLORS)]}">{c}</div>'
    return out


heads = []
for name in stages:
    num, title_ = name.split('. ', 1)
    heads.append(f'<h3>{num}. {inline(title_)}</h3>')

grid = band('', heads, 'head')
grid += band('Hành động', [text(c) for c in row('Hành động')], 'do')
grid += band('Touchpoints', [text(c) for c in row('Touchpoint')], 'touch')

# Đường cảm xúc: mỗi giai đoạn rộng 100 đơn vị
levels = row('Cảm xúc')
unknown = [m for m in levels if m not in MOODS]
if unknown:
    raise SystemExit(f'Chưa khai báo mức cảm xúc trong MOODS: {unknown}')
moods = [MOODS[m] for m in levels]
points = [(i * 100 + 50, m[1]) for i, m in enumerate(moods)]
points = [(0, points[0][1])] + points + [(n * 100, points[-1][1])]
segments = ''
for k, ((x1, y1), (x2, y2)) in enumerate(zip(points, points[1:])):
    mid = (x1 + x2) / 2
    segments += f'<path d="M{x1} {y1}C{mid} {y1} {mid} {y2} {x2} {y2}"/>'
faces = ''
for i, (face, y) in enumerate(moods):
    faces += (f'<span class="face" title="{levels[i]}" role="img" aria-label="{levels[i]}" style="left:{(i + .5) / n * 100:.3f}%;top:{y}px">{face}</span>'
              f'<span class="mood" style="left:{(i + .5) / n * 100:.3f}%;top:{y + 22}px;width:calc({100 / n:.3f}% - 30px)">{levels[i]}</span>')

grid += band('Cảm xúc<small>AI xếp từ lời người dùng</small>', [''] * n, 'curve')
grid += (f'<div class="chart" style="grid-row:{line};grid-column:2 / -1">'
         f'<svg viewBox="0 0 {n * 100} 180" preserveAspectRatio="none" aria-hidden="true">{segments}</svg>{faces}</div>')

grid += band('Lời người dùng', [inline(c) for c in row('Lời người dùng')], 'quote')
grid += band('Nỗi đau', [text(c) for c in row('Nỗi đau')], 'pain')
grid += band('Cơ hội<small>How might we</small>', [text(c) for c in row('Cơ hội')], 'opp')
grid += band('Bằng chứng', [text(c) for c in row('Bằng chứng')], 'proof')

page = """<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>""" + html.escape(title) + """</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#111;font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{padding:16px 24px 40px}
a{color:inherit;text-underline-offset:2px}
h1,.label{font-family:Lora,Georgia,"Times New Roman",serif}
h1{font-size:28px;line-height:1.25;margin:0}
h2{font-size:15px;margin:2px 0 20px;color:#666;font-weight:500}
.back{font:inherit;border:1px solid #ccc;border-radius:8px;background:#fff;padding:6px 12px;cursor:pointer;margin-bottom:12px}
.scroll{overflow-x:auto;padding-bottom:8px}
.map{display:grid;grid-template-columns:150px repeat(""" + str(n) + """,minmax(0,1fr));min-width:1400px}
.label{grid-column:1;align-self:stretch;display:flex;flex-direction:column;justify-content:center;position:sticky;left:0;z-index:4;background:#fff;font-size:19px;font-weight:600;padding:8px 10px 8px 0}
.label small{display:block;font:12px/1.4 -apple-system,sans-serif;color:#777;margin-top:2px}
.cell{margin:0 7px;padding:18px 16px;background:var(--c);min-width:0;overflow-wrap:break-word}
.cell.head{border-radius:18px 18px 0 0;border-bottom:4px solid #fff;text-align:center;padding:16px 10px}
.head h3{margin:0;font-size:14px;letter-spacing:.06em;text-transform:uppercase}
.head small{display:block;font-size:11px;opacity:.65}
.cell.proof{border-radius:0 0 18px 18px;font-size:12px;border-top:1px solid #fff}
.cell.curve{height:180px;padding:0}
.cell.quote{text-align:center;font-size:13px;padding-top:4px}
.chart{position:relative;height:180px;z-index:2}
.chart svg{display:block;width:100%;height:100%;overflow:visible}
.chart path{fill:none;stroke:#3f97f6;stroke-width:3.5;vector-effect:non-scaling-stroke;stroke-linecap:round}
.chart path.guess{stroke-dasharray:7 8}
.face{position:absolute;transform:translate(-50%,-50%);font-size:44px;line-height:1}
.face.empty{width:38px;height:38px;border-radius:50%;background:#fff;border:2px dashed #3f97f6;color:#3f97f6;font:700 18px/34px sans-serif;text-align:center}
q{font-style:italic;font-weight:600;quotes:"“" "”"}
.from{margin-top:4px;font-size:12px;opacity:.7}
.none{opacity:.55;font-style:italic;font-size:13px}
code{font:inherit;font-weight:700}
.notes{margin-top:22px;max-width:900px;font-size:13px;color:#555}
.notes ul{margin:6px 0 0;padding-left:18px}
@media(max-width:700px){main{padding:12px}.map{grid-template-columns:96px repeat(""" + str(n) + """,190px);min-width:0;width:max-content}.label{font-size:15px}}
@media print{.back{display:none}.scroll{overflow:visible}.map{min-width:0;grid-template-columns:80px repeat(""" + str(n) + """,minmax(0,1fr));font-size:9px}.label{position:static;font-size:11px}.cell{margin:0 2px;padding:6px 4px}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}@page{size:A4 landscape;margin:8mm}}
</style>
<style>
"""+open('theme.css',encoding='utf-8').read()+"""</style>
<script>
"""+open('theme.js',encoding='utf-8').read()+"""</script>
<style>
"""+'h1,.label{font-family:inherit}\nh1{font-weight:600}\n.dark h2,.dark .notes,.dark .label small{color:var(--ui-mfg)}\n.dark .label{background:var(--ui-bg)}\n/* ô màu pastel giữ chữ tối, cả ở dark theme */\n.cell,.mood{color:#111}\n.dark .cell.head{border-bottom-color:var(--ui-bg)}.dark .cell.proof{border-top-color:var(--ui-bg)}'+"""
@media screen{main{max-width:none}}
.job{margin:-10px 0 20px;max-width:900px}
.mood{position:absolute;transform:translateX(-50%);text-align:center;font-size:12px;line-height:1.35}
@media print{.ui-top{display:none}}
</style></head><body>
<header class="ui-top"><button class="back ui-back" type="button" onclick="history.length>1?history.back():location.href='../index.html'">← Back</button><span class="grow"></span><button class="icon-btn" type="button" data-theme-toggle aria-label="Đổi giao diện sáng/tối"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></header>
<main>
<h1>""" + inline(title) + """</h1>
<h2>""" + inline(section) + """</h2>
<p class="job"><b>Main job:</b> """ + inline(main_job) + """</p>
<div class="scroll"><div class="map">""" + grid + """</div></div>
</main>
</body></html>
"""
open('03-define/journey-map-v2.html', 'w', encoding='utf-8').write(page)
print(len(stages), 'giai đoạn,', len(rows), 'hàng')
