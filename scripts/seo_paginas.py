#!/usr/bin/env python3
"""Genera paginas estaticas (en ingles) para los buscadores: una por juego con su lista de
logros, un indice de juegos y el sitemap.xml.

La web es una SPA con rutas "#/...", y Google no indexa lo que va despues del "#": sin esto
solo ve la portada. Estas paginas son HTML normal, con titulo y descripcion propios, para que
alguien que busque "<juego> achievements switch" pueda llegar a Greeny.

Solo usa la clave PUBLICA de Supabase (la misma de web/js/config.js) y lee lo que ya es publico.
Uso: python3 scripts/seo_paginas.py <carpeta web>
Lo corre GitHub Actions antes de publicar la web (.github/workflows/pages.yml).
"""
import datetime
import html
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request

SITE = "https://jhondydario.github.io/Greeny/"
STATUS = {  # mismo texto que la web en ingles
    "perfecto": ("Perfect", "Achievement list complete and tested."),
    "jugable": ("Playable", "Works well; more achievements to come."),
    "prueba": ("Testing", "Has achievements, but they may fail or change."),
    "sin_empezar": ("Not started", "No useful achievements yet."),
}
TIER = {"bronce": "Bronze", "plata": "Silver", "oro": "Gold"}
ORDER = {"perfecto": 0, "jugable": 1, "prueba": 2, "sin_empezar": 3}


def config(web):
    txt = open(os.path.join(web, "js", "config.js"), encoding="utf-8").read()
    url = re.search(r"https://[a-z0-9]+\.supabase\.co", txt).group(0)
    key = re.search(r"sb_publishable_[A-Za-z0-9_-]+", txt).group(0)
    return url, key


def rest(url, key, table, query):
    out, start = [], 0
    while True:  # Supabase devuelve como mucho 1000 filas por pedido
        req = urllib.request.Request(f"{url}/rest/v1/{table}?{query}",
                                     headers={"apikey": key, "Range": f"{start}-{start + 999}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            rows = json.load(r)
        out += rows
        if len(rows) < 1000:
            return out
        start += 1000


def sellos(url, key):
    """Estampillas del Album por juego, y cuales juegos usan los logros de Steam. Si aun no estan, nada."""
    try:
        by = {}
        for s in rest(url, key, "stamps", "select=title_id,stamp_id,name_en,name_es,desc_en,desc_es,sort&order=title_id,sort"):
            by.setdefault(s["title_id"], []).append(s)
        req = urllib.request.Request(f"{url}/rest/v1/rpc/stamp_catalog", data=b"{}",
                                     headers={"apikey": key, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return by, {g["title_id"] for g in json.load(r) if g["official"]}
    except OSError as e:
        print("sin estampillas:", e)
        return {}, set()


def slugify(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.lower()).strip("-")
    return s or "game"


def public(url, bucket, path):
    return f"{url}/storage/v1/object/public/{bucket}/{urllib.parse.quote(path)}" if path else None


E = html.escape

CSS = """:root{--bg:#07140d;--card:#12241a;--ink:#f2f7f1;--muted:#a9bcab;--line:rgba(255,255,255,.13);--green:#35c24a;--gold:#f7c91e;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--green)}.wrap{max-width:960px;margin:0 auto;padding:0 16px}
header{border-bottom:1px solid var(--line)}header .wrap{display:flex;align-items:center;gap:10px;min-height:64px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);font-weight:800;font-size:20px;text-decoration:none}
.brand img{border-radius:10px}header nav{margin-left:auto;display:flex;gap:16px;flex-wrap:wrap}header nav a{color:var(--muted);text-decoration:none}
header nav a:hover{color:var(--ink)}
.crumbs{color:var(--muted);font-size:14px;margin:20px 0 0}.crumbs a{color:var(--muted)}
.hero{display:flex;gap:24px;align-items:flex-start;margin:16px 0 28px;flex-wrap:wrap}
.hero img{width:220px;max-width:100%;aspect-ratio:1;object-fit:cover;border-radius:14px;background:var(--card)}
.hero div{flex:1;min-width:240px}h1{font-size:clamp(26px,4vw,38px);line-height:1.15;margin:0 0 10px}
.pill{display:inline-block;padding:3px 10px;border-radius:99px;font-size:13px;font-weight:700;background:rgba(53,194,74,.18);color:var(--green);margin-right:6px}
.pill.st-prueba{background:rgba(247,201,30,.16);color:var(--gold)}.pill.st-sin_empezar{background:rgba(255,255,255,.1);color:var(--muted)}
.stats{color:var(--muted);margin:10px 0 16px}.stats b{color:var(--ink)}
.btn{display:inline-block;padding:10px 18px;border-radius:12px;background:var(--green);color:#06210f;font-weight:800;text-decoration:none;margin:0 8px 8px 0}
.btn.alt{background:transparent;color:var(--ink);border:1px solid var(--line)}
h2{font-size:22px;margin:28px 0 12px}
.list{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.ach{display:flex;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px}
.ach img,.ach .ph{width:56px;height:56px;border-radius:10px;flex:none;background:rgba(255,255,255,.06)}
.ach div{flex:1;min-width:0}.ach h3{margin:0;font-size:16px}.ach p{margin:2px 0 0;color:var(--muted);font-size:14px}
.pts{flex:none;text-align:right;font-weight:800;color:var(--gold);font-size:15px}.pts small{display:block;color:var(--muted);font-weight:600;font-size:12px}
.games{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}
.games a{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;color:var(--ink);text-decoration:none}
.games img{width:100%;aspect-ratio:1;object-fit:cover;display:block;background:rgba(255,255,255,.06)}
.games span{display:block;padding:8px 10px;font-size:14px;font-weight:700}.games small{display:block;color:var(--muted);font-weight:500}
.about{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:32px 0}.about h2{margin-top:0}
@media(max-width:560px){header nav .wide{display:none}}
footer{border-top:1px solid var(--line);margin-top:40px;padding:20px 0;color:var(--muted);font-size:13px}
"""


def page(title, desc, path, body, image=None, ld=None, depth=1):
    up = "../" * depth
    canon = SITE + path
    img = image or SITE + "img/compartir.jpg"
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{up}img/favicon.png?v=2" sizes="64x64">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Greeny Achievements">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{E(img)}">
<meta name="twitter:card" content="{'summary' if image else 'summary_large_image'}">
<meta name="theme-color" content="#0b2114">
<link rel="stylesheet" href="{up}games/seo.css">
{lds}
</head>
<body>
<header><div class="wrap">
<a class="brand" href="{up}"><img src="{up}img/icon.png?v=2" alt="" width="40" height="40">Greeny</a>
<nav><a class="wide" href="{up}#/como-funciona">How it works</a><a href="{up}games/">Games</a><a class="wide" href="{up}#/ranking">Ranking</a><a href="https://github.com/JhondyDario/Greeny/releases/latest">Download</a></nav>
</div></header>
<main class="wrap">
{body}
<section class="about">
<h2>What is Greeny?</h2>
<p>Greeny is a free achievement system for the Nintendo Switch, made by fans. It runs on your console while you play, unlocks achievements in real time with a pop-up, and syncs them to your profile so you can compare with friends and climb the rankings.</p>
<p><a class="btn" href="https://github.com/JhondyDario/Greeny/releases/latest">Download Greeny</a><a class="btn alt" href="{up}#/como-funciona">How it works</a></p>
</section>
</main>
<footer><div class="wrap">Greeny is an independent fan project, not affiliated with or endorsed by Nintendo. "Nintendo Switch" is a trademark of Nintendo. Greeny does not provide games or Nintendo files. Game names belong to their owners.</div></footer>
</body>
</html>
"""


def main():
    web = sys.argv[1] if len(sys.argv) > 1 else "web"
    url, key = config(web)
    games = rest(url, key, "games", "select=title_id,name,status,kind,third_party,cover_path,updated_at&published=eq.true&order=name")
    achs = rest(url, key, "achievements", "select=title_id,ach_id,name_en,name_es,desc_en,desc_es,points,tier,icon_path,sort&order=title_id,sort")
    by = {}
    for a in achs:
        by.setdefault(a["title_id"], []).append(a)
    games = [g for g in games if by.get(g["title_id"]) and g["status"] != "no_jugable"]  # solo juegos con logros que se puedan jugar con Greeny
    stamps, official = sellos(url, key)
    games.sort(key=lambda g: (ORDER.get(g["status"], 9), g["name"].lower()))

    out = os.path.join(web, "games")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "seo.css"), "w", encoding="utf-8").write(CSS)
    used, urls, cards, slugs = set(), [], [], {}
    today = datetime.date.today().isoformat()
    for g in games:
        slug = slugify(g["name"])
        if slug in used:
            slug += "-" + g["title_id"].lower()
        used.add(slug)
        slugs[g["title_id"]] = slug
        tid, name = g["title_id"], g["name"]
        lst = by[tid]
        pts = sum(a["points"] or 0 for a in lst)
        st, st_help = STATUS.get(g["status"], STATUS["sin_empezar"])
        kind = "Port" if g["kind"] == "port" or tid.startswith("05") else ("Third party" if g["third_party"] else "First party")
        cover = public(url, "covers", g["cover_path"])
        items = []
        for a in lst:
            n = a["name_en"] or a["name_es"] or a["ach_id"]
            d = a["desc_en"] or a["desc_es"] or ""
            icon = public(url, "icons", a["icon_path"])
            pic = f'<img src="{E(icon)}" alt="" width="56" height="56" loading="lazy">' if icon else '<span class="ph"></span>'
            tier = TIER.get(a["tier"] or "", "")
            items.append(f'<li class="ach">{pic}<div><h3>{E(n)}</h3><p>{E(d)}</p></div>'
                         f'<span class="pts">{a["points"] or 0} pts{f"<small>{tier}</small>" if tier else ""}</span></li>')
        title = f"{name} Achievements (Nintendo Switch) | Greeny"
        desc = (f"All {len(lst)} achievements for {name} on Nintendo Switch, worth {pts} points. "
                f"Unlock them on your console with Greeny, free and fan-made.")
        extra, seals, main = "", stamps.get(tid, []), g["status"] in ("perfecto", "jugable")
        intro = f"{E(st_help)} Track every achievement below on your Switch with Greeny: they unlock while you play and show up on your profile."
        if seals:
            what = "the same achievements it has on Steam" if tid in official else "made by Greeny"
            extra = (f'<h2>Stamp achievements</h2><p class="stats"><b>{len(seals)}</b> stamps, {what}. When you close the game, '
                     f'Greeny reads your save and sticks a stamp in your album for what you have already done, even if it was years ago. Stamps arrive on the console with Greeny 1.0.8.</p><ul class="list">'
                     + "".join(f'<li class="ach"><div><h3>{E(s["name_en"] or s["name_es"])}</h3><p>{E(s["desc_en"] or s["desc_es"] or "")}</p></div></li>' for s in seals)
                     + "</ul>")
            if not main:  # lo bueno de este juego son las estampillas: van primero
                intro = "Close the game and Greeny adds a stamp to your album for everything your save shows you have done. They are the achievements in your own save, no cheating."
                title = f"{name} Achievements on Nintendo Switch: {len(seals)} Stamp Achievements | Greeny"
                desc = (f"{len(seals)} achievements for {name} on Nintendo Switch"
                        f"{', the same ones it has on Steam' if tid in official else ''}, read from your save. "
                        f"Everything you already did counts. Free with Greeny.")
        path = f"games/{slug}/"
        app = f"../../#/juego/{tid}"
        body = f"""<p class="crumbs"><a href="../../">Greeny</a> › <a href="../">Games</a> › {E(name)}</p>
<div class="hero">{f'<img src="{E(cover)}" alt="{E(name)} cover" width="220" height="220">' if cover else ''}
<div><h1>{E(name)} achievements</h1>
<span class="pill st-{E(g['status'] or 'sin_empezar')}" title="{E(st_help)}">{st}</span><span class="pill">{kind}</span>
<p class="stats">{f"<b>{len(seals)}</b> stamps · " if seals else ""}<b>{len(lst)}</b> achievements · <b>{pts}</b> points</p>
<p>{intro}</p>
<a class="btn" href="{app}">See live stats and who unlocked them</a></div></div>
{"" if main else extra}
<h2>{"Achievement list" if main or not seals else "Achievements while you play"}</h2>
<ul class="list">{''.join(items)}</ul>{extra if main else ""}"""
        ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Greeny", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": "Games", "item": SITE + "games/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": SITE + path}]},
              {"@context": "https://schema.org", "@type": "ItemList", "name": f"{name} achievements",
               "numberOfItems": len(lst), "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "name": a["name_en"] or a["name_es"] or a["ach_id"]}
                   for i, a in enumerate(lst)]}]
        os.makedirs(os.path.join(out, slug), exist_ok=True)
        open(os.path.join(out, slug, "index.html"), "w", encoding="utf-8").write(
            page(title, desc, path, body, image=cover, ld=ld, depth=2))
        urls.append((path, (g["updated_at"] or today)[:10]))
        pic = f'<img src="{E(cover)}" alt="" loading="lazy">' if cover else '<img alt="">'
        cards.append(f'<li><a href="{slug}/">{pic}<span>{E(name)}<small>{len(lst)} achievements{f" · {len(seals)} stamps" if seals else ""} · {st}</small></span></a></li>')

    # para el boton Compartir de la web (title_id -> carpeta)
    open(os.path.join(out, "slugs.json"), "w", encoding="utf-8").write(json.dumps(slugs, separators=(",", ":")))
    total = sum(len(by[g["title_id"]]) for g in games)
    body = f"""<p class="crumbs"><a href="../">Greeny</a> › Games</p>
<h1>Nintendo Switch games with achievements</h1>
<p class="stats"><b>{len(games)}</b> games · <b>{total}</b> achievements. Pick a game to see its full achievement list.</p>
<ul class="games">{''.join(cards)}</ul>"""
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(
        page("Nintendo Switch Games with Achievements | Greeny",
             f"Browse {len(games)} Nintendo Switch games with {total} achievements you can unlock on your console with Greeny, free and fan-made.",
             "games/", body, depth=1))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
          f"<url><loc>{SITE}</loc><lastmod>{today}</lastmod></url>", f"<url><loc>{SITE}games/</loc><lastmod>{today}</lastmod></url>"]
    sm += [f"<url><loc>{SITE}{p}</loc><lastmod>{d}</lastmod></url>" for p, d in urls]
    sm.append("</urlset>")
    open(os.path.join(web, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    print(f"{len(games)} paginas de juegos, {total} logros")


if __name__ == "__main__":
    main()
