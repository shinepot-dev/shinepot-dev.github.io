#!/usr/bin/env python3
"""apps.json -> index.html, games/index.html, tools/index.html.  Do not edit those by hand."""
import json, os, sys
from html import escape as e
os.chdir(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open("apps.json", encoding="utf-8"))
bi = lambda d: f'<span lang="en">{e(d["en"])}</span><span lang="ko">{e(d["ko"])}</span>'
t = lambda en, ko: bi({"en": en, "ko": ko})
LANG = "<script>try{var l=localStorage.getItem('lang')}catch(e){}document.documentElement.lang=l||(/^ko/i.test(navigator.language)?'ko':'en')</script>"
SWITCH = "<script>document.getElementById('lang').onclick=()=>{const h=document.documentElement;h.lang=h.lang==='ko'?'en':'ko';try{localStorage.setItem('lang',h.lang)}catch(e){}}</script>"
BTN = f'<button id="lang" type="button">{t("한국어", "English")}</button>'

def page(title, desc, image, path, cls, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.shinepot.com/img/{image}">
<link rel="canonical" href="https://www.shinepot.com{path}">
<meta name="theme-color" content="#07051A">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/site.css">
{LANG}
</head>
<body class="{cls}">
{body}
{SWITCH}
</body>
</html>
"""

def card(a):
    s = a["slug"]
    base = a.get("url", f"/{s}-site/")
    support, privacy = a.get("support", base + "support.html"), a.get("privacy", base + "privacy.html")
    icon = f"/img/{s}.png"
    need = [icon] + ([f"/img/{s}-shot.jpg"] if a.get("shot") else [])
    for f in need:
        if not os.path.exists(f[1:]): sys.exit(f"missing {f[1:]}")
    if a.get("shot"):
        art = f'<a class="art" href="{e(base)}" tabindex="-1" aria-hidden="true"><img src="/img/{s}-shot.jpg" alt="" loading="lazy"></a>'
        small = f'<img src="{icon}" alt="">'
    else:
        c = a["colors"]
        art = f'<a class="art solo" style="background:linear-gradient({e(c[0])},{e(c[1])})" href="{e(base)}" tabindex="-1" aria-hidden="true"><img src="{icon}" alt="" loading="lazy"></a>'
        small = ""
    store = "".join(f'<a class="get" href="{e(u)}">{e(n)}</a>' for n, u in a.get("store", {}).items())
    plat = f'<p>{e(a["platforms"])}</p>' if a.get("platforms") else ""
    return f"""<article>{art}<div class="about">{small}<div><h3>{bi(a["name"])}</h3><p>{bi(a["desc"])}</p>{plat}<div class="links">{store}<a href="{e(base)}">{t("Open page", "페이지 열기")}</a><a href="{e(support)}">{t("Support", "지원")}</a><a href="{e(privacy)}">{t("Privacy", "개인정보")}</a></div></div></div></article>"""

def section(en, ko, apps):
    return f'<h2>{t(en, ko)}</h2>\n<div class="grid">\n' + "\n".join(map(card, apps)) + "\n</div>" if apps else ""

def lists(apps):  # an app with a "store" link is out; one without is coming soon
    return "\n".join(filter(None, (section("Out now", "출시 중", [a for a in apps if a.get("store")]),
                                   section("Coming soon", "출시 예정", [a for a in apps if not a.get("store")]))))

def door(k, en, ko):
    return f'<a class="{k[0]}" href="/{k}/"><picture><source media="(max-width:700px),(orientation:portrait)" srcset="/img/{k}-wide.jpg"><img src="/img/{k}-tall.jpg" alt="shinepot {k}"></picture><b>{t(en, ko)}</b></a>'

def write(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

write("index.html", page("shinepot", "Games and tools for iPhone, iPad and Mac.", "games-wide.jpg", "/", "",
    f'<nav>{BTN}</nav>\n<h1>shinepot</h1>\n<main class="home">\n{door("games", "See games", "게임 보기")}\n{door("tools", "See tools", "도구 보기")}\n</main>'
    ).replace('<main class="home">', '<div class="home" role="main">').replace("</main>", "</div>"))
for k, other, en, ko in (("games", "tools", "Tools", "도구"), ("tools", "games", "Games", "게임")):
    write(f"{k}/index.html", page(f"shinepot {k}", f"{k.capitalize()} by shinepot, for iPhone, iPad and Mac.", f"{k}-wide.jpg", f"/{k}/", k,
        f'<header><nav><a href="/">{t("Home", "처음으로")}</a><a href="/{other}/">{t(en, ko)}</a>{BTN}</nav>\n<img src="/img/{k}-wide.jpg" alt="shinepot {k}"></header>\n<h1>shinepot {k}</h1>\n<main>\n' + lists(data[k]) + "\n</main>\n<footer>© 2026 shinepot</footer>"))
print("built:", ", ".join(f"{k} {len(data[k])}" for k in ("games", "tools")))
