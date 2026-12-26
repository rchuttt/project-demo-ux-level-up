# Đọc 02-research/interviews/Interview-synthesis-report-v1.md:
#  - gắn link "file.md#L<dòng>" cho mã S0X-NNN, chép quote tiêu biểu nguyên văn từ transcript, ghi lại file .md
#  - kiểm tra số người khớp với mã trích dẫn, rồi tạo file .html (bấm mã để mở transcript tại đúng lượt)
import re, html, json
MD='02-research/interviews/Interview-synthesis-report-v1.md'; OUT=MD[:-3]+'.html'
CODE=r'S0\d-\d{3}'
# bảng metadata lấy từ phần đầu file .md (trước dòng ---)
def meta_table(md):
    out=''
    for k,v in re.findall(r'^\*\*([^*:]+):\*\* (.*)$',md.split('\n---\n',1)[0],re.M):
        v=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',v)   # bỏ link markdown, giữ chữ
        out+='<tr><th>'+html.escape(k)+'</th><td>'+html.escape(v)+'</td></tr>'
    return '<table class="meta"><tbody>'+out+'</tbody></table>'
e=html.escape
T={}; turns={}
for i in range(1,9):
    s=f'S0{i}'; turns[s]=[]; cur=None
    for n,l in enumerate(open(f'02-research/interviews/transcipt/{s}.md').read().split('\n'),1):
        m=re.match(r'\*\*(\d{3}) · ([^:]+):\*\* ?(.*)',l.strip())
        if m:
            cur={'c':f'{s}-{m[1]}','w':m[2],'t':re.sub(r'<sub>.*?</sub>','',m[3]).strip(),'l':n}
            turns[s].append(cur); T[cur['c']]=cur
        elif l.startswith('#') or not l.strip(): cur=None
        elif cur: cur['t']+=' '+l.strip()
def link(c):
    assert c in T and T[c]['w']=='NTG', c
    return f'[{c}](transcipt/{c[:3]}.md#L{T[c]["l"]})'
md=open(MD).read()
md=re.sub(rf'\[({CODE})\]\([^)]*\)',r'\1',md)                       # bỏ link cũ
md=re.sub(rf'(\*\*Quote tiêu biểu:\*\*) (?:“.*” — )?({CODE})',lambda m:f'{m[1]} “{T[m[2]]["t"]}” — {m[2]}',md)
# kiểm tra số người
listed=dict(re.findall(r'^\| (I\d+) \|.*\| (\d)/8 \|',md,re.M))
for block in re.split(r'\n### I(?=\d)',md)[1:]:
    iid='I'+block.split()[0]; block=block.split('\n## ')[0]
    lines=[l for l in block.split('\n') if l.startswith(('**Quote tiêu biểu:**','**Được nhắc bởi:**'))]
    codes=[re.findall(CODE,lines[0])[-1]]+re.findall(CODE,' '.join(lines[1:]))
    n=len({c[:3] for c in codes}); level='High' if n>=6 else 'Medium' if n>=3 else 'Weak'
    head=block.split('\n')[0]
    assert head.endswith(f'{level} · {n}/8 người') and listed[iid]==str(n), (iid,n,level,head,listed.get(iid))
def linkify(l):
    if l.startswith('**Quote tiêu biểu:**'):
        a,c=l.rsplit(' — ',1); return f'{a} — {link(c)}'
    return re.sub(CODE,lambda m:link(m[0]),l)
open(MD,'w').write('\n'.join(linkify(l) for l in md.split('\n')))

def inline(s):
    out=[]
    for i,p in enumerate(re.split(rf'({CODE})',s)):
        if i%2: out.append(f'<a class="code" href="#{p}">{p}</a>')
        else:
            p=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',e(p))
            out.append(re.sub(r'\b(I\d{1,2})\b',r'<a class="ins" href="#\1">\1</a>',p))
    return ''.join(out)
def badge(s): return re.sub(r'^(High|Medium|Weak)$',lambda m:f'<span class="b {m[1]}">{m[1]}</span>',s)
body=md.split('\n---\n',1)[1].split('\n'); out=[]; i=0; card=False
def close():
    global card
    if card: out.append('</article>'); card=False
while i<len(body):
    l=body[i]
    if l.startswith('## '): close(); out.append(f'<h2 id="s{l[3]}">{e(l[3:])}</h2>')
    elif l.startswith('### I') and '·' in l:
        close(); iid,level,n=[x.strip() for x in l[4:].split('·')]
        out.append(f'<article class="card" id="{iid}"><h3>{iid} {badge(level)} <small>{n}</small></h3>'); card=True
    elif l.startswith('### '): out.append(f'<h3>{e(l[4:])}</h3>')
    elif l.startswith('|'):
        rows=[]
        while i<len(body) and body[i].startswith('|'): rows.append([c.strip() for c in body[i].strip('|').split('|')]); i+=1
        h=''.join(f'<th>{e(c)}</th>' for c in rows[0])
        b=''.join('<tr>'+''.join(f'<td>{badge(c) if c in("High","Medium","Weak") else inline(c)}</td>' for c in r)+'</tr>' for r in rows[2:])
        out.append(f'<div class="scroll"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'); continue
    elif l.startswith('- '):
        items=[]
        while i<len(body) and body[i].startswith('- '): items.append(f'<li>{inline(body[i][2:])}</li>'); i+=1
        out.append('<ul>'+''.join(items)+'</ul>'); continue
    elif l.startswith('**Quote tiêu biểu:**'):
        m=re.match(rf'\*\*Quote tiêu biểu:\*\* “(.*)” — ({CODE})',l)
        out.append(f'<blockquote>“{e(m[1])}”<footer>{inline(m[2])}</footer></blockquote>')
    elif l.startswith('**Insight statement:**'): out.append(f'<p class="st">{e(l.split(":**",1)[1].strip())}</p>')
    elif l.strip(): out.append(f'<p>{inline(l)}</p>')
    i+=1
close()
data=json.dumps({s:[[t['c'],t['w'],t['t']] for t in v] for s,v in turns.items()},ensure_ascii=False).replace('</','<\\/')
page='''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Interview synthesis report</title>
<style>
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:#fff;color:#1c1b22;font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
nav{position:sticky;top:0;z-index:2;background:#fff;border-bottom:1px solid #e6e4ea;padding:12px 24px;display:flex;gap:6px 20px;flex-wrap:wrap;align-items:center;font-size:14px}
a{color:#1d5fbf;text-decoration:none}a:hover{text-decoration:underline}
main{max-width:980px;margin:0 auto;padding:8px 24px 80px}
h1{font-size:26px;margin:20px 0 0}h2{font-size:20px;margin:36px 0 12px;padding-bottom:6px;border-bottom:3px solid #ffcf7a}
h3{font-size:16px;margin:20px 0 8px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{border:1px solid #e1e6ea;padding:8px 10px;text-align:left;vertical-align:top}
th{background:#9fe3f5}
.b{display:inline-block;border-radius:20px;padding:0 10px;font-size:12px;font-weight:700}
.High{background:#1f7a4d;color:#fff}.Medium{background:#ffcf7a;color:#4a3500}.Weak{background:#e7e5ec;color:#4a4753}
.card{border:1px solid #e1e6ea;border-radius:12px;padding:4px 20px 8px;margin:0 0 16px;background:#f9fbfc}
.card:target{border-color:#1d5fbf}
.card h3 small{font-weight:400;color:#77737f}
.st{font-size:17px;font-weight:600;line-height:1.45;margin:6px 0}
blockquote{margin:12px 0;background:linear-gradient(160deg,#fff07a,#ffe34d);padding:14px 18px 10px;box-shadow:0 10px 14px -10px rgba(60,50,0,.5);overflow-wrap:anywhere}
blockquote footer{text-align:right;font-size:12px}
.code{font:12px ui-monospace,Menlo,monospace;background:#eaf2fd;border-radius:5px;padding:2px 6px;white-space:nowrap}
aside{position:fixed;z-index:3;top:0;right:0;bottom:0;width:min(560px,100%);background:#fff;border-left:1px solid #cfccd6;box-shadow:-12px 0 30px -18px rgba(0,0,0,.4);display:flex;flex-direction:column}
aside[hidden]{display:none}
aside header{display:flex;gap:12px;align-items:center;padding:10px 16px;border-bottom:1px solid #e6e4ea}
aside header b{margin-right:auto}
button{font:inherit;border:1px solid #cfccd6;border-radius:8px;background:#fff;padding:4px 12px;cursor:pointer}
#turns{overflow:auto;padding:8px 16px 40px;font-size:14px}
.t{display:flex;gap:10px;padding:6px 8px;border-radius:6px;overflow-wrap:anywhere}
.t.pv{color:#77737f}
.t span{flex:none;width:64px;font:12px/1.9 ui-monospace,Menlo,monospace}
.t.on{background:#fff07a;color:#1c1b22}
.meta{width:auto;max-width:100%;border-collapse:collapse;font-size:13px;margin:12px 0}
.meta th,.meta td{border:1px solid #e1e6ea;padding:4px 10px;text-align:left;vertical-align:top;background:#fff}
.meta th{background:#f7fafc;font-weight:600;white-space:nowrap}
</style></head><body>
<nav><button id="back" type="button" onclick="history.length>1?history.back():location.href=\'../../index.html\'">← Back</button><a href="#s1">1. About the research</a><a href="#s2">2. Key insights</a><a href="#s3">3. Details</a><a href="#s4">4. Recommendation</a></nav>
<main><h1>Interview synthesis report · Split Palz</h1>
<p>Bấm vào mã trích dẫn (ví dụ S01-064) để mở transcript tại đúng lượt nói. Insight và gợi ý do AI tổng hợp, đã được người dùng duyệt.</p>
''' + meta_table(md) + '\n' + '\n'.join(out) + '''
</main>
<aside id="panel" hidden><header><b id="title"></b><a id="file" target="_blank">Mở file .md</a><button id="x">Đóng</button></header><div id="turns"></div></aside>
<script>
const D=''' + data + ''';
const $=id=>document.getElementById(id);
function show(code){
  const s=code.slice(0,3), box=$('turns');
  $('title').textContent='Transcript '+s+' · lượt '+code.slice(4);
  $('file').href='transcipt/'+s+'.md';
  box.textContent='';
  for(const [c,w,t] of D[s]){
    const d=document.createElement('div'); d.className='t'+(w.startsWith('PV')?' pv':'')+(c===code?' on':'');
    const a=document.createElement('span'); a.textContent=c.slice(4)+' '+w.split(' ')[0];
    const p=document.createElement('div'); p.textContent=t; d.append(a,p); box.append(d);
  }
  $('panel').hidden=false;
  const on=box.querySelector('.on'); box.scrollTop+=on.getBoundingClientRect().top-box.getBoundingClientRect().top-80;
}
document.addEventListener('click',ev=>{const a=ev.target.closest('a.code'); if(a){ev.preventDefault(); history.replaceState(null,'',a.hash); show(a.hash.slice(1));}});
const shut=()=>{$('panel').hidden=true; history.replaceState(null,'',location.pathname);};
$('x').onclick=shut;
addEventListener('keydown',ev=>{if(ev.key==='Escape')shut();});
const fromHash=()=>{if(/^#S0\\d-\\d{3}$/.test(location.hash)) show(location.hash.slice(1));};
addEventListener('hashchange',fromHash); fromHash();
</script></body></html>
'''
open(OUT,'w').write(page)
print('OK', len(re.findall(r'class="card"',page)),'insight', len(set(re.findall(rf'href="#({CODE})"',page))),'mã trích dẫn')
