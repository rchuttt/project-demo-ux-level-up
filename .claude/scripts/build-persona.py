# Tạo 03-define/persona.html từ 03-define/persona-v2.md. Chạy ở thư mục gốc.
import re, html

SRC = '03-define/persona-v2.md'
md = open(SRC, encoding='utf-8').read()
meta, body = md.split('\n---\n', 1)


def inline(s):
    # Trang không hiện nhãn "giả định" và nguồn dẫn; persona-v2.md vẫn giữ đủ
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
about = rows(section('Demographic', 3))
device = bullets(section('Device', 3))
story_block = section('Story motivation', 3)
story = paras(story_block)
drivers = bullets(story_block)
goals = bullets(section('Goals', 3))
needs = bullets(section('Core needs', 3))
pains = rows(section('Nỗi đau'))
behaviours = [f'**{m[1]}:** ' + ' '.join(bullets(m[2])) for m in re.finditer(
    r'^### B\d\. ([^\n]*)\n(.*?)(?=^##|\Z)', section('Hành vi hiện tại'), re.M | re.S)]

def ul(items, tag='ul'):
    return f'<{tag}>' + ''.join(f'<li>{inline(i)}</li>' for i in items) + f'</{tag}>'


# Mọi mục dùng chung một kiểu danh sách; chỉ lấy phần chính, không lấy phụ lục
pain_items = [text for _, text, *_ in pains]  # cột Tóm tắt

# Hình minh hoạ tự vẽ: người cầm điện thoại, xung quanh là hoá đơn
art = '''<svg viewBox="0 0 300 330" preserveAspectRatio="xMidYMax meet" role="img" aria-label="Hình minh hoạ persona" fill="#fff" stroke="#171717" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<g transform="rotate(-14 52 92)"><path d="M24 52h56v80l-9-7-10 7-9-7-10 7-9-7-9 7z"/><path d="M36 72h32M36 88h32M36 104h20" fill="none"/></g>
<g transform="rotate(12 252 122)"><path d="M228 88h50v70l-8-6-9 6-8-6-9 6-8-6-8 6z"/><path d="M238 106h30M238 120h30M238 134h18" fill="none"/></g>
<path d="M58 330c4-78 40-112 92-112s88 34 92 112z"/>
<path d="M128 194v28c10 16 34 16 44 0v-28"/>
<circle cx="150" cy="138" r="64"/>
<path d="M86 140c-8-58 24-90 68-88 40 0 66 28 60 82-22-4-44-18-56-40-14 26-42 42-72 46z" fill="#171717"/>
<circle cx="128" cy="146" r="4" fill="#171717"/><circle cx="174" cy="146" r="4" fill="#171717"/>
<path d="M150 152l-5 18h9M132 182q18 12 36 0" fill="none"/>
<rect x="166" y="240" width="52" height="84" rx="10" transform="rotate(8 192 282)"/>
<path d="M180 262h26M179 276h26M178 290h16" fill="none"/>
<path d="M92 330c6-36 34-52 76-42" fill="none"/>
</svg>'''

def icon(d):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'


ICONS = {
    'Tuổi': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    'Kiểu chuyến đi': '<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    'Cách nhóm trả tiền': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 14.5h2"/>',
    'Mức quen công nghệ': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 17.5h2"/>',
}
facts = ''
for k, v, *_ in about:
    # Hai mục này chỉ giữ trong persona-v2.md, không hiện trên trang
    if k in ('Cách nhóm trả tiền', 'Mức quen công nghệ') or v.startswith('Chưa đủ dữ liệu'):
        continue
    text = f'{v} tuổi' if k == 'Tuổi' else v
    facts += f'<li title="{html.escape(k)}">{icon(ICONS.get(k, ""))}<span class="sr">{inline(k)}: </span>{inline(text)}</li>'


def block(title, content, cls=''):
    return f'<section class="{cls}"><h2>{title}</h2>{content}</section>'


CSS = '''
*{box-sizing:border-box}
body{margin:0}
@media screen{main{max-width:1600px;padding:16px}}
.persona{font-size:14px;line-height:1.5;display:grid;grid-template-columns:minmax(0,28%) minmax(0,1fr);border:1px solid var(--ui-border);border-radius:16px;overflow:clip;background:var(--ui-bg)}
.portrait{display:flex;flex-direction:column;border-right:1px solid var(--ui-border)}
.frame{display:flex;flex-direction:column;flex:1 1 0;min-height:17em;padding-top:.8em;background:oklch(.922 0 0)}
.dark .frame{background:oklch(.32 0 0)}
.frame>svg{display:block;flex:1 1 0;min-height:0;width:100%}
blockquote{margin:.6em;padding:.55em .8em;border-radius:8px;background:oklch(.205 0 0 / 88%);color:oklch(.985 0 0);font-size:.85em;font-weight:500;line-height:1.4;text-align:center;text-wrap:balance}
.intro{padding:1.1em 1.4em 0}
.portrait .card{margin:1em 1.4em 1.4em;padding:1em 1.2em;border-radius:12px;background:var(--ui-muted)}
.info{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.6em 1.8em;padding:1.8em;align-content:space-evenly}
h1{margin:0;font-size:2.1em;font-weight:500;letter-spacing:-.02em;line-height:1.2}
h2{margin:0 0 .7em;font-size:1.2em;font-weight:600;line-height:1.3}
h2::after{content:"";display:block;width:2.2em;height:3px;margin-top:.3em;border-radius:2px;background:var(--ui-fg)}
p{margin:0}
.muted{color:var(--ui-mfg)}
.facts{list-style:none;margin:.8em 0 0;padding:0;color:var(--ui-mfg)}
.facts li{display:flex;gap:.7em;align-items:flex-start}
.ic{flex:none;width:1.25em;height:1.25em;margin-top:.12em;fill:none;stroke:var(--ui-fg);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
section ul:not(.facts){margin:0;padding-left:1.2em}
li{margin-bottom:.4em}
.wide{grid-column:span 2}
.wide ul{columns:2;column-gap:2.2em}
.wide li{break-inside:avoid}
@media(max-width:1000px){.info{grid-template-columns:repeat(2,minmax(0,1fr))}.wide{grid-column:1/-1}.persona{grid-template-columns:minmax(0,34%) minmax(0,1fr)}}
@media(max-width:760px){.persona{grid-template-columns:1fr}.portrait{border-right:0}.frame{flex:none;height:360px}.info{grid-template-columns:1fr}.wide ul{columns:1}}
@media print{.persona{border:0}li{break-inside:avoid}blockquote{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
'''

# Thu nhỏ cỡ chữ cho tới khi cả persona vừa một màn hình (không áp dụng cho điện thoại và bản in)
FIT = '''<script>
(function(){
var card=document.querySelector('.persona');
function fit(){
card.style.fontSize='';card.style.minHeight='';
if(innerWidth<=760)return;
var room=innerHeight-(card.getBoundingClientRect().top+scrollY)-16,size=16;
card.style.minHeight=room+'px';card.style.fontSize=size+'px';
while(card.offsetHeight>room+1&&size>9){size-=.25;card.style.fontSize=size+'px';}
}
addEventListener('resize',fit);addEventListener('load',fit);
addEventListener('beforeprint',function(){card.style.fontSize='';card.style.minHeight='';});
addEventListener('afterprint',fit);
if(document.fonts)document.fonts.ready.then(fit);
fit();
})();
</script>'''

page = '''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Persona: ''' + html.escape(name) + '''</title>
<style>
'''+open('theme.css',encoding='utf-8').read()+'''</style>
<script>
'''+open('theme.js',encoding='utf-8').read()+'''</script>
<style>'''+CSS+'''</style></head><body>
<header class="ui-top"><button class="back ui-back" type="button" onclick="history.length>1?history.back():location.href='../index.html'">← Back</button><span class="grow"></span><button class="icon-btn" type="button" data-theme-toggle aria-label="Đổi giao diện sáng/tối"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></header>
<main>
<article class="persona">
<div class="portrait"><div class="frame">''' + art + '''<blockquote>''' + inline(quote) + '''</blockquote></div>
<section class="intro"><h1>''' + inline(name) + '''</h1><p>''' + inline(role) + '''</p><p class="muted">Persona tổng hợp</p><ul class="facts">''' + facts + '''</ul></section>
''' + block('Device', ul(device), 'card') + '''
</div>
<div class="info">
''' + block('Motivation', ul(drivers)) + block('Goals', ul(goals)) + '''
''' + block('Core needs', ul(needs)) + block('Pain points', ul(pain_items)) + '''
''' + block('Behaviors', ul(behaviours), 'wide') + '''
</div>
</article>
</main>
''' + FIT + '''
</body></html>
'''
open('03-define/persona.html', 'w', encoding='utf-8').write(page)
print(len(about), len(needs), len(pains), len(behaviours))
