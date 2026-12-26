"""Stage versioned Markdown, then link the Jekyll outputs to the independent Dokka site."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

from pages import ROOT, STABLE, asset_url, header, shared
from guide_locale import russian_navigation
from guide_search import search_entries

VERSIONS = (STABLE, "nightly")
MANUALS = {STABLE: Path("build/stable/docs"), "nightly": Path("docs")}
SOURCE = Path("build/sources")
DEST = Path("dist/docs")


def stage_release_guides(target):
    """Overlay shared articles, then the release-specific commands and SDK examples."""
    source = Path("docs")
    for folder in ("players", "developers", "handbook"):
        shutil.copytree(source / folder, target / folder, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("networks-replies.md", "api-requests.md"))
    shutil.copytree(source / "_release" / STABLE, target, dirs_exist_ok=True)

    # Result was added after 0.7.0.
    text = target / "developers/stdlib/core-text.md"
    guide = text.read_text()
    text.write_text(guide[:guide.index("### Result and runCatching")] + guide[guide.index("### Iteration helpers"):])


def stage():
    for version in VERSIONS:
        source = MANUALS[version]
        target = SOURCE / version
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("_tools", "guest-api", ".jekyll-cache"))
        if version == "nightly":
            for name in ("CHANGELOG.md", "_data/ide_palette.json"):
                shutil.copyfile(Path("build/core/docs") / name, target / name)
        # Both editions use the same topic map, landing pages and UI.
        for folder in ("_layouts", "_includes", "assets/css", "assets/js"):
            shutil.copytree(Path("docs") / folder, target / folder, dirs_exist_ok=True)
        for name in ("_data/navigation.yml", "wiki.md", "index.md", "players/index.md",
                     "players/getting-started.md", "developers/index.md", "developers/api.md",
                     "contributors/index.md", "computer.md", "networks.md"):
            shutil.copyfile(Path("docs") / name, target / name)
        if version == "0.7.0":
            stage_release_guides(target)
        config = target / "_config.yml"
        text, replacements = re.subn("^baseurl:.*$", f"baseurl: {ROOT}/docs/{version}", config.read_text(), flags=re.M)
        if replacements != 1:
            raise ValueError(f"Missing base URL in {source}")
        config.write_text(text)


def route(url, version):
    repo = "https://github.com/CertifiedBadIdeas/Compukters"
    ref = "dev" if version == "nightly" else "v" + version
    if url.startswith("../../examples/"):
        return f"{repo}/blob/{ref}/" + url[6:]
    if version != "nightly":
        for kind in ("blob", "tree"):
            url = url.replace(f"{repo}/{kind}/dev/", f"{repo}/{kind}/{ref}/")
    prefix = f"{ROOT}/docs/{version}"
    if url.startswith(prefix + "/guest-api/"):
        # The core Pages job has no Dokka publication for 0.7.0.
        return "/Compukters/nightly" + url[len(prefix):]
    return url


def guide_digest():
    digest = hashlib.sha256()
    for path in sorted((SOURCE / "nightly").rglob("*")):
        if path.is_file() and ".jekyll-cache" not in path.parts:
            digest.update(path.as_posix().encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def editions(version, path, pages, base, ru):
    links = ["Версия" if ru else "Version"]
    for other in VERSIONS:
        if version == other:
            links.append(f'<strong aria-current="true">{other}</strong>')
            continue
        target = path.as_posix().removesuffix("index.html") if path in pages[other] else "WIKI/"
        links.append(f'<a data-switch href="{base}{other}/{target}">{other}</a>')
    return '<div class="editions">' + " ".join(links) + '</div>'


def compose():
    if DEST.exists():
        shutil.rmtree(DEST)
    for version in VERSIONS:
        shutil.copytree(Path("build/rendered") / version, DEST / version)
    pages = {v: {p.relative_to(DEST / v) for p in (DEST / v).rglob("*.html")} for v in VERSIONS}
    guides_css = asset_url("guides.css")
    guides_js = asset_url("guides.js")
    moved = json.loads(Path("docs/_data/article_links.json").read_text())
    for v, paths in pages.items():
        prefix = f"{ROOT}/docs/{v}"
        bookmarks = {}
        for old, new in moved.items():
            if Path(new.strip("/"), "index.html") in paths:
                parent, anchor = old.split("#")
                bookmarks.setdefault(parent, {})[anchor] = new
        indexes = {"": [], "ru/": []}
        assets = {}
        for name in ("assets/css/style.css", "assets/js/navigation.js"):
            digest = hashlib.sha256((DEST / v / name).read_bytes()).hexdigest()[:16]
            url = f"{ROOT}/docs/{v}/{name}"
            assets[url] = f"{url}?v={digest}"
        for required in ("index.html", "WIKI/index.html", "GETTING-STARTED/index.html", "CHANGELOG/index.html"):
            if Path(required) not in paths:
                raise ValueError(f"Missing {v}/{required}")
        for path in sorted(paths):
            source = (DEST / v / path).read_text()
            html = re.sub(r'((?:href|src)=")([^"]+)"', lambda m: m[1] + route(m[2], v) + '"', source)
            current = "/" + path.as_posix().removesuffix("index.html")

            def article_link(match):
                parent = match[1] or current
                target = bookmarks.get(parent, {}).get(match[2])
                return f'href="{prefix}{target}"' if target else match[0]

            html = re.sub(rf'href="(?:{re.escape(prefix)}([^"#]*))?#([^"]+)"', article_link, html)
            for url, versioned in assets.items():
                html = html.replace(f'"{url}"', f'"{versioned}"')
            if '<div class="editions"></div>' not in html:
                raise ValueError(f"Unexpected HTML layout in {v}/{path}")
            if v == STABLE:
                html = re.sub(r'(<a href="/Compukters/nightly/guest-api/[^"]*">[^<]+)(</a>)',
                              r'\1 · nightly\2', html)
            for ru in (False, True):
                locale = "ru/" if ru else ""
                base = f"{ROOT}/docs/{locale}"
                alternate = f"{ROOT}/docs/" + ("" if ru else "ru/") + v + "/" + path.as_posix().removesuffix("index.html")
                landing = path.parent.name == "WIKI"
                page = russian_navigation(html, v, landing or path.parts[0] == "TUTORIALS") if ru else html
                page = page.replace('<div class="editions"></div>', editions(v, path, pages, base, ru))
                section = "docs"
                if path.parts[0] == "TUTORIALS":
                    section = "tutorials"
                elif 'data-area="project"' in page:
                    section = "developers"
                page = page.replace('<header class="site-header">', header(ru, alternate, ROOT + "/", section) + '<header class="site-header">', 1)
                page = page.replace("</head>", shared(ROOT + "/") +
                                    f'<link rel="stylesheet" href="{ROOT}/{guides_css}">'
                                    f'<script defer src="{ROOT}/{guides_js}"></script></head>', 1)
                indexes[locale].extend(search_entries(page, base + v + "/" + path.as_posix().removesuffix("index.html")))
                label = "Открыть перенесённую статью" if ru else "Open the relocated article"
                notices = "".join(
                    f'<a class="moved-guide" id="{anchor}" href="{base}{v}{target}">{label} →</a>'
                    for anchor, target in bookmarks.get(current, {}).items() if f'id="{anchor}"' not in page
                )
                if notices:
                    page = page.replace("<h1 ", notices + "<h1 ", 1)
                file = DEST / locale / v / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(page)
        for locale, entries in indexes.items():
            directory = DEST / locale / v
            payload = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
            digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
            (directory / "search.json").write_text(payload)
            for path in paths:
                file = directory / path
                file.write_text(file.read_text().replace(
                    '<div class="editions">',
                    f'<div class="editions" data-search="{ROOT}/docs/{locale}{v}/search.json?v={digest}">', 1))
        print(v, len(paths), "guide pages per language")
    (DEST / "index.html").write_text('<!doctype html><meta charset="utf-8"><title>Compukters guides</title>'
        f'<meta http-equiv="refresh" content="0;url={STABLE}/WIKI/"><a href="{STABLE}/WIKI/">Open guides</a>')
    # Include the imported changelog and palette in the scheduled deployment comparison.
    index = Path("dist/index.json")
    data = json.loads(index.read_text())
    data["guides"] = guide_digest()
    index.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["stage", "compose"])
    if parser.parse_args().step == "stage":
        stage()
    else:
        compose()
