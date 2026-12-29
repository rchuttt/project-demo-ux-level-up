# Tạo 03-define/persona.html từ 03-define/persona.md. Chạy ở thư mục gốc.
import re, html

SRC = '03-define/persona.md'
md = open(SRC, encoding='utf-8').read()
meta, body = md.split('\n---\n', 1)


def inline(s):
    # Trang không hiện nhãn "giả định" và nguồn dẫn; persona.md vẫn giữ đủ
    s = re.sub(r'\[(?:S0\d(?:-\d{3})?|I\d{1,2}|(?:Insight )?\d)\]\([^)]*\)', '\x00', s)
    s = re.sub(r'\s*\((?:[^()]*\x00[^()]*|[^()]*giả định[^()]*)\)', '', s).replace('\x00', '')
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{html.escape(m[2])}">{m[1]}</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


def section(title, level=2):
    """Nội dung dưới heading bắt đầu bằng title, đến heading cùng cấp hoặc cao hơn."""
    m = re.search(rf'^{"#" * level} {re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,{level}}} |\Z)', body, re.M | re.S)
    if not m:
        raise SystemExit(f'Thiếu mục "{title}" trong {SRC}')
    return m[1].strip()


def field(label):
    return re.search(rf'^\*\*{re.escape(label)}:\*\* (.*)$', body, re.M)[1]


def rows(block):
    out = [[c.strip() for c in l.strip('|').split('|')] for l in block.split('\n') if l.startswith('|')]
    return out[2:]


def bullets(block):
    return [m[1] for m in re.finditer(r'^(?:-|\d+\.) (.*)$', block, re.M)]


def paras(block):
    return [p for p in block.split('\n\n') if p and not p.startswith(('#', '-', '|', '>'))]


name = field('Tên (giả định)')
role = field('Role')
quote = re.search(r'^> (“.*)$', body, re.M)[1]
intro = ' '.join(l.lstrip('> ') for l in body.strip().split('\n\n## ')[0].split('\n') if l.startswith('>') and l.strip('> '))
about = rows(section('Demographic', 3))
device = bullets(section('Device', 3))
story_block = section('Story motivation', 3)
story = paras(story_block)
drivers = bullets(story_block)
goals = bullets(section('Goals', 3))
needs = bullets(section('Core needs', 3))
pains = rows(section('Nỗi đau'))
behave_sec = section('Hành vi hiện tại')
behaviours = []
for m in re.finditer(r'^### (B\d)\. ([^\n]*)\n(.*?)(?=^### |^\*\*Khác nhau|\Z)', behave_sec, re.M | re.S):
    rival = re.search(r'^\*Đối thủ:\* (.*)$', m[3], re.M)
    behaviours.append((m[1], m[2], bullets(m[3]), rival[1] if rival else ''))
differ = re.search(r'^\*\*Khác nhau[^\n]*$', behave_sec, re.M)[0]

def ul(items, tag='ul'):
    return f'<{tag}>' + ''.join(f'<li>{inline(i)}</li>' for i in items) + f'</{tag}>'


about_html = ''.join(
    f'<div><dt>{inline(k)}</dt><dd>{inline(v)}</dd></div>'
    for k, v, _ in about)
pain_html = ''.join(f'<li><b>{inline(i)}</b> {inline(text)}</li>' for i, text, *_ in pains)  # text = cột Tóm tắt
beh_html = ''.join(f'<li><b>{b}:</b> {inline(t)}</li>' for b, t, *_ in behaviours)

# Hình minh hoạ tự vẽ: người cầm điện thoại, xung quanh là hoá đơn
art = '''<svg viewBox="0 0 300 330" role="img" aria-label="Hình minh hoạ persona" fill="#fff" stroke="#111" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<g transform="rotate(-14 52 92)"><path d="M24 52h56v80l-9-7-10 7-9-7-10 7-9-7-9 7z"/><path d="M36 72h32M36 88h32M36 104h20" fill="none"/></g>
<g transform="rotate(12 252 122)"><path d="M228 88h50v70l-8-6-9 6-8-6-9 6-8-6-8 6z"/><path d="M238 106h30M238 120h30M238 134h18" fill="none"/></g>
<path d="M58 330c4-78 40-112 92-112s88 34 92 112z"/>
<path d="M128 194v28c10 16 34 16 44 0v-28"/>
<circle cx="150" cy="138" r="64"/>
<path d="M86 140c-8-58 24-90 68-88 40 0 66 28 60 82-22-4-44-18-56-40-14 26-42 42-72 46z" fill="#111"/>
<circle cx="128" cy="146" r="4" fill="#111"/><circle cx="174" cy="146" r="4" fill="#111"/>
<path d="M150 152l-5 18h9M132 182q18 12 36 0" fill="none"/>
<rect x="166" y="240" width="52" height="84" rx="10" transform="rotate(8 192 282)"/>
<path d="M180 262h26M179 276h26M178 290h16" fill="none"/>
<path d="M92 330c6-36 34-52 76-42" fill="none"/>
</svg>'''

page = '''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Persona: ''' + html.escape(name) + '''</title>
<style>
:root{--accent:#e8456b;--panel:#fa4d75;--head:#2b0a5e;--ink:#1c1b22;--mute:#6b6775;--bg:#eef0f3}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1500px;margin:0 auto;padding:16px 20px 40px}
a{color:#4b2aa8;text-decoration-thickness:1px;text-underline-offset:2px}
h1,h2,h3{color:var(--head);line-height:1.25;margin:0}
h1{font-size:34px}h2{font-size:21px;margin:0 0 10px}h3{font-size:15px}
.back{font:inherit;border:1px solid #cfccd6;border-radius:8px;background:#fff;padding:6px 12px;cursor:pointer;margin-bottom:12px}
.hero{display:grid;grid-template-columns:260px 1fr;background:#fff;border-radius:28px;overflow:clip;box-shadow:0 8px 24px -14px rgba(30,20,60,.35)}
.side{background:var(--panel);display:flex;align-items:flex-end;justify-content:center}
.side svg{width:100%;max-width:320px;height:auto;display:block;position:sticky;bottom:0}
.who{padding:30px 34px;min-width:0}
.role{margin:4px 0 0}
.quote{margin:12px 0 22px;color:var(--accent);font-weight:700;font-size:16px}
.two{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px 28px;align-content:start}
dl{margin:0}dl>div{display:grid;grid-template-columns:110px 1fr;gap:8px;padding:5px 0;border-bottom:1px solid #eeecf2}
dt{font-weight:700}dd{margin:0}
details{font-size:12px;color:var(--mute)}summary{cursor:pointer}
p{margin:0 0 8px}ul,ol{margin:0;padding-left:18px}li{margin-bottom:6px}
.block{margin-top:28px}
.card{background:#fff;border-radius:14px;padding:18px 20px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}
ul.plain{list-style:none;padding:0}ul.plain li{padding-bottom:8px;border-bottom:1px solid #eeecf2}
blockquote{margin:0;padding-left:10px;border-left:3px solid #f6c3cf;color:#4a4754;font-size:13px}
.tag{font-size:11px;font-weight:700;border-radius:99px;padding:2px 9px;background:#eceaf0;color:#55515f}
.tag.high{background:#ffd9e0;color:#9b1037}.tag.medium{background:#ffedc2;color:#7a5200}
.two h3{margin:14px 0 6px}.two h2+h3{margin-top:0}
.rival{margin:10px 0 0!important;padding-top:8px;border-top:1px dashed #d8d5de;font-size:13px;color:var(--mute)}
.note{font-size:13px;color:var(--mute);margin:14px 0 0}
.warn{background:#fff7db;border:1px solid #f0dc9a}
.meta{margin-top:20px;font-size:12px;color:var(--mute);display:flex;flex-wrap:wrap;gap:4px 18px}
dialog{border:0;border-radius:14px;max-width:560px;width:calc(100% - 40px);padding:20px 22px;box-shadow:0 20px 60px rgba(20,10,50,.35)}
dialog::backdrop{background:rgba(20,10,40,.4)}
dialog p{max-height:55vh;overflow:auto}
@media(max-width:1100px){.two{grid-template-columns:1fr 1fr}}
@media(max-width:860px){.hero{grid-template-columns:1fr}.side svg{max-width:220px}.two{grid-template-columns:1fr}.who{padding:22px}.grid{grid-template-columns:1fr}}
@media print{.back{display:none}body{background:#fff}.card,li{break-inside:avoid;border:1px solid #ddd}}
</style>
<style>
'''+open('theme.css',encoding='utf-8').read()+'''</style>
<script>
'''+open('theme.js',encoding='utf-8').read()+'''</script>
<style>
'''+'h1,h2,h3{font-family:inherit}\n@media screen{.hero{grid-template-columns:1fr}.side svg{max-width:220px}.two{grid-template-columns:repeat(2,minmax(0,1fr))}.who{padding:24px}.grid{grid-template-columns:1fr}}\n@media screen and (max-width:600px){.two{grid-template-columns:1fr}}\n.dark{--ink:#ededed;--mute:#a3a3a3;--head:#f5f5f5;--bg:var(--ui-bg)}\n.dark .hero,.dark .card,.dark dialog{background:var(--ui-side);color:var(--ink)}\n.dark a{color:#c4b5fd}.dark blockquote{color:#d4d4d4}\n.dark .tag{background:var(--ui-muted);color:#d4d4d4}.dark .tag.high{background:#4c1220;color:#fda4af}.dark .tag.medium{background:#4a2f05;color:#fcd34d}\n.dark .warn{background:#2e2506;border-color:#6b5510}.dark dl>div,.dark ul.plain li{border-color:var(--ui-border)}'+'''
@media print{.ui-top{display:none}}
</style></head><body>
<header class="ui-top"><button class="back ui-back" type="button" onclick="history.length>1?history.back():location.href='../index.html'">← Back</button><span class="grow"></span><button class="icon-btn" type="button" data-theme-toggle aria-label="Đổi giao diện sáng/tối"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></header>
<main>
<section class="hero"><div class="side">''' + art + '''</div><div class="who">
<h1>''' + inline(name) + '''</h1><p class="role">''' + inline(role) + '''</p>
<p class="quote">''' + inline(quote) + '''</p>
<div class="two">
<div><h2>About</h2><dl>''' + about_html + '''</dl></div>
<div><h2>Story</h2>''' + ''.join(f'<p>{inline(p)}</p>' for p in story[:1]) + '''</div>
<div><h2>Motivation &amp; Goals</h2>''' + ul(drivers + goals) + '''</div>
<div><h2>Pain points</h2><ul class="plain">''' + pain_html + '''</ul></div>
<div><h2>Core needs</h2>''' + ul(needs, 'ol') + '''</div>
<div><h2>Behaviors</h2><ul class="plain">''' + beh_html + '''</ul>''' + '''<h2 style="margin-top:22px">Device</h2>''' + ul(device) + '''</div>
</div></div></section>
</main>
</body></html>
'''
open('03-define/persona.html', 'w', encoding='utf-8').write(page)
print(len(about), len(needs), len(pains), len(behaviours))
