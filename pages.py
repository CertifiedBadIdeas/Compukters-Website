"""Render English and Russian pages with relative links for project Pages."""
import hashlib
import json
import re
from html import escape
from pathlib import Path
from guides import GUIDES


def translate(html, ru):
    return re.sub(r"\[\[([^|]+?)\|(.+?)\]\]", lambda m: m[2 if ru else 1], html)


def detail(rows, ru):
    def t(en, rus):
        return rus if ru else en

    key = rows[0]["id"]
    title = escape(rows[0]["display"])
    body = f'<section class="wrap guide"><a href="../../{t("index", "ru")}.html#addons">← {t("Addons", "Аддоны")}</a><h1>{title}</h1>'
    if key in GUIDES:
        _, en, rus, package, program = GUIDES[key]
        body += f"""<p>{t(en, rus)}</p>
        <h3>compukter.toml</h3><pre>addons = ["{key}"]</pre>
        <h3>src/main.kt</h3><pre>import {package}

fun main() {{
    {escape(program)}
}}</pre>"""
    body += f'<h2>{t("Versions", "Версии")}</h2>'
    body += '<div id="versions">'
    for row in rows:
        deps = "".join(f'<li>{escape(d["modId"])} <code>{escape(d["versionRange"])}</code> ({escape(d["type"])})</li>'
                       for d in row["dependencies"])
        links = "".join(f'<a href="{escape(row["files"][kind]["url"])}">{label} ↓</a>'
                        for kind, label in (("production", t("Mod JAR", "JAR мода")),
                                            ("development", "Dev JAR"), ("guest", "CAGB")))
        body += f"""<article id="v{escape(row['version'])}">
        <h3>{escape(row['version'])} · Minecraft {escape(row['minecraft'])}</h3>
        <p><a href="{escape(row['url'])}">{escape(row['tag'])} ↗</a></p>
        <p>{escape(row['notes'].replace('**', ''))}</p>
        <strong>{t("Dependencies", "Зависимости")}</strong><ul>{deps}</ul>
        <div class="actions">{links}</div>
        <details><summary>SHA-256</summary>{escape(row['files']['production']['sha256'])}</details></article>"""
    return body + "</div></section>"


def asset_url(name):
    version = hashlib.sha256((Path("public") / name).read_bytes()).hexdigest()[:16]
    return f"{name}?v={version}"


def render(data, out):
    css = asset_url("style.css")
    template = Path("home.html").read_text().replace("{{stylesheet}}", css)
    # Keep the standalone page and the inline letter in sync.
    body = Path("letter-body.html").read_text()
    letter = Path("letter.html").read_text().replace("{{letter_body}}", body)
    (out / "letter.html").write_text(letter.replace("{{stylesheet}}", asset_url("letter.css")))
    story = Path("story.html").read_text().replace("{{letter_body}}", body)
    story = story.replace("{{quarry}}", asset_url("quarry.svg"))
    story = story.replace("{{turtle_script}}", asset_url("turtle.js"))
    groups = {}
    for row in data["addons"]:
        key = row["id"]
        if not re.fullmatch("[a-z0-9_-]+", key):
            raise ValueError(f"Invalid addon ID {key}")
        row["display"] = GUIDES[key][0] if key in GUIDES else row["name"]
        groups.setdefault(key, []).append(row)
    # Version both requests so a fresh page cannot reuse a previous release's catalog.
    catalog_id = hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()[:16]
    script_url = asset_url("site.js")
    script = f'<script defer src="{script_url}" data-catalog="index.json?v={catalog_id}"></script>'
    for ru, filename in enumerate(("index.html", "ru.html")):
        html = translate(template, ru).replace("{{story}}", story if ru else "")
        (out / filename).write_text(html.replace("{{catalog_script}}", script))
        head = html.split("<main>")[0].replace('href="#', f'href="../../{filename}#')
        head = head.replace(f'href="{css}"', f'href="../../{css}"').replace("{{catalog_script}}", '')
        for key, rows in groups.items():
            folder = out / "addons" / key
            folder.mkdir(parents=True, exist_ok=True)
            loader = f'<script defer src="../../{script_url}" data-addon="{key}"></script>'
            page = head.replace("</head>", loader + "</head>").replace("<title>", "<title>" + escape(rows[0]["display"]) + " · ")
            (folder / filename).write_text(page + "<main>" + detail(rows, ru) + "</main></body></html>")
