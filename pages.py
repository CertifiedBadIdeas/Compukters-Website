"""Render English and Russian pages with relative links for project Pages."""
import hashlib
import json
import re
from html import escape
from pathlib import Path
from guides import GUIDES

ROOT = "/Compukters-Website"
STABLE = "0.7.0"


def translate(html, ru):
    html = html.replace("{{stable}}", STABLE)
    return re.sub(r"\[\[([^|]*?)\|(.+?)\]\]", lambda m: m[2 if ru else 1], html)


# The short examples in GUIDES use just these Kotlin and TOML token forms.
SNIPPET_TOKEN = re.compile(
    r'(?P<string>"(?:\\.|[^"\\])*")|(?P<comment>//[^\n]*|\#[^\n]*)'
    r'|(?P<keyword>\b(?:import|fun|val|var|if|else|return|true|false|null)\b)'
    r'|(?P<number>\b\d+(?:\.\d+)?[fFL]?\b)'
    r'|(?P<provider>\b[A-Z]\w*)|(?P<function>\b\w+(?=\())'
    r'|(?P<property>(?<=\.)[a-z]\w*(?![\w.(])|^\w+(?=\s*=))', re.M
)


def snippet(language, source):
    parts = []
    pos = 0
    for token in SNIPPET_TOKEN.finditer(source):
        parts.append(escape(source[pos:token.start()]))
        parts.append(f'<span class="syntax-{token.lastgroup}">{escape(token[0])}</span>')
        pos = token.end()
    parts.append(escape(source[pos:]))
    return f'<pre><code class="language-{language}">{"".join(parts)}</code></pre>'


def detail(rows, ru):
    def t(en, rus):
        return rus if ru else en

    key = rows[0]["id"]
    title = escape(rows[0]["display"])
    body = f'<section class="wrap guide"><a href="../../{t("addons", "addons-ru")}.html">← {t("Addons", "Аддоны")}</a><h1>{title}</h1>'
    if key == "create":
        body += f'<a href="../../boiler.png"><img src="../../boiler.png" alt="{t("Create boiler monitor", "Мониторинг котла Create")}"></a>'
    if key in GUIDES:
        _, en, rus, package, program = GUIDES[key]
        manifest = snippet("toml", f'addons = ["{key}"]')
        main = snippet("kotlin", f"import {package}\n\nfun main() {{\n    {program}\n}}")
        body += f"""<p>{t(en, rus)}</p>
        <h3>compukter.toml</h3>{manifest}
        <h3>src/main.kt</h3>{main}"""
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


def shared(prefix=""):
    return (f'<script src="{prefix}{asset_url("theme.js")}"></script>\n'
            f'<link rel="stylesheet" href="{prefix}{asset_url("shared.css")}">')


def header(ru, alternate, prefix="", active=""):
    home = prefix + ("ru.html" if ru else "index.html")
    docs = prefix + ("docs/ru/" if ru else "docs/")
    template = translate(Path("header.html").read_text(), ru)
    if active:
        target = {"tutorials": "{{docs}}nightly/", "docs": "{{docs}}" + STABLE + "/"}.get(active, "{{prefix}}" + active)
        template = template.replace(f'href="{target}', f'aria-current="page" href="{target}')
    return (template.replace("{{prefix}}", prefix).replace("{{home}}", home).replace("{{alternate}}", alternate)
            .replace("{{docs}}", docs))


def render(data, out):
    css = asset_url("style.css")
    installer = Path("installer.bat").read_text()
    fallback = json.dumps({"core": data.get("core", []), "addons": data["addons"]}, ensure_ascii=True)
    universal = installer.replace("{{plan}}", "[]").replace("{{catalog}}", fallback)
    (out / "compukters-install.bat").write_bytes(universal.replace("\n", "\r\n").encode())
    template_js = "const batchTemplate = " + json.dumps(installer.replace("{{catalog}}", "{}")) + ";\n"
    (out / "installer.js").write_text(template_js)
    installer_id = hashlib.sha256(template_js.encode()).hexdigest()[:16]
    error = Path("404.html").read_text().replace("{{shared}}", shared(ROOT + "/"))
    error = error.replace("{{stylesheet}}", ROOT + "/" + css)
    for lang in ("en", "ru"):
        ru = lang == "ru"
        alternate = "?lang=en" if ru else "?lang=ru"
        error = error.replace("{{header_" + lang + "}}", header(ru, alternate, ROOT + "/"))
    (out / "404.html").write_text(error.replace("{{stable}}", STABLE))
    layout = Path("layout.html").read_text()
    titles = {
        "home": "[[Kotlin computers for Minecraft|Компьютеры на Kotlin для Minecraft]]",
        "downloads": "[[Downloads|Скачать]]",
        "addons": "[[Addons|Аддоны]]",
        "developers": "[[Development|Разработка]]",
    }
    templates = {key: Path(key + ".html").read_text() for key in titles}
    releases = data.get("core", [])
    current = "· v" + escape(releases[0]["version"]) if releases else ""
    history = "".join(f'<a href="{escape(row["url"])}">Compukters {escape(row["version"])} ↗</a>'
                      for row in releases if row.get("url"))
    sdk = "".join(f'<a href="{escape(row["sdk"])}">SDK · {escape(row["version"])} ↓</a>'
                  for row in releases if row.get("sdk"))
    letter = Path("letter.html").read_text().replace("{{stylesheet}}", asset_url("letter.css"))
    story = Path("story.html").read_text().replace("{{quarry}}", asset_url("quarry.svg"))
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
    builder = f'<script defer src="installer.js?v={installer_id}"></script>'
    for name in ("downloaders.js", "builder.js"):
        builder += f'<script defer src="{asset_url(name)}"></script>'
    scripts = {"downloads": builder + script, "addons": script}

    def write_page(path, section, title, content, loader, alternate, prefix=""):
        html = translate(layout, ru).replace("{{title}}", escape(title) + " · Compukters")
        html = html.replace("{{page}}", section).replace("{{shared}}", shared(prefix))
        html = html.replace("{{stylesheet}}", prefix + css).replace("{{scripts}}", loader)
        html = html.replace("{{header}}", header(ru, alternate, prefix, section))
        path.write_text(html.replace("{{content}}", content))

    for ru, filename in enumerate(("index.html", "ru.html")):
        alternate = "index.html" if ru else "ru.html"
        body = Path("letter-body.html" if ru else "letter-body-en.html").read_text()
        standalone = translate(letter, ru).replace("{{shared}}", shared())
        standalone = standalone.replace("{{header}}", header(ru, "letter-en.html" if ru else "letter.html"))
        (out / ("letter.html" if ru else "letter-en.html")).write_text(standalone.replace("{{letter_body}}", body))

        for section, template in templates.items():
            output = filename if section == "home" else section + ("-ru.html" if ru else ".html")
            other = alternate if section == "home" else section + (".html" if ru else "-ru.html")
            content = translate(template, ru).replace("{{current}}", current)
            content = content.replace("{{story}}", translate(story, ru)).replace("{{letter_body}}", body)
            content = content.replace("{{releases}}", history).replace("{{sdk}}", sdk)
            write_page(out / output, section, translate(titles[section], ru), content,
                       scripts.get(section, ""), other)
        for key, rows in groups.items():
            folder = out / "addons" / key
            folder.mkdir(parents=True, exist_ok=True)
            loader = f'<script defer src="../../{script_url}" data-addon="{key}"></script>'
            write_page(folder / filename, "addons", rows[0]["display"], detail(rows, ru),
                       loader, alternate, "../../")
