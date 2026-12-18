"""PDF de gramática: uno por tema y un cuaderno completo."""
import html,json,os,random,re
from playwright.sync_api import sync_playwright
from pypdf import PdfReader,PdfWriter
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); OUT=os.path.join(R,'pdf'); os.makedirs(OUT,exist_ok=True)
G=json.load(open(os.path.join(R,'contenido','gramatica.json'),encoding='utf-8'))
F='file://'+os.path.abspath(os.path.join(R,'web','fuentes'))+'/'
e=lambda t:re.sub(r'([а-яёА-ЯЁ\u0301][а-яёА-ЯЁ\u0301 .,!?-]*)',r'<span lang="ru">\1</span>',html.escape(t))
CSS='''@font-face{font-family:Golos;src:url(%sgolos-text-cyrillic-wght-normal.woff2);font-weight:400 900;unicode-range:U+0301,U+0400-045F}
@font-face{font-family:Golos;src:url(%sgolos-text-latin-wght-normal.woff2);font-weight:400 900;unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:Sofia;src:url(%ssofia-sans-extra-condensed-cyrillic-wght-normal.woff2);font-weight:1 1000;unicode-range:U+0301,U+0400-045F}
@font-face{font-family:Sofia;src:url(%ssofia-sans-extra-condensed-latin-wght-normal.woff2);font-weight:1 1000;unicode-range:U+0000-00FF,U+2000-206F}
@page{size:A4;margin:17mm 18mm 16mm}*{box-sizing:border-box}body{margin:0;font:11.2pt/1.48 Golos;color:#17303a}
h1,h2,h3{font-family:Sofia;font-weight:800;line-height:1.05;margin:0}h1{font-size:35pt}h2{font-size:20pt;margin:0 0 5pt}h3{font-size:15pt;margin:0 0 4pt}
.top{border-bottom:4pt solid #235857;padding-bottom:10pt;margin-bottom:13pt}.top p{margin:8pt 0 0;font-size:12pt;max-width:150mm}
.p{break-inside:avoid;padding:11pt 0 12pt;border-bottom:.7pt solid #c3d0d4}.p p{margin:0 0 7pt}
.ej{display:grid;grid-template-columns:1fr 1fr;gap:3pt 14pt;background:#e8eef0;padding:8pt 11pt;border-radius:3pt}.ej b{font-weight:600;font-size:11.8pt}.ej span.s{color:#4c656e}
ol{margin:8pt 0 0;padding-left:17pt}li{margin:4pt 0}li em{font-style:normal;color:#4c656e;font-size:10.4pt}
table{border-collapse:collapse;width:100%%;margin:6pt 0 10pt}td,th{text-align:left;vertical-align:top;padding:5.5pt 9pt 5.5pt 0;border-bottom:.7pt solid #c3d0d4;font-size:10.8pt}th{font-weight:600}
.j{break-inside:avoid;margin-top:17pt}ul{margin:0;padding-left:15pt}.k{break-inside:avoid;margin-top:15pt;padding:9pt 12pt;background:#fbe2ac;border-radius:3pt;font-size:10pt}.k p{margin:2pt 0}'''%(F,F,F,F)
def hoja(x):
    rnd=random.Random(x['id']); ps='';kl=''
    for i,p in enumerate(x['partes'],1):
        ls='';ks=[]
        for n,q in enumerate(p['items'],1):
            o=q['ops'][:]; rnd.shuffle(o); ls+=f"<li>{e(q['q']).replace('…','________')}<br><em>{' &nbsp;/&nbsp; '.join(e(z) for z in o)}</em></li>"; ks.append(f"{n}. {e(q['ops'][0])}")
        ps+=f"<section class=p><h2>{i}. {e(p['t'])}</h2><p>{e(p['idea'])}</p><div class=ej>{''.join(f'<b>{e(a[chr(114)+chr(117)])}</b><span class=s>{html.escape(a[chr(101)+chr(115)])}</span>' for a in p['ej'])}</div><ol>{ls}</ol></section>"
        kl+=f"<p><b>{i}.</b> {' &nbsp; '.join(ks)}</p>"
    tb=''.join('<tr>'+''.join(f"<{'td' if i and j else 'th'}>{e(c)}</{'td' if i and j else 'th'}>" for j,c in enumerate(f))+'</tr>' for i,f in enumerate(x['tabla']))
    return f"<!doctype html><html lang=es><meta charset=utf-8><title>{html.escape(x['t'].replace(chr(0x301),''))}</title><style>{CSS}</style><div class=top><h1>{e(x['t'])}</h1><p>{e(x['idea'])}</p></div>{ps}<div class=j><h2>Todo junto</h2><table>{tb}</table></div><div style='break-inside:avoid'><h3>Detalles</h3><ul>{''.join(f'<li>{e(m)}</li>' for m in x['mas'])}</ul></div><div class=k><h3>Clave</h3>{kl}</div></html>"
w=PdfWriter()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page()
    for x in G:
        t='/tmp/_hoja.html'; open(t,'w',encoding='utf-8').write(hoja(x)); g.goto('file://'+t); g.evaluate('document.fonts.ready'); f=os.path.join(OUT,f"gramatica-{x['id']}.pdf")
        g.pdf(path=f,prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<i></i>',footer_template='<div style="font:8px Arial;color:#4c656e;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>Liubliu</span><span class="pageNumber"></span></div>')
        r=PdfReader(f); k=len(w.pages); [w.add_page(q) for q in r.pages]; w.add_outline_item(x['t'].replace('\u0301',''),k); print(x['id'],len(r.pages),'pág.')
    b.close()
w.add_metadata({'/Title':'Liubliu: cuaderno de gramática'}); w.write(os.path.join(OUT,'gramatica-completa.pdf'))
