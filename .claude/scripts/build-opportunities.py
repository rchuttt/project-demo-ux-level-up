# Tạo 03-define/opportunities.html từ 03-define/opportunities.md. Chạy ở thư mục gốc.
# Trang không hiện mục "Câu hỏi để explore thêm" của file .md.
import re, html

SRC = '03-define/opportunities.md'
md = open(SRC, encoding='utf-8').read()


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',
               lambda m: f'<a href="{html.escape(m[2])}">{m[1]}</a>', s)
    return re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


lines = md.split('\n')

# Bảng chính: | n | problem<br><br>nguồn | **On.** opportunity | tác động |
main = []
for line in lines:
    if re.match(r'\| \d+ \|', line):
        num, problem, opp, impact = cells(line)
        statement, sources = problem.split('<br><br>')
        main.append((num, statement, sources, re.sub(r'^\*\*O\d+\.\*\* ', '', opp), impact))

# Bảng opportunity con
subs = {}
for line in lines:
    m = re.match(r'\| O(\d+)\.\d+ \|', line)
    if m:
        subs.setdefault(m[1], []).append(cells(line))
        continue

if not main or any(n not in subs for n, *_ in main):
    raise SystemExit(f'Thiếu bảng chính hoặc opportunity con trong {SRC}')

tabs, panels = '', ''
for num, statement, sources, opp, impact in main:
    first = num == main[0][0]
    short = re.match(r'\*\*([^*]+)\*\*', statement)[1]
    tabs += (f'<button type="button" role="tab" id="t{num}" aria-controls="p{num}" '
             f'aria-selected="{str(first).lower()}"><small>Map {num}</small><span>{inline(short)}</span></button>')
    kids = ''.join(
        f'<li><article><small>Opportunity {sid[1:]}</small><p>{inline(text)}</p>'
        f'<div class="src">{inline(src).replace(", ", " ")}</div></article></li>'
        for sid, text, src in subs[num])
    panels += f'''<section role="tabpanel" id="p{num}" aria-labelledby="t{num}"{"" if first else " hidden"}>
<h2>Problem {num}</h2>
<p class="problem">{inline(statement)}</p>
<div class="src">{inline(sources).replace(", ", " ")}</div>
<div class="scroll"><div class="tree">
<div class="root"><small>Opportunity {num} · Tác động: {inline(impact)}</small><p>{inline(opp)}</p></div>
<ul style="--n:{len(subs[num])}">{kids}</ul>
</div></div>
</section>'''

page = """<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Opportunity maps</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#f6f6f6;color:#2b2e45;font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1280px;margin:0 auto;padding:20px 24px 48px}
a{color:inherit;text-underline-offset:2px}
small,.src{font:11px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.08em;color:#56657f}
small{display:block;text-transform:uppercase}
h1,h2{font-family:"Instrument Serif",Lora,Georgia,serif;font-weight:600;line-height:1.2;margin:0}
h1{font-size:34px;margin:6px 0 18px}
h2{font-size:24px;margin-top:24px}
.back{font:inherit;border:1px solid #c9ccd4;border-radius:8px;background:#fff;color:inherit;padding:5px 12px;cursor:pointer;margin-bottom:14px}
[role=tablist]{display:flex;overflow-x:auto;overflow-y:hidden;border-bottom:2px solid #d5d7dd;gap:4px}
[role=tab]{flex:1 0 140px;font:600 13px/1.4 inherit;font-family:inherit;text-align:left;background:none;border:0;border-bottom:3px solid transparent;padding:8px 10px;color:#56657f;cursor:pointer}
[role=tab][aria-selected=true]{color:#2b2e45;border-bottom-color:#d8461b}
.problem{max-width:820px;margin:8px 0 4px}
.scroll{overflow-x:auto;padding:28px 0 8px}
.tree{min-width:max-content;display:flex;flex-direction:column;align-items:center}
.root{width:520px;text-align:center;background:#f4e7e3;border:2px solid #d8461b;border-radius:10px;padding:16px 20px}
.root small{color:#d8461b}
.root p{margin:6px 0 0;font-weight:700;font-size:17px}
.tree ul{display:flex;list-style:none;margin:0;padding:28px 0 0;position:relative}
.tree ul::before{content:"";position:absolute;top:0;left:50%;height:28px;border-left:1.5px solid #56657f}
.tree li{width:232px;padding:28px 8px 0;position:relative;display:flex}
.tree li::before{content:"";position:absolute;top:0;left:0;right:0;border-top:1.5px solid #56657f}
.tree li:first-child::before{left:50%}
.tree li:last-child::before{right:50%}
.tree li::after{content:"";position:absolute;top:0;left:50%;height:27px;border-left:1.5px solid #56657f}
article{flex:1;display:flex;flex-direction:column;background:#fff;border:1.5px solid #2b2e45;border-radius:8px;padding:12px 14px;text-align:center}
article p{margin:8px 0 12px;font-weight:600;flex:1}
.src a{display:inline-block;margin-right:8px}
@media(max-width:700px){
main{padding:14px}
.scroll{overflow:visible}
.tree{min-width:0;align-items:stretch}
.root{width:auto}
.tree ul{flex-direction:column;padding:0 0 0 18px;margin-left:12px}
.tree ul::before{display:none}
.tree li{width:auto;padding:12px 0 0 18px}
.tree li::before,.tree li:first-child::before,.tree li:last-child::before{left:-18px;right:auto;width:36px;top:50%}
.tree li::after{left:-18px;top:0;height:100%}
.tree li:last-child::after{height:50%}
}
@media print{.back,[role=tablist]{display:none}section[hidden]{display:block}section{break-after:page}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}@page{size:A4 landscape;margin:8mm}}
</style>
<style>
"""+open('theme.css',encoding='utf-8').read()+"""</style>
<script>
"""+open('theme.js',encoding='utf-8').read()+"""</script>
<style>
"""+'h1,h2{font-family:inherit}\n.dark article{background:var(--ui-side);border-color:#a3a3a3}\n.dark small,.dark .src,.dark [role=tab]{color:var(--ui-mfg)}\n.dark [role=tab][aria-selected=true]{color:var(--ui-fg)}\n.dark [role=tablist]{border-color:var(--ui-border)}\n.dark .root{background:#2a1710}'+"""
@media screen{main{max-width:1360px}[role=tablist]{overflow:visible}[role=tab]{flex:1 1 0;min-width:0}}
/* 8 tab luôn một hàng: màn hẹp chỉ hiện số Map, tên vẫn còn cho trình đọc màn hình */
@media screen and (max-width:1000px){[role=tablist]{gap:2px}[role=tab]{padding:10px 0;text-align:center}[role=tab] small{letter-spacing:0;white-space:nowrap}[role=tab] span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}[role=tab]{position:relative}}
@media print{.ui-top{display:none}}
</style></head><body>
<header class="ui-top"><button class="back ui-back" type="button" onclick="history.length>1?history.back():location.href='../index.html'">← Back</button><span class="grow"></span><button class="icon-btn" type="button" data-theme-toggle aria-label="Đổi giao diện sáng/tối"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></header>
<main>
<small>Opportunity maps · Chia tiền nhóm đi chơi</small>
<h1>""" + f'{len(main)} vấn đề và các opportunity con' + """</h1>
<div role="tablist">""" + tabs + """</div>
""" + panels + """
</main>
<script>
var tabs=[].slice.call(document.querySelectorAll('[role=tab]'));
function pick(tab){tabs.forEach(function(t){var on=t===tab;t.setAttribute('aria-selected',on);document.getElementById(t.getAttribute('aria-controls')).hidden=!on});}
tabs.forEach(function(t){t.addEventListener('click',function(){pick(t)})});
</script>
</body></html>
"""
open('03-define/opportunities.html', 'w', encoding='utf-8').write(page)
print(len(main), 'map,', sum(map(len, subs.values())), 'opportunity con')
