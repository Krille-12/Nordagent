#!/usr/bin/env python3
"""Bygger nordagent.dk som statiske HTML-sider.

Hvorfor: siden har flere sider med samme menu, footer og <head>. I stedet for at
kopiere dem ind i hver fil i hånden, sætter dette script dem sammen.

Sådan bruges det (fra mappen med hjemmesiden):
    python3 _byg/byg.py

Indholdet ligger her:
  _byg/sider/*.html     Én fil pr. side. Øverst står sidens titel, beskrivelse og adresse.
  _byg/systemer.py      Systemkataloget. Hvert system bliver til sin egen side.
  assets/site.css       Fælles design
  assets/site.js        Fælles script (animation, demo, formular, menu, cookies)

Mapper, der starter med _, bliver ikke vist på GitHub Pages, så _byg er kun til os.
Kræver kun Python 3, ingen ekstra pakker.
"""
import html, json, re, sys
from datetime import date
from pathlib import Path

ROD = Path(__file__).resolve().parent.parent
BYG = ROD / "_byg"
sys.path.insert(0, str(BYG))
from systemer import OMRAADER, SYSTEMER  # noqa: E402

DOMAENE = "https://nordagent.dk"
I_DAG = date.today().isoformat()

MENU = [
    ("/", "Forside", "forside"),
    ("/systemer/", "Systemer", "systemer"),
    ("/raadgivning/", "Rådgivning", "raadgivning"),
    ("/tryghed/", "Tryghed", "tryghed"),
    ("/om-os/", "Om os", "om-os"),
]

IKONER = """
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <symbol id="i-check" viewBox="0 0 16 16"><path d="M3.5 8.4l3 3 6-6.6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-person" viewBox="0 0 16 16"><circle cx="8" cy="5.2" r="2.7" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M2.8 14c.5-2.9 2.5-4.4 5.2-4.4s4.7 1.5 5.2 4.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></symbol>
  <symbol id="i-agent" viewBox="0 0 16 16"><rect x="2.3" y="2.3" width="11.4" height="11.4" rx="3.4" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="8" cy="8" r="2" fill="currentColor"/></symbol>
  <symbol id="i-mail" viewBox="0 0 16 16"><rect x="1.8" y="3.3" width="12.4" height="9.4" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M2.4 4.6L8 8.8l5.6-4.2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-ledger" viewBox="0 0 16 16"><rect x="2.5" y="1.8" width="11" height="12.4" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M5.2 5.4h5.6M5.2 8h5.6M5.2 10.6h3.2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></symbol>
  <symbol id="i-people" viewBox="0 0 16 16"><circle cx="6" cy="5.6" r="2.3" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M1.8 13.4c.4-2.4 2-3.6 4.2-3.6s3.8 1.2 4.2 3.6M10.6 3.6a2.2 2.2 0 010 4.2M12 10c1.3.5 2 1.6 2.3 3.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></symbol>
  <symbol id="i-alert" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.3" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M8 4.7v3.9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="8" cy="11.1" r="1" fill="currentColor"/></symbol>
  <symbol id="i-arrow" viewBox="0 0 16 16"><path d="M3 8h9.5M8.8 4.2L12.6 8l-3.8 3.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-shield" viewBox="0 0 16 16"><path d="M8 1.8l5 1.9v4c0 3.2-2.1 5.5-5 6.5-2.9-1-5-3.3-5-6.5v-4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M5.6 8l1.7 1.7 3.2-3.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-pin" viewBox="0 0 16 16"><path d="M8 14.3s4.6-4.1 4.6-7.6a4.6 4.6 0 00-9.2 0c0 3.5 4.6 7.6 4.6 7.6z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="8" cy="6.6" r="1.7" fill="none" stroke="currentColor" stroke-width="1.6"/></symbol>
  <symbol id="i-tag" viewBox="0 0 16 16"><path d="M2 7.6V2.6c0-.3.3-.6.6-.6h5l6 6-5.6 5.6z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="5.2" cy="5.2" r="1.1" fill="currentColor"/></symbol>
  <symbol id="i-chat" viewBox="0 0 16 16"><path d="M2.3 3.6c0-.7.6-1.3 1.3-1.3h8.8c.7 0 1.3.6 1.3 1.3v6c0 .7-.6 1.3-1.3 1.3H7l-3.3 2.8v-2.8h-.1c-.7 0-1.3-.6-1.3-1.3z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></symbol>
  <symbol id="i-loop" viewBox="0 0 16 16"><path d="M13 5.5A5.3 5.3 0 003.2 6M3 10.5A5.3 5.3 0 0012.8 10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><path d="M13.3 2.6v3.1h-3.1M2.7 13.4v-3.1h3.1" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-plug" viewBox="0 0 16 16"><path d="M5.5 1.8v3M10.5 1.8v3M3.8 4.8h8.4v2.6a4.2 4.2 0 01-8.4 0zM8 11.6v2.6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</svg>"""


def e(t):
    return html.escape(t, quote=True)


def ikon(navn, s=16):
    return f'<svg width="{s}" height="{s}" aria-hidden="true"><use href="#i-{navn}"/></svg>'


def head(titel, beskrivelse, sti, ekstra_ld=None):
    url = DOMAENE + sti
    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": DOMAENE + "/#organization",
        "name": "Nordagent",
        "legalName": "Nordagent ApS",
        "taxID": "46959728",
        "url": DOMAENE,
        "logo": DOMAENE + "/logo-transparent.png",
        "email": "kontakt@nordagent.dk",
        "description": "Nordagent hjælper danske virksomheder med at bruge AI på en tryg måde. Vi rådgiver om AI og bygger systemer, der passer til den enkelte virksomhed.",
        "areaServed": {"@type": "Country", "name": "Denmark"},
    }
    ld = [org] + (ekstra_ld or [])
    ld_html = "\n".join(
        f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=1)}\n</script>' for x in ld
    )
    return f"""<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Google Analytics: loades kun ved samtykke -->
<script>
function loadGA(){{var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-F41EJ83RDL';document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){{dataLayer.push(arguments);}};gtag('js',new Date());gtag('config','G-F41EJ83RDL');}}
try{{if(localStorage.getItem('nordagent_cookies')==='accepted'){{loadGA();}}}}catch(e){{}}
document.documentElement.classList.add('js');
</script>
<link rel="icon" type="image/png" sizes="32x32" href="/favicon.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<title>{e(titel)}</title>
<meta name="description" content="{e(beskrivelse)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nordagent">
<meta property="og:title" content="{e(titel)}">
<meta property="og:description" content="{e(beskrivelse)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="da_DK">
<meta property="og:image" content="{DOMAENE}/logo-transparent.png">
<meta property="og:image:width" content="1096">
<meta property="og:image:height" content="676">
<meta property="og:image:alt" content="Nordagent">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(titel)}">
<meta name="twitter:description" content="{e(beskrivelse)}">
<meta name="twitter:image" content="{DOMAENE}/logo-transparent.png">
{ld_html}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>"""


def header(aktiv):
    def link(href, navn, noegle, cls=""):
        cur = ' aria-current="page"' if noegle == aktiv else ""
        return f'<a href="{href}"{cur}{cls}>{navn}</a>'

    desk = "\n".join(f"      <li>{link(h, n, k)}</li>" for h, n, k in MENU)
    mob = "\n".join(f"    {link(h, n, k)}" for h, n, k in MENU + [("/kontakt/", "Kontakt", "kontakt")])
    return f"""<body>
<a class="skip" href="#main">Spring til indhold</a>
{IKONER}
<header class="nav" id="navbar">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Nordagent, til forsiden"><img class="mono" src="/na-monogram.png" alt="" width="44" height="25">NORDAGENT</a>
    <ul class="links">
{desk}
    </ul>
    <div class="navright">
      <a class="btn btn-primary" href="/kontakt/">Tag en snak</a>
      <button class="burger" id="mobile-toggle" aria-expanded="false" aria-controls="mobile-menu" aria-label="Menu"><span></span><span></span><span></span></button>
    </div>
  </div>
  <nav class="mnav" id="mobile-menu" aria-label="Menu">
{mob}
  </nav>
</header>
<main id="main">"""


def footer():
    omr = "\n".join(f'          <li><a href="/systemer/#{o["id"]}">{e(o["navn"])}</a></li>' for o in OMRAADER)
    return f"""</main>

<footer>
  <div class="wrap">
    <div class="fcols">
      <div>
        <div class="fbrand"><img src="/na-monogram.png" alt="" width="36" height="20"><strong>NORDAGENT</strong></div>
        <p class="fabout">Vi hjælper danske virksomheder med at bruge AI på en tryg måde. Vi rådgiver, og vi bygger systemerne.</p>
      </div>
      <div>
        <p class="fh">Sider</p>
        <ul>
          <li><a href="/systemer/">Systemer</a></li>
          <li><a href="/raadgivning/">Rådgivning</a></li>
          <li><a href="/tryghed/">Tryghed og data</a></li>
          <li><a href="/om-os/">Om os</a></li>
          <li><a href="/kontakt/">Kontakt og spørgsmål</a></li>
        </ul>
      </div>
      <div>
        <p class="fh">Systemer</p>
        <ul>
{omr}
        </ul>
      </div>
      <div>
        <p class="fh">Virksomhed</p>
        <ul>
          <li class="plain">Nordagent ApS</li>
          <li class="plain">CVR 46959728</li>
          <li><a href="mailto:kontakt@nordagent.dk">kontakt@nordagent.dk</a></li>
          <li><a href="/privatlivspolitik.html">Privatlivspolitik</a></li>
        </ul>
      </div>
    </div>
    <div class="fbot"><span>© {date.today().year} Nordagent ApS</span></div>
  </div>
</footer>

<div id="cookie-banner" role="region" aria-label="Cookies">
  <div class="wrap">
    <p>Vi bruger cookies til at forstå, hvordan besøgende bruger sitet (Google Analytics). <a href="/privatlivspolitik.html">Læs mere</a></p>
    <div class="ckb">
      <button type="button" class="btn btn-outline-light" onclick="declineCookies()">Afvis</button>
      <button type="button" class="btn btn-primary" onclick="acceptCookies()">Acceptér</button>
    </div>
  </div>
</div>
<script src="/assets/site.js"></script>
</body>
</html>
"""


# ── Systemkortene bruges både på forsiden, katalogsiden og systemsiderne ──
def kort(s, vis_omraade=True):
    o = next(x for x in OMRAADER if x["id"] == s["omraade"])
    area = f'<span class="area">{e(o["navn"])}</span>' if vis_omraade else ""
    return f"""<li class="card">{area}<h3><a href="/systemer/{s['slug']}/">{e(s['navn'])}</a></h3><p>{e(s['kort'])}</p><span class="more" aria-hidden="true">Se systemet {ikon('arrow',14)}</span></li>"""


def katalog_html():
    blokke = []
    for o in OMRAADER:
        ss = [s for s in SYSTEMER if s["omraade"] == o["id"]]
        blokke.append(f"""<section class="area-block" id="{o['id']}" aria-labelledby="h-{o['id']}" style="padding-bottom:0">
  <header><h2 id="h-{o['id']}">{e(o['navn'])}</h2><p>{e(o['tekst'])}</p></header>
  <ul class="cards" data-rv="list">{''.join(kort(s, False) for s in ss)}</ul>
</section>""")
    return "\n".join(blokke)


def udvalg_html():
    valgt = [next(s for s in SYSTEMER if s["slug"] == slug) for slug in
             ("leadgenerering", "fakturabehandling", "kundeonboarding", "rekruttering")]
    return f'<ul class="cards four" data-rv="list">{"".join(kort(s) for s in valgt)}</ul>'


def omraade_nav():
    return "".join(f'<a href="#{o["id"]}">{e(o["navn"])}</a>' for o in OMRAADER)


BY = {"in": ("mail", "Kommer ind"), "ai": ("agent", "AI-agenten"), "sys": ("ledger", "Jeres system"), "hum": ("person", "Et menneske")}


def systemside(s):
    o = next(x for x in OMRAADER if x["id"] == s["omraade"])
    trin = []
    for i, (by, titel, tekst) in enumerate(s["trin"], 1):
        ik, lbl = BY[by]
        cls = ' class="hum"' if by == "hum" else ""
        bycls = "by" if by == "hum" else "by ai"
        trin.append(f'<li{cls}><span class="top"><span class="n" aria-hidden="true">{i}</span><span class="{bycls}">{ikon(ik,14)}{lbl}</span></span><b>{e(titel)}</b><span class="d">{e(tekst)}</span></li>')
    chips = "".join(f'<span class="chip">{e(c)}</span>' for c in s["kobler"])
    noter = ""
    if s.get("note"):
        ps = "".join(f"<p>{x}</p>" for x in s["note"])
        noter = f'<div class="notebox" data-rv>{ikon("alert",20)}<div>{ps}</div></div>'
    andre = [x for x in SYSTEMER if x["slug"] != s["slug"]]
    samme = [x for x in andre if x["omraade"] == s["omraade"]]
    rest = [x for x in andre if x["omraade"] != s["omraade"]]
    relaterede = (samme + rest)[:3]
    emne = f"/kontakt/?emne={s['navn'].replace(' ', '%20')}"
    krop = f"""
<section class="phero" aria-labelledby="h1">
  <div class="wrap">
    <nav class="crumbs" aria-label="Brødkrumme"><a href="/systemer/">Systemer</a><span aria-hidden="true">/</span><a href="/systemer/#{o['id']}">{e(o['navn'])}</a></nav>
    <h1 id="h1">{e(s['navn'])}</h1>
    <p class="lead">{e(s['kort'])}</p>
    <div class="actions">
      <a class="btn btn-primary" href="{emne}"><span>Hør mere om systemet</span>{ikon('arrow')}</a>
      <a class="btn btn-ghost" href="/systemer/">Se alle systemer</a>
    </div>
  </div>
</section>

<section aria-labelledby="h-opg">
  <div class="wrap">
    <div class="head" data-rv>
      <span class="eyebrow" id="h-opg">Opgaven i dag</span>
      <p class="problem">{e(s['problem'])}</p>
    </div>
    <h2 class="sr">Sådan arbejder systemet</h2>
    <p class="intro muted" style="margin:0 0 22px">Sådan arbejder systemet, trin for trin. {e(s.get('trin_note','Eksemplet viser en typisk opsætning. Vi tilpasser trinene til jer.'))}</p>
    <ol class="steps" data-rv="list">{''.join(trin)}</ol>
    {noter}
  </div>
</section>

<section class="tone" aria-labelledby="h-saet">
  <div class="wrap">
    <div class="head" data-rv>
      <h2 id="h-saet">Sådan kan I få det</h2>
      <p class="intro muted">I vælger selv, hvor meget det skal tilpasses, og hvor det skal køre.</p>
    </div>
    <div class="split" data-rv="list">
      <article class="panel">
        <h3>Standard eller skræddersyet</h3>
        <ul class="opts">
          <li><b>Hurtigt i gang</b><span>Vi tager vores grundopsætning af systemet og kobler den til jeres værktøjer.</span></li>
          <li><b>Skræddersyet</b><span>Vi bygger systemet efter den måde, I arbejder på, og retter det til, indtil det passer.</span></li>
        </ul>
      </article>
      <article class="panel">
        <h3>Hvor det kører</h3>
        <ul class="opts">
          <li><b>Hos Nordagent</b><span>Vi bygger og driver systemet på vores egne servere i EU. Det giver den løsning, der passer bedst til netop jeres virksomhed.</span></li>
          <li><b>I jeres egne værktøjer</b><span>Vi bygger det i det miljø, I allerede har, fx Microsoft 365 eller Google Workspace.</span></li>
        </ul>
      </article>
      <article class="panel" style="grid-column:1/-1">
        <h3>Kan kobles til fx</h3>
        <div class="sysrow">{chips}<span class="chip">og mange flere</span></div>
        <p>Bruger I et andet system? Så undersøger vi, hvordan vi kan koble os på det.</p>
      </article>
    </div>
  </div>
</section>

<section aria-labelledby="h-cta">
  <div class="wrap">
    <div class="band on-dark" data-rv style="margin-top:0">
      <div>
        <h2 id="h-cta" style="font-size:clamp(1.4rem,2.3vw,1.8rem)">Vil I høre mere om {e(s['om'])}?</h2>
        <p>Fortæl os kort, hvordan opgaven ser ud hos jer. Så svarer vi, om og hvordan systemet kan hjælpe, og I får en pris, før vi går i gang.</p>
      </div>
      <a class="btn btn-light" href="{emne}"><span>Tag en snak</span>{ikon('arrow')}</a>
    </div>
    <div style="margin-top:clamp(48px,6vw,80px)">
      <h2 style="font-size:clamp(1.5rem,2.6vw,2rem);margin-bottom:22px">Andre systemer</h2>
      <ul class="cards" data-rv="list">{''.join(kort(x) for x in relaterede)}</ul>
    </div>
  </div>
</section>
"""
    ld = [{
        "@context": "https://schema.org", "@type": "Service", "name": s["navn"], "description": s["kort"],
        "provider": {"@id": DOMAENE + "/#organization"}, "areaServed": {"@type": "Country", "name": "Denmark"},
        "url": f"{DOMAENE}/systemer/{s['slug']}/",
    }]
    return krop, ld


def laes_side(fil):
    tekst = fil.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", tekst, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines())
    return meta, tekst[m.end():]


def skriv(sti, indhold):
    ud = ROD / sti.strip("/") / "index.html" if sti.endswith("/") else ROD / sti.lstrip("/")
    if sti == "/":
        ud = ROD / "index.html"
    ud.parent.mkdir(parents=True, exist_ok=True)
    ud.write_text(indhold, encoding="utf-8")
    return ud


def main():
    pladsholdere = {
        "{{KATALOG}}": katalog_html(),
        "{{UDVALG}}": udvalg_html(),
        "{{OMRAADE_NAV}}": omraade_nav(),
        "{{ANTAL}}": str(len(SYSTEMER)),
    }
    sider = []
    for fil in sorted((BYG / "sider").glob("*.html")):
        meta, krop = laes_side(fil)
        for k, v in pladsholdere.items():
            krop = krop.replace(k, v)
        ld = json.loads(meta["ld"]) if meta.get("ld") else None
        if meta.get("faq") == "ja":
            ld = (ld or []) + [faq_ld(krop)]
        side = head(meta["titel"], meta["beskrivelse"], meta["sti"], ld) + "\n" + header(meta["menu"]) + "\n" + krop + footer()
        skriv(meta["sti"], side)
        sider.append((meta["sti"], meta.get("prioritet", "0.6")))
    for s in SYSTEMER:
        krop, ld = systemside(s)
        titel = f"{s['navn']} · Nordagent"
        side = head(titel, s["kort"], f"/systemer/{s['slug']}/", ld) + "\n" + header("systemer") + "\n" + krop + footer()
        skriv(f"/systemer/{s['slug']}/", side)
        sider.append((f"/systemer/{s['slug']}/", "0.6"))
    # sitemap
    rækker = "\n".join(
        f"  <url><loc>{DOMAENE}{p if p != '/' else ''}</loc><lastmod>{I_DAG}</lastmod><priority>{pr}</priority></url>"
        for p, pr in sider)
    (ROD / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rækker}\n</urlset>\n',
        encoding="utf-8")
    print(f"Byggede {len(sider)} sider.")


def faq_ld(krop):
    par = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", krop, re.S)
    rens = lambda t: re.sub(r"<[^>]+>", "", t).strip()
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": rens(q), "acceptedAnswer": {"@type": "Answer", "text": rens(a)}} for q, a in par]}


if __name__ == "__main__":
    main()
