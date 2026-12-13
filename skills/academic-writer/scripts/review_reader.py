"""Self-contained, offline companion for PDF readers with limited annotation support."""
from base64 import b64encode
from html import escape
import re
import pymupdf as pdf

from review_markup import KINDS

HEAD = """<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Academic Writer · 合作者审阅</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:1500px;padding:0 3%;font:16px/1.65 system-ui,sans-serif;
color:#192d42;background:#f1f4f6}header{padding:32px 0 12px}h1{font-size:26px;margin:0}
small{color:#506178;letter-spacing:.04em}nav{position:sticky;top:0;z-index:5;background:#f1f4f6ed;
padding:12px 0;display:flex;gap:7px;flex-wrap:wrap}button{font:inherit;font-size:14px;cursor:pointer;
border:1px solid #d8dfe7;background:white;padding:5px 12px;border-radius:6px;color:inherit}
button.active{background:#142e48;color:white}button i{display:inline-block;width:10px;height:10px;
border-radius:50%;background:var(--c);margin-right:6px}main{display:grid;grid-template-columns:1.6fr 1fr;
gap:22px;align-items:start;margin:25px 0 45px}figure{position:relative;margin:0;
background:white;box-shadow:0 3px 14px #142e4810}img{width:100%;display:block}
figure a{position:absolute;background:var(--c);opacity:.31;mix-blend-mode:multiply}
figure a.box{border:2px solid var(--c);opacity:.95;background:transparent}
figure a:hover,figure a.focus{opacity:.95;outline:2px solid var(--c);background:transparent}
article p, details p{white-space:pre-line}details q{display:block;white-space:pre-line}
section{max-height:95vh;overflow:auto;padding-right:6px}article,details{padding:15px 19px;
margin:0 0 12px;background:white;border-radius:6px;border-left:5px solid var(--c);
overflow-wrap:anywhere;scroll-margin-top:130px}details{border:none}summary{cursor:pointer}
article:target{box-shadow:inset 0 0 0 2px var(--c)}h2{font-size:17px;margin:6px 0 5px}
q{font:italic 16px/1.4 Georgia;color:#415262}p{margin:6px 0}p.action{background:color-mix(in srgb,var(--c) 8%,white);
padding:.45em .7em}body.wide main{display:block}body.wide section{max-height:none}body.wide figure{margin-bottom:16px}
[hidden]{display:none!important}@media(max-width:850px){main{display:block}section{max-height:none}
figure{margin-bottom:14px}nav{position:static}article{scroll-margin-top:10px}}
</style>"""
JS = """<script>
const all=s=>Array.from(document.querySelectorAll(s));
function choose(btn){
 all('button[data-filter]').forEach(b=>b.classList.toggle('active',b===btn));
 const k=btn.getAttribute('data-filter');
 all('[data-role]').forEach(x=>x.hidden=k==='abstract' ? x.getAttribute('data-job')!=='W1' : !!k && x.getAttribute('data-role')!==k);
 all('details[id]').forEach(d=>{
  d.hidden=k==='abstract' ? d.id!=='abstract' : !!k && k!=='W';
  if(k==='abstract' && d.id==='abstract') d.open=true;
 });
 all('main').forEach(x=>x.hidden=!x.querySelector('article:not([hidden])'));
}
all('button[data-filter]').forEach(b=>b.onclick=()=>choose(b));
all('article').forEach(x=>{
 function light(on){all('figure a').filter(a=>a.hash==='#'+x.id).forEach(a=>a.classList.toggle('focus',on))}
 x.onmouseenter=()=>light(true); x.onmouseleave=()=>light(false);
});
document.querySelector('#wide').onclick=()=>document.body.classList.toggle('wide');
</script></html>"""


def prose_notes(record):
    if not record.get("coverage"):
        return []
    groups = {}
    for item in record["coverage"].values():
        groups.setdefault(item["section"],[]).append(item)
    names = {"abstract":"摘要","intro":"引言","related":"相关工作","method":"方法",
             "experiment":"实验","conclusion":"结论"}
    out = []
    for key,title in names.items():
        rows = sorted(groups.get(key,[]),key=lambda row:int(row["id"].split("_")[-1]))
        out.append(f'<details id="{key}"><summary>{title} · 文笔判断 {len(rows)} 条</summary>')
        if key=="abstract":
            out.append('<h2>文笔编辑初稿 · 未改动原文，数字和比较范围请对照通讯作者回读意见</h2><p>'+escape(record['abstract'])+'</p>')
        for row in rows:
            d = row['decision']
            out.append('<hr><b>'+escape(row['id']+' · '+d['action'])+'</b>　原稿页 '+
                       escape(', '.join(map(str,row['pages'])))+'<q>'+escape(row['text'])+'</q><p>'+
                       escape(d['why'])+'</p>')
            if d['action']!='KEEP':
                out.append('<p>'+escape(d['suggest'])+'</p><p lang="en">'+escape(d['replacement'])+'</p>')
        out.append('</details>')
    return out


def render(source, record, items, pending, output):
    roles = {r["job"][0]:r for r in record["reviews"]}
    out = [HEAD, "<header><small>ACADEMIC WRITER　/　COLLABORATIVE REVIEW</small>",
           "<h1>合作者审阅 · "+escape(source.stem)+"</h1>",
           f'{record["pages"]} 页　{len(record["comments"])} 条意见　{len(pending)} 处待定位',
           '　点击标记查看意见，按角色筛选。</header><nav>',
           '<button data-filter="" class="active">全部</button>']
    if record.get("coverage"):
        out.append('<button data-filter="abstract">摘要精读</button>')
    for k,r in roles.items():
        if not re.fullmatch("[A-Z]",k) or not re.fullmatch("[0-9A-F]{6}", r["color"]):
            raise ValueError("Unknown palette")
        out.append(f'<button data-filter="{k}" style="--c:#{r["color"]}"><i></i>{k} '
                   +escape(r["name"])+'</button>')
    out.extend(['<button id="wide">放大 / 双栏</button></nav>',
                '<details><summary>初读印象与各角色总结</summary><p>'+escape(record["first"])+'</p>'])
    for r in record["reviews"]:
        out.append('<div data-role="'+r["job"][0]+'"><b>'+escape(r["job"]+" · "+r["name"])
                   +'</b><p>'+escape(r["summary"])+'</p></div>')
    out.append('</details>')
    out.extend(prose_notes(record))
    with pdf.open(source) as doc:
        for page in doc:
            rows = [r for r in items+pending if r["page"]==page.number+1]
            if not rows:
                continue
            img = page.get_pixmap(matrix=pdf.Matrix(2,2),annots=False)
            data = b64encode(img.tobytes("png")).decode()
            out.append(f'<main><figure><img loading="lazy" alt="第 {page.number+1} 页" '
                       f'src="data:image/png;base64,{data}">')
            cards = []
            for n,r in enumerate(rows):
                key = f'p{page.number+1}n{n}'
                if not re.fullmatch("[A-Z][0-9]*-[0-9]+",r["id"]):
                    raise ValueError("Invalid review ID")
                job = r["id"].split("-")[0]
                attr = f'data-job="{job}" data-role="{r["id"][0]}" style="--c:#{r["color"]};'
                for x,y,u,v in r.get("display",[]):
                    w,h = page.rect.width/100,page.rect.height/100
                    cls = "box" if r["region"] else ""
                    out.append(f'<a href="#{key}" class="{cls}" {attr}left:{x/w}%;top:{y/h}%;'
                               f'width:{(u-x)/w}%;height:{(v-y)/h}%" title="{escape(r["title"])}"></a>')
                label = f'{r["id"]}　{r["name"]}　·　{KINDS[r["kind"]]}'
                if "error" in r:
                    label+=" · 待定位"
                cards.append(f'<article id="{key}" {attr}"><small>'+escape(label)+'</small><h2>'
                             +escape(r["title"])+'</h2>'
                             +('<q>'+escape(r["quote"])+'</q>' if r["quote"] else '')
                             +'<p>'+escape(r["why"])+'</p><p class="action">'+escape(r["suggest"])
                             +'</p></article>')
            out.append(f'</figure><section><h2>第 {page.number+1} 页</h2>'+''.join(cards)+'</section></main>')
    output.write_text(''.join(out)+JS,encoding="utf8")
