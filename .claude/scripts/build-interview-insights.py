# Tạo 02-research/interview-insights/Interview-insights-v1.html từ file .md cùng tên
# và 13 file insight mà bảng trỏ tới. Chạy ở thư mục gốc.
import re, html

DIR = '02-research/interview-insights/'
md = open(DIR + 'Interview-insights-v1.md', encoding='utf-8').read()
e = html.escape

def link(m):
    text, url = m[1], m[2]
    t = re.match(r'\.\./interviews/(transcipt/S\d\d\.md)', url)
    if t:  # transcript mở bằng trình xem .md của hub
        url = '../../index.html#02-research/interviews/' + t[1]
    elif url.startswith('Interview-insights-'):  # link về "Cách đọc" ở chính trang này
        return text
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'

def inline(s):
    s = e(s, quote=False)
    s = re.sub(r'\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)', link, s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)

def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def blocks(text):
    out = []
    for b in re.split(r'\n\s*\n', text.strip()):
        lines = b.split('\n')
        if b.startswith('## '):
            out.append(f'<h3>{inline(lines[0][3:])}</h3>')
            if lines[1:]: out.append(blocks('\n'.join(lines[1:])))
        elif b.startswith('|'):
            head = ''.join(f'<th>{inline(c)}</th>' for c in cells(lines[0]))
            body = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells(l)) + '</tr>' for l in lines[2:])
            out.append(f'<div class="table-wrap"><table class="table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif b.startswith('- '):
            items = ''.join('<li>' + inline(re.sub(r'^- (\[ \] )?', lambda m: '☐ ' if m[1] else '', l)) + '</li>' for l in lines)
            out.append(f'<ul>{items}</ul>')
        else:
            out.append(f'<p>{inline(b)}</p>')
    return ''.join(out)

guide = re.search(r'^## Cách đọc\n(.*?)(?=^## )', md, re.M | re.S)[1]

def icon(d):
    return f'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
SEARCH = icon('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>')
NEXT = icon('<path d="m9 6 6 6-6 6"/>')

rows, dialogs = [], []
for iid, title, path, strength, severity in re.findall(r'^\| (I\d+) \| \[(.+?)\]\((.+?)\) \| (.+?) \| (.+?) \|$', md, re.M):
    body = open(DIR + path, encoding='utf-8').read().split('\n---\n', 1)[1]
    body = body[body.index('\n## '):]  # bỏ dòng trỏ về "Cách đọc"
    quotes = re.findall(r'^\| (S\d\d) \| .+? \| (.+?) \|', body, re.M)
    people = sorted({s for s, kind in quotes if kind == 'Ủng hộ'})
    level, count = re.match(r'(\w+) \((\d+)/', strength).groups()
    assert int(count) == len(people), (iid, strength, people)
    avatars = ''.join(f'<span class="av">{x}</span>' for x in people)
    rank = {'Cao': 3, 'Trung bình': 2, 'Thấp': 1}[severity]
    rows.append(f'<tr data-id="{iid}" data-n="{iid[1:]}" data-people="{count}" data-quotes="{len(quotes)}" data-rank="{rank}" data-level="{level}" data-sev="{e(severity)}">'
                f'<td><div class="name"><span class="iid">{iid}</span><button type="button" class="open">{e(title)}</button></div></td>'
                f'<td class="num">{len(quotes)}</td><td><div class="avs">{avatars}</div></td><td class="soft">{e(strength)}</td>'
                f'<td><span class="badge" data-variant="{dict(Cao="destructive", Thấp="outline").get(severity, "secondary")}" data-sev="{e(severity)}">{e(severity)}</span></td></tr>')
    dialogs.append(f'<dialog id="{iid}" aria-labelledby="{iid}-t"><header><h2 id="{iid}-t">{iid}. {e(title)}</h2><button type="button" class="close btn" data-variant="outline" data-size="sm">Đóng ✕</button></header>'
                   f'<p class="tags"><span class="badge" data-variant="secondary">Evidence strength: {e(strength)}</span><span class="badge" data-variant="{dict(Cao="destructive", Thấp="outline").get(severity, "secondary")}" data-sev="{e(severity)}">Severity: {e(severity)}</span></p>{blocks(body)}</dialog>')

page = '''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Interview insights</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/basecoat-css@1.4.7/dist/basecoat.cdn.min.css">
<style>
'''+open('02-research/research.css',encoding='utf-8').read()+'''</style>
<style>
'''+open('theme.css',encoding='utf-8').read()+'''</style>
<script>
'''+open('theme.js',encoding='utf-8').read()+'''</script>
</head><body>
<div class="top"><button id="back" class="btn" data-variant="outline" data-size="sm" type="button" onclick="history.length>1?history.back():location.href=\'../../index.html\'">← Back</button><h1>Interview insights · S01–S08</h1><button class="icon-btn" type="button" data-theme-toggle aria-label="Đổi giao diện sáng/tối"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></div>
<main>
<details class="acc"><summary><h2>How to read</h2></summary><div class="acc-body">''' + blocks(guide) + '''</div></details>
<h2>Insights</h2>
<div class="bar">
<label class="search">''' + SEARCH + '''<input id="q" type="search" placeholder="Tìm insight, quote hoặc mã (S03-012)" aria-label="Tìm insight"></label>
<select class="select" id="level" aria-label="Evidence"><option value="">Select evidence</option><option>High</option><option>Medium</option><option>Weak</option></select>
<select class="select" id="sev" aria-label="Severity"><option value="">Select severity</option><option>Cao</option><option>Trung bình</option><option>Thấp</option></select>
<button type="button" class="btn" data-variant="link" id="clear" disabled>Clear</button>
</div>
<div class="table-wrap list-wrap"><div><table class="table list"><thead><tr>
<th aria-sort="ascending"><button type="button" data-sort="n">Insight</button></th><th class="num"><button type="button" data-sort="quotes">Quote</button></th><th>Mentioned by</th>
<th><button type="button" data-sort="people">Evidence</button></th>
<th><button type="button" data-sort="rank">Severity</button></th>
</tr></thead><tbody>''' + ''.join(rows) + '''</tbody></table></div>
<p id="empty" hidden>Không có insight nào khớp.</p>
<div class="foot"><span id="range" aria-live="polite"></span><nav id="pages" aria-label="Phân trang"></nav></div></div>
</main>
''' + '\n'.join(dialogs) + '''
<script>
const rows=[...document.querySelectorAll('.list tbody tr')];
// tìm không phân biệt hoa thường và dấu
const norm=s=>s.toLowerCase().replace(/đ/g,'d').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');
const index=rows.map(r=>norm(r.textContent+' '+document.getElementById(r.dataset.id).textContent));
rows.forEach(r=>r.onclick=()=>{const d=document.getElementById(r.dataset.id);d.showModal();d.scrollTop=0;});
document.querySelectorAll('dialog').forEach(d=>{
  d.querySelector('.close').onclick=()=>d.close();
  d.onclick=ev=>{if(ev.target!==d)return;const b=d.getBoundingClientRect();
    if(ev.clientX<b.left||ev.clientX>b.right||ev.clientY<b.top||ev.clientY>b.bottom)d.close();};
});
const PER=10, $=id=>document.getElementById(id), tbody=document.querySelector('.list tbody');
const text=new Map(rows.map((r,i)=>[r,index[i]]));
let order=[...rows], page=1;
function draw(){
  const k=norm($('q').value.trim()), lv=$('level').value, sv=$('sev').value;
  $('clear').disabled=!($('q').value||lv||sv);
  const hit=order.filter(r=>text.get(r).includes(k)&&(!lv||r.dataset.level===lv)&&(!sv||r.dataset.sev===sv));
  const total=Math.max(1,Math.ceil(hit.length/PER));
  page=Math.min(page,total);
  const from=(page-1)*PER, shown=new Set(hit.slice(from,from+PER));
  order.forEach(r=>{r.hidden=!shown.has(r);tbody.append(r);});
  $('empty').hidden=hit.length>0;
  $('range').textContent=hit.length?`${from+1}–${from+shown.size} / ${hit.length} insight`:'0 insight';
  const btn=(label,to,off,now,aria)=>{const b=document.createElement('button');b.type='button';b.className='btn';b.dataset.size='sm';b.dataset.variant=now?'secondary':'outline';b.textContent=label;b.disabled=off;
    if(now)b.setAttribute('aria-current','page');if(aria)b.setAttribute('aria-label',aria);
    b.onclick=()=>{page=to;draw();};return b;};
  $('pages').replaceChildren(btn('‹',page-1,page===1,false,'Trang trước'),
    ...Array.from({length:total},(_,i)=>btn(i+1,i+1,false,i+1===page)),
    btn('›',page+1,page===total,false,'Trang sau'));
}
['q','level','sev'].forEach(id=>$(id).addEventListener('input',()=>{page=1;draw();}));
$('clear').onclick=()=>{['q','level','sev'].forEach(id=>$(id).value='');page=1;draw();};
document.querySelectorAll('[data-sort]').forEach(b=>b.onclick=()=>{
  const th=b.closest('th'), key=b.dataset.sort, was=th.getAttribute('aria-sort');
  // lần bấm đầu: ID tăng dần, các cột số giảm dần
  const dir=was?(was==='ascending'?'descending':'ascending'):(key==='n'?'ascending':'descending');
  document.querySelectorAll('th[aria-sort]').forEach(x=>x.removeAttribute('aria-sort'));
  th.setAttribute('aria-sort',dir);
  const sign=dir==='ascending'?1:-1;
  order.sort((a,c)=>sign*(a.dataset[key]-c.dataset[key])||a.dataset.n-c.dataset.n);
  page=1;draw();
});
draw();
</script></body></html>
'''
open(DIR + 'Interview-insights-v1.html', 'w', encoding='utf-8').write(page)
print(len(rows), 'insight,', len(dialogs), 'popup')
