#!/usr/bin/env python3
"""Genera paginas estaticas para los buscadores: una por juego con su lista de logros (en ingles),
un indice de juegos, la documentacion en los 7 idiomas (docs/<idioma>/<tema>/) y el sitemap.xml.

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
FOOT = '''Greeny is an independent fan project, not affiliated with or endorsed by Nintendo. "Nintendo Switch" is a trademark of Nintendo. Greeny does not provide games or Nintendo files. Game names belong to their owners.'''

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
.btn{display:inline-block;padding:10px 18px;border-radius:12px;background:#1d8432;color:#fff;font-weight:800;text-decoration:none;margin:0 8px 8px 0}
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
.langs{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;margin:0 0 20px}
.topics{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px}
.topics a{display:block;height:100%;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;color:var(--ink);text-decoration:none}
.topics a:hover{border-color:var(--green)}.topics span{display:block;color:var(--muted);font-size:15px;margin-top:4px}
.doc{max-width:720px;margin-bottom:28px}.doc h3{font-size:17px;margin:20px 0 6px}.doc img{max-width:100%;height:auto;border-radius:12px;display:block}
.doc figure{margin:16px 0}.doc figcaption{color:var(--muted);font-size:14px;margin-top:6px}.doc li{margin:4px 0}
.doc kbd{display:inline-block;min-width:24px;text-align:center;padding:0 7px;border-radius:99px;background:var(--ink);color:#0b2114;font:700 13px/22px system-ui,sans-serif}
.doc code{background:rgba(255,255,255,.1);border-radius:6px;padding:1px 6px}.doc pre{overflow:auto;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px}
.doc pre code{background:none;padding:0}.doc .note{background:var(--card);border:1px solid rgba(247,201,30,.35);border-radius:12px;padding:12px 14px}
.table{overflow:auto}.doc table{border-collapse:collapse;width:100%}.doc th,.doc td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid var(--line)}
@media(max-width:560px){header nav .wide{display:none}}
footer{border-top:1px solid var(--line);margin-top:40px;padding:20px 0;color:var(--muted);font-size:13px}
"""


# textos fijos de las paginas de documentacion: juegos, ranking, descargar, documentacion, aviso del pie
WORDS = {
    "en": ("Games", "Ranking", "Download", "Documentation", "Next", "Open it in the website, with search", ""),
    "es": ("Juegos", "Ranking", "Descargar", "Documentación", "Siguiente", "Abrir en la web, con buscador", "Greeny es un proyecto de fans independiente, no afiliado ni avalado por Nintendo. No incluye juegos ni archivos de Nintendo."),
    "fr": ("Jeux", "Classement", "Télécharger", "Documentation", "Suivant", "Ouvrir sur le site, avec la recherche", "Greeny est un projet de fans indépendant, ni affilié à Nintendo ni approuvé par Nintendo. Il ne contient ni jeux ni fichiers de Nintendo."),
    "ru": ("Игры", "Рейтинг", "Скачать", "Документация", "Далее", "Открыть на сайте, с поиском", "Greeny — независимый фанатский проект, не связанный с Nintendo и не одобренный ею. Он не содержит игр и файлов Nintendo."),
    "zh": ("游戏", "排行榜", "下载", "文档", "下一页", "在网站中打开（可搜索）", "Greeny 是独立的粉丝项目，与任天堂无关，也未获其认可。不包含任何任天堂的游戏或文件。"),
    "pl": ("Gry", "Ranking", "Pobierz", "Dokumentacja", "Dalej", "Otwórz na stronie, z wyszukiwarką", "Greeny to niezależny projekt fanowski, niezwiązany z Nintendo ani przez nie niezatwierdzony. Nie zawiera gier ani plików Nintendo."),
    "pt": ("Jogos", "Ranking", "Baixar", "Documentação", "Próximo", "Abrir no site, com busca", "Greeny é um projeto de fãs independente, não afiliado à Nintendo nem endossado por ela. Não inclui jogos nem arquivos da Nintendo."),
}
LANGS = [("en", "en", "English"), ("es", "es", "Español"), ("fr", "fr", "Français"), ("pt", "pt-BR", "Português"),
         ("ru", "ru", "Русский"), ("zh", "zh-CN", "简体中文"), ("pl", "pl", "Polski")]


def doc_parse(txt):
    """El mismo formato que lee web/js/docs.js: temas "# ", descripcion "> " y apartados "## "."""
    secs, sec, art, code = [], None, None, False
    for line in txt.replace("\r", "").split("\n"):
        if line.startswith("```"):
            code = not code
        m = None if code else re.match(r"^(##?) (.*?)(?: \{([\w-]+)\})?\s*$", line)
        if m and m[1] == "#":
            sec, art = {"t": m[2], "id": m[3], "d": "", "arts": []}, None
            secs.append(sec)
        elif m and sec:
            art = {"t": m[2], "id": m[3] or f"{sec['id']}-{len(sec['arts'])}", "body": []}
            sec["arts"].append(art)
        elif art:
            art["body"].append(line)
        elif sec and line.startswith("> "):
            sec["d"] = line[2:]
    return secs


def doc_inline(s, where):
    def one(m):
        if m[1]:
            return f"<strong>{doc_inline(m[1], where)}</strong>"
        if m[2]:
            return f"<code>{E(m[2])}</code>"
        if m[3]:
            return f"<kbd>{E('−' if m[3] == '-' else m[3])}</kbd>"
        href = where.get(m[5][1:], "../") if m[5][0] == "#" else m[5]
        return f'<a href="{E(href)}">{E(m[4])}</a>'
    out, at = [], 0
    for m in re.finditer(r"\*\*(.+?)\*\*|`([^`]+)`|\{([^{}\s]{1,3})\}|\[([^\]]+)\]\((#[\w-]+|https://[^\s)]+)\)", s):
        out += [E(s[at:m.start()]), one(m)]
        at = m.end()
    return "".join(out) + E(s[at:])


def doc_body(lines, where, imgs):
    out, i = [], 0
    inl = lambda t: doc_inline(t, where)
    while i < len(lines):
        s = lines[i]
        i += 1
        if not s.strip() or s == "!108":
            continue
        if s.startswith("```"):
            k = []
            while i < len(lines) and not lines[i].startswith("```"):
                k.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{E(chr(10).join(k))}</code></pre>")
            continue
        m = re.match(r"^!\[(.*?)\]\((img/[\w/.-]+)(?: (\d+)x(\d+))?\)", s)
        if m:
            size = f' width="{m[3]}" height="{m[4]}"' if m[3] else ""
            out.append(f'<figure><img src="{imgs}{m[2]}" alt="{E(m[1])}"{size} loading="lazy"><figcaption>{E(m[1])}</figcaption></figure>')
        elif s.startswith("! "):
            out.append(f'<p class="note">{inl(s[2:])}</p>')
        elif s.startswith("### "):
            out.append(f"<h3>{E(s[4:])}</h3>")
        elif re.match(r"^(- |\d+\. )", s):
            tag, rx = ("ul", r"^- ") if s[0] == "-" else ("ol", r"^\d+\. ")
            k, i = [s], i
            while i < len(lines) and re.match(rx, lines[i]):
                k.append(lines[i])
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inl(re.sub(rx, '', t))}</li>" for t in k) + f"</{tag}>")
        elif s[0] == "|":
            k = [s]
            while i < len(lines) and lines[i].startswith("|"):
                k.append(lines[i])
                i += 1
            rows = [[c.strip() for c in t.strip().strip("|").split("|")] for t in k if not re.match(r"^\|[\s|:-]+$", t)]
            out.append('<div class="table"><table><thead><tr>' + "".join(f"<th>{inl(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table></div>")
        else:
            out.append(f"<p>{inl(s)}</p>")
    return "".join(out)


def doc_plain(art):
    t = " ".join(x for x in art["body"] if not x.startswith(("![", "!108", "```", "|")))
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    return re.sub(r"\s+", " ", re.sub(r"[*`{}]|(?:^|\s)(?:!|-|###)(?=\s)", " ", t)).strip()


def docs(web):
    """La documentacion (web/docs/<idioma>.md) en paginas normales: la de la web vive tras un "#" y no se indexa."""
    all_ = {}
    for l, _, _ in LANGS:
        with open(os.path.join(web, "docs", l + ".md"), encoding="utf-8") as f:
            all_[l] = doc_parse(f.read())
    slug = {s["id"]: slugify(s["t"]) for s in all_["en"]}  # la misma direccion en todos los idiomas, en ingles
    paths = []
    for l, code, _ in LANGS:
        secs, w = [s for s in all_[l] if s["id"] in slug], WORDS[l]
        def alts(tail):
            return [(c, f"docs/{x}/{tail}") for x, c, _ in LANGS] + [("x-default", f"docs/en/{tail}")]
        def langs(tail, up):
            return '<p class="langs">' + " ".join(f'<a href="{up}{x}/{tail}" hreflang="{c}" lang="{c}">{n}</a>' if x != l else f"<b>{n}</b>" for x, c, n in LANGS) + "</p>"
        def put(tail, title, desc, body, ld):
            path = f"docs/{l}/{tail}"
            os.makedirs(os.path.join(web, path), exist_ok=True)
            with open(os.path.join(web, path, "index.html"), "w", encoding="utf-8") as f:
                f.write(page(title, desc, path, body, ld=ld, depth=3 if tail else 2, lang=l, alts=alts(tail)))
            paths.append(path)
        put("", f"Greeny: {w[3]}", " ".join(s["d"] for s in secs[:3]),
            f'<h1 style="margin-top:28px">{E(w[3])}</h1>{langs("", "../")}<ul class="topics">'
            + "".join(f'<li><a href="{slug[s["id"]]}/"><strong>{E(s["t"])}</strong><span>{E(s["d"])}</span></a></li>' for s in secs) + "</ul>", None)
        for n, s in enumerate(secs):
            where = {}
            for o in secs:
                base = "" if o is s else f"../{slug[o['id']]}/"
                where[o["id"]] = base or "#"
                where.update({a["id"]: f"{base}#{a['id']}" for a in o["arts"]})
            nxt = secs[n + 1] if n + 1 < len(secs) else None
            tail = slug[s["id"]] + "/"
            ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Greeny", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": w[3], "item": f"{SITE}docs/{l}/"},
                {"@type": "ListItem", "position": 3, "name": s["t"], "item": f"{SITE}docs/{l}/{tail}"}]}]
            if s["id"] == "preguntas":
                ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": code, "mainEntity": [
                    {"@type": "Question", "name": a["t"], "acceptedAnswer": {"@type": "Answer", "text": doc_plain(a)}} for a in s["arts"]]})
            body = (f'<p class="crumbs"><a href="../../../">Greeny</a> › <a href="../">{E(w[3])}</a> › {E(s["t"])}</p><h1>{E(s["t"])}</h1>'
                    f'<p class="stats">{E(s["d"])}</p>{langs(tail, "../../")}<article class="doc">'
                    + "".join(f'<h2 id="{a["id"]}">{E(a["t"])}</h2>{doc_body(a["body"], where, "../../")}' for a in s["arts"]) + "</article><p>"
                    + (f'<a class="btn" href="../{slug[nxt["id"]]}/">{E(w[4])}: {E(nxt["t"])}</a>' if nxt else "")
                    + f'<a class="btn alt" href="../../../#/docs/{s["id"]}">{E(w[5])}</a></p>')
            put(tail, f"{s['t']} | Greeny", s["d"], body, ld)
    return paths


def page(title, desc, path, body, image=None, ld=None, depth=1, lang="en", alts=()):
    up = "../" * depth
    w = WORDS[lang]
    code = next(c for x, c, _ in LANGS if x == lang)
    links = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{p}">\n' for c, p in alts)
    canon = SITE + path
    img = image or SITE + "img/compartir.jpg"
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    about = "" if alts else f"""<section class="about">
<h2>What is Greeny?</h2>
<p>Greeny is a free achievement system for Nintendo Switch games, made by fans. It runs while you play, on the console or next to an emulator on Windows, unlocks achievements in real time with a pop-up, and syncs them to your profile so you can compare with friends and climb the rankings.</p>
<p><a class="btn" href="https://github.com/JhondyDario/Greeny/releases/latest">Download Greeny</a><a class="btn alt" href="{up}docs/en/">Read the documentation</a></p>
</section>
"""
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
{links}<link rel="icon" href="{up}img/favicon.png?v=2" sizes="64x64">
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
<nav><a class="wide" href="{up}docs/{lang}/">{w[3]}</a><a href="{up}games/">{w[0]}</a><a class="wide" href="{up}#/ranking">{w[1]}</a><a href="https://github.com/JhondyDario/Greeny/releases/latest">{w[2]}</a></nav>
</div></header>
<main class="wrap">
{body}
{about}</main>
<footer><div class="wrap">{w[6] or FOOT}</div></footer>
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
            extra = (f'<h2>Stamp achievements</h2><p class="stats"><b>{len(seals)}</b> stamps, {what}. Every time the game saves, '
                     f'Greeny reads your save and sticks a stamp in your album for what you have already done, even if it was years ago.</p><ul class="list">'
                     + "".join(f'<li class="ach"><div><h3>{E(s["name_en"] or s["name_es"])}</h3><p>{E(s["desc_en"] or s["desc_es"] or "")}</p></div></li>' for s in seals)
                     + "</ul>")
            if not main:  # lo bueno de este juego son las estampillas: van primero
                intro = "Every time the game saves, Greeny adds a stamp to your album for everything your save shows you have done. They are the achievements in your own save, no cheating."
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
    sm += [f"<url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>" for p in docs(web)]
    sm.append("</urlset>")
    open(os.path.join(web, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    print(f"{len(games)} paginas de juegos, {total} logros")


if __name__ == "__main__":
    main()
