"""Stage versioned Markdown, then link the Jekyll outputs to the independent Dokka site."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

ROOT = "/Compukters-Website"
VERSIONS = ("nightly", "0.6.0")
SOURCE = Path("build/sources")
DEST = Path("dist/docs")


def stage():
    for version in VERSIONS:
        source = Path("docs" if version == "nightly" else "build/legacy/docs")
        target = SOURCE / version
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("_tools", "guest-api", ".jekyll-cache"))
        if version == "nightly":
            for name in ("CHANGELOG.md", "_data/ide_palette.json"):
                shutil.copyfile(Path("build/core/docs") / name, target / name)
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
        return f"/Compukters/{version}" + url[len(prefix):]
    return url


def guide_digest():
    digest = hashlib.sha256()
    for path in sorted((SOURCE / "nightly").rglob("*")):
        if path.is_file() and ".jekyll-cache" not in path.parts:
            digest.update(path.as_posix().encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def compose():
    if DEST.exists():
        shutil.rmtree(DEST)
    shutil.copytree("build/rendered", DEST)
    pages = {v: {p.relative_to(DEST / v) for p in (DEST / v).rglob("*.html")} for v in VERSIONS}
    for v, paths in pages.items():
        for required in ("index.html", "WIKI/index.html", "GETTING-STARTED/index.html", "CHANGELOG/index.html"):
            if Path(required) not in paths:
                raise ValueError(f"Missing {v}/{required}")
        other = next(k for k in VERSIONS if k != v)
        for path in sorted(paths):
            file = DEST / v / path
            target = path.as_posix().removesuffix("index.html") if path in pages[other] else ""
            html = re.sub(r'((?:href|src)=")([^"]+)"', lambda m: m[1] + route(m[2], v) + '"', file.read_text())
            bar = (f'<nav class="guide-bar" aria-label="Compukters"><a href="{ROOT}/">Compukters</a>'
                   f'<a href="{ROOT}/#downloads">Downloads</a><a href="{ROOT}/#addons">Addons</a>'
                   f'<a href="/Compukters/{v}/guest-api/">Guest API</a>'
                   f'<strong>{v}</strong><a data-switch href="{ROOT}/docs/{other}/{target}">Switch to {other}</a></nav>')
            html = html.replace("<body>", "<body>" + bar, 1)
            if bar not in html:
                raise ValueError(f"Unexpected HTML layout in {file}")
            html = html.replace("</head>", f'<link rel="stylesheet" href="{ROOT}/guides.css">'
                                f'<script defer src="{ROOT}/guides.js"></script></head>', 1)
            file.write_text(html)
        print(v, len(paths), "guide pages")
    (DEST / "index.html").write_text('<!doctype html><meta charset="utf-8"><title>Compukters guides</title>'
        '<meta http-equiv="refresh" content="0;url=nightly/WIKI/"><a href="nightly/WIKI/">Open guides</a>')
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
