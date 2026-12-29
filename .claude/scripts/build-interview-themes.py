import re, html
md=open('02-research/interviews/Interview-themes-v1.md').read()
# bảng metadata lấy từ phần đầu file .md (trước dòng ---)
def meta_table(md):
    out=''
    for k,v in re.findall(r'^\| (Type|Version|Written by|Depends on|Created|Sources|Last Updated) \| (.*) \|$',md.split('\n---\n',1)[0],re.M):
        v=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',v)   # bỏ link markdown, giữ chữ
        out+='<tr><th>'+html.escape(k)+'</th><td>'+html.escape(v)+'</td></tr>'
    return '<div class="table-wrap meta"><table class="table"><tbody>'+out+'</tbody></table></div>'
themes=[]; cur=None; grp=None
for l in md.split('\n'):
    if l.startswith('## '):
        n=l[3:]; grp=None
        if n=='Tổng quan': cur=None; continue
        cur={'name':n,'groups':[]}; themes.append(cur)
        if n=='Unclassified':
            grp={'name':'Chưa thuộc chủ đề nào','sum':'','q':[]}; cur['groups'].append(grp)
    elif cur is None: continue
    elif l.startswith('### '): grp={'name':l[4:],'sum':'','q':[]}; cur['groups'].append(grp)
    elif l.startswith('> **Tóm tắt:**'): grp['sum']=l.split(':**',1)[1].strip()
    else:
        m=re.match(r'^- \*\*(S0\d-\d{3}):\*\* (.*)$',l)
        if m: grp['q'].append((m[1],m[2]))
where={}
for t in themes:
    for g in t['groups']:
        for c,_ in g['q']: where.setdefault(c,[]).append(g['name'])
e=html.escape
out=[]
for i,t in enumerate(themes):
    un=t['name']=='Unclassified'
    uniq=len({c for g in t['groups'] for c,_ in g['q']})
    cols=[]
    for g in t['groups']:
        cards=[]
        for c,q in g['q']:
            cards.append(f'<article class="note" data-code="{c}"><p>“{e(q)}”</p><footer>{c}</footer></article>')
        cols.append(f'<section class="col{" none" if un else ""}"><header><h3>{e(g["name"])}</h3></header><div class="sum"><p>{e(g["sum"])}</p><small>{len(g["q"])} trích dẫn - {len({c[:3] for c,_ in g["q"]})} người</small></div><div class="notes">{"".join(cards)}</div></section>')
    ppl=len({c[:3] for g in t['groups'] for c,_ in g['q']})
    meta=f'{uniq} trích dẫn - {ppl} người' if un else f'{len(t["groups"])} nhóm · {uniq} trích dẫn - {ppl} người'
    out.append(f'<details class="theme"{" open" if i==0 else ""}><summary><span>{e(t["name"])}</span><small>{meta}</small></summary><div class="board{" wrap" if un else ""}">{"".join(cols)}</div></details>')
page='''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Interview themes</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/basecoat-css@1.4.7/dist/basecoat.cdn.min.css">
<style>
'''+open('02-research/research.css',encoding='utf-8').read()+'''</style>
<style>
'''+open('theme.css',encoding='utf-8').read()+'''</style>
<script>
'''+open('theme.js',encoding='utf-8').read()+'''</script>
</head><body>
<div class="top"><button id="back" class="btn" data-variant="outline" data-size="sm" type="button" onclick="history.length>1?history.back():location.href=\'../../index.html\'">← Back</button><h1>Interview themes · S01–S08</h1>
<input id="q" class="input" type="search" placeholder="Tìm trong quote hoặc mã (S03-012)">
<button id="open" class="btn" data-variant="outline" data-size="sm">Mở tất cả</button><button id="close" class="btn" data-variant="outline" data-size="sm">Đóng tất cả</button><button class="icon-btn" type="button" data-theme-toggle aria-label="Đổi giao diện sáng/tối"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button></div>
<main>
<p class="desc">Quote là lời người tham gia, nguyên văn theo file transcript. Một quote có thể nằm ở nhiều nhóm.</p>
'''+meta_table(md)+'''
'''+'\n'.join(out)+'''
</main>
<script>
const themes=[...document.querySelectorAll('.theme')];
document.getElementById('open').onclick=()=>themes.forEach(t=>t.open=true);
document.getElementById('close').onclick=()=>themes.forEach(t=>t.open=false);
let saved=null;
document.getElementById('q').oninput=ev=>{
  const k=ev.target.value.trim().toLowerCase();
  if(k&&!saved) saved=themes.map(t=>t.open);
  themes.forEach(t=>{
    let any=false;
    t.querySelectorAll('.col').forEach(c=>{
      let hit=false;
      c.querySelectorAll('.note').forEach(a=>{
        const ok=!k||(a.dataset.code+' '+a.querySelector('p').textContent).toLowerCase().includes(k);
        a.hidden=!ok; hit=hit||ok;
      });
      c.hidden=!hit; any=any||hit;
    });
    t.hidden=!any; if(k) t.open=any;
  });
  if(!k&&saved){themes.forEach((t,i)=>t.open=saved[i]); saved=null;}
};
</script></body></html>
'''
open('02-research/interviews/Interview-themes-v1.html','w').write(page)
print(len(themes),sum(len(t['groups']) for t in themes),len(where),sum(map(len,where.values())))
