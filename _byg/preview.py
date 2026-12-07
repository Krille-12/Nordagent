#!/usr/bin/env python3
"""Laver én samlet HTML-fil med hele hjemmesiden, som kan åbnes direkte i en browser.

Brug: python3 _byg/byg.py && python3 _byg/preview.py <udfil.html>
Alle sider ligger i filen. Et lille script viser den side, man klikker sig hen til.
Kun til gennemsyn. Den rigtige hjemmeside er de byggede filer.
"""
import base64, re, sys
from pathlib import Path

ROD = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROD / "_byg"))
from systemer import SYSTEMER  # noqa: E402

SIDER = ["/", "/systemer/", "/raadgivning/", "/tryghed/", "/om-os/", "/kontakt/", "/privatlivspolitik.html"] + \
        [f"/systemer/{s['slug']}/" for s in SYSTEMER]


def fil(sti):
    return ROD / "index.html" if sti == "/" else (ROD / sti.strip("/") / "index.html" if sti.endswith("/") else ROD / sti.lstrip("/"))


def main(ud):
    forside = fil("/").read_text(encoding="utf-8")
    hoved = forside[:forside.index("<main id=\"main\">")]
    fod = forside[forside.index("</main>"):]
    titler, sektioner = {}, []
    for sti in SIDER:
        t = fil(sti).read_text(encoding="utf-8")
        titler[sti] = re.search(r"<title>(.*?)</title>", t).group(1)
        krop = t[t.index('<main id="main">') + len('<main id="main">'):t.index("</main>")]
        sektioner.append(f'<div class="pv-side" data-sti="{sti}" hidden>{krop}</div>')
    css = (ROD / "assets/site.css").read_text(encoding="utf-8")
    js = (ROD / "assets/site.js").read_text(encoding="utf-8")
    mono = "data:image/png;base64," + base64.b64encode((ROD / "na-monogram.png").read_bytes()).decode()
    fav = "data:image/png;base64," + base64.b64encode((ROD / "favicon.png").read_bytes()).decode()

    hoved = hoved.replace('<link rel="stylesheet" href="/assets/site.css">', f"<style>{css}</style>")
    hoved = re.sub(r'<script>\nfunction loadGA.*?</script>', "<script>document.documentElement.classList.add('js');function loadGA(){}</script>", hoved, flags=re.S)
    hoved = re.sub(r'<link rel="(icon|apple-touch-icon)"[^>]*>', "", hoved)
    hoved = hoved.replace("</head>", f'<link rel="icon" href="{fav}">\n</head>')
    fod = fod.replace('<script src="/assets/site.js"></script>', "")
    html = hoved + '<main id="main">\n<div class="pv-bar">Forhåndsvisning af nordagent.dk · ikke offentliggjort</div>\n' + "\n".join(sektioner) + "\n" + fod
    html = html.replace('src="/na-monogram.png"', f'src="{mono}"')

    router = """
<style>.pv-bar{background:#2A211B;color:#D8B48E;font:600 13px/1 'Instrument Sans',system-ui,sans-serif;text-align:center;padding:9px 12px;letter-spacing:.02em}#cookie-banner{display:none!important}</style>
<script>
const PV_TITLER=%s;
function pvVis(href,push){
  let u; try{u=new URL(href,'https://nordagent.dk'+(window.pvSti||'/'));}catch(e){return false;}
  if(u.hostname!=='nordagent.dk') return false;
  let sti=u.pathname; if(!PV_TITLER[sti]){ if(PV_TITLER[sti+'/']) sti+='/'; else return false; }
  document.querySelectorAll('.pv-side').forEach(s=>s.hidden=s.dataset.sti!==sti);
  window.pvSti=sti; document.title=PV_TITLER[sti];
  const top=sti==='/'?'/':'/'+sti.split('/')[1]+'/';
  document.querySelectorAll('.nav li a,.mnav a').forEach(a=>{ if(a.getAttribute('href')===top) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
  const em=u.searchParams.get('emne'), f=document.getElementById('f-task'); if(em&&f) f.value=em;
  document.querySelectorAll('.pv-side:not([hidden]) [data-rv]').forEach(e=>e.classList.add('in'));
  if(u.hash && document.querySelector('.pv-side:not([hidden]) '+u.hash)) document.querySelector('.pv-side:not([hidden]) '+u.hash).scrollIntoView();
  else window.scrollTo(0,0);
  if(push) history.pushState({sti:sti+u.search+u.hash},'','#'+sti+u.search+u.hash);
  return true;
}
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href]'); if(!a) return;
  const h=a.getAttribute('href'); if(/^(mailto:|https?:|#)/.test(h)) return;
  if(pvVis(h,true)) e.preventDefault();
});
window.addEventListener('popstate',()=>pvVis((location.hash.slice(1)||'/'),false));
pvVis(location.hash.slice(1)||'/',false);
</script>
<script>%s</script>
""" % (__import__("json").dumps(titler, ensure_ascii=False), js)
    html = html.replace("</body>", router + "</body>")
    Path(ud).write_text(html, encoding="utf-8")
    print(f"Skrev {ud} ({len(html)//1024} KB, {len(SIDER)} sider)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "nordagent-preview.html")
