import re, html
md=open('02-research/interviews/Interview-themes-v1.md').read()
# bảng metadata lấy từ phần đầu file .md (trước dòng ---)
def meta_table(md):
    out=''
    for k,v in re.findall(r'^\*\*([^*:]+):\*\* (.*)$',md.split('\n---\n',1)[0],re.M):
        v=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',v)   # bỏ link markdown, giữ chữ
        out+='<tr><th>'+html.escape(k)+'</th><td>'+html.escape(v)+'</td></tr>'
    return '<table class="meta"><tbody>'+out+'</tbody></table>'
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
<style>
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#1c1b22;font:14px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.top{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #e6e4ea;padding:12px 20px;display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}
h1{font-size:18px;margin:0 auto 0 0}
input,button{font:inherit;border:1px solid #cfccd6;border-radius:8px;background:#fff;padding:6px 12px}
input{width:280px;max-width:100%}
button{cursor:pointer}
.note{margin:0;padding:10px 20px;color:#66636f;font-size:13px}
.theme{margin:0 20px 12px;border:1px solid #e6e4ea;border-radius:12px;background:#f7fafc}
.theme>summary{cursor:pointer;padding:12px 16px;font-size:16px;font-weight:700;background:#ffcf7a;border-radius:12px}
.theme[open]>summary{border-radius:12px 12px 0 0}
.theme>summary small{font-weight:400;color:#5c4a22;margin-left:10px;font-size:13px}
.desc{margin:0;padding:10px 20px;color:#66636f;font-size:13px}
.board{display:grid;grid-auto-flow:column;grid-auto-columns:300px;grid-template-rows:auto auto auto;column-gap:20px;justify-content:start;overflow-x:auto;padding:16px 16px 20px}
.col{display:grid;grid-row:span 3;grid-template-rows:subgrid;row-gap:12px;min-width:0}
.col header{background:#9fe3f5;border-radius:2px;padding:14px;box-shadow:0 6px 10px -6px rgba(30,30,50,.35)}
h3{font-size:15px;line-height:1.35;margin:0}
.sum{display:flex;flex-direction:column;justify-content:space-between;gap:8px;background:#fff;border:1px solid #e1e6ea;border-radius:6px;padding:10px 12px;font-size:13px;color:#45424d}
.sum p{margin:0}
small{color:#85818e}
.notes{display:flex;flex-direction:column;gap:16px}
.note{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:10px;min-height:150px;background:linear-gradient(160deg,#fff07a,#ffe34d);padding:22px 16px 12px;box-shadow:0 10px 14px -10px rgba(60,50,0,.55),0 1px 2px rgba(0,0,0,.08);border-radius:1px 1px 14px 1px/1px 1px 4px 1px;overflow-wrap:anywhere}
.note::before{content:"";position:absolute;inset:0 0 auto;height:10px;background:rgba(190,150,0,.14)}
.note p{margin:0}
.note footer{text-align:right;font:11px ui-monospace,Menlo,monospace;color:#6b5e1c}
.board.wrap{display:block}
.board.wrap .col{display:block}
.board.wrap .col header,.board.wrap .sum{display:none}
.board.wrap .notes{display:block;columns:280px;column-gap:16px}
.board.wrap .note{break-inside:avoid;margin-bottom:16px;min-height:0;background:#fffbd1}
.meta{width:auto;max-width:100%;border-collapse:collapse;font-size:13px;margin:0 20px 16px}
.meta th,.meta td{border:1px solid #e1e6ea;padding:4px 10px;text-align:left;vertical-align:top;background:#fff}
.meta th{background:#f7fafc;font-weight:600;white-space:nowrap}
[hidden]{display:none!important}
</style></head><body>
<div class="top"><button id="back" type="button" onclick="history.length>1?history.back():location.href=\'../../index.html\'">← Back</button><h1>Interview themes · S01–S08</h1>
<input id="q" type="search" placeholder="Tìm trong quote hoặc mã (S03-012)">
<button id="open">Mở tất cả</button><button id="close">Đóng tất cả</button></div>
<p class="desc">Quote là lời người tham gia, nguyên văn theo file transcript. Tên nhóm, tóm tắt và cách xếp nhóm do AI làm, đã được người dùng duyệt. Một quote có thể nằm ở nhiều nhóm.</p>
'''+meta_table(md)+'''
'''+'\n'.join(out)+'''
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
