import copy
import unittest

from build import supported, ADDONS, CORE, published, catalog, core_catalog


def asset(repo, tag, name):
    return dict(name=name, size=1, digest="sha256:abc",
                browser_download_url=f"https://github.com/{repo}/releases/download/{tag}/{name}")


def release(tag, assets):
    return dict(tag_name=tag, draft=False, prerelease=False, assets=assets)


class CatalogTest(unittest.TestCase):
    def test_core_does_not_import_addons(self):
        names = ["compukters-1.21.1-neoforge-0.7.0.jar",
                 "compukters-create-1.21.1-neoforge-0.7-3.2.jar",
                 "compukters-addon-development-0.7.0.zip"]
        row = release("v0.7.0", [asset(CORE, "v0.7.0", name) for name in names])
        result, = core_catalog([row])
        self.assertEqual(list(result["builds"]), ["1.21.1"])
        self.assertTrue(result["sdk"].endswith(".zip"))
        self.assertEqual(catalog([]), [])

    def test_addon_only_change_skips_pages(self):
        from build import needs_pages
        snapshot = dict(core=[{"version": "0.7.0"}], guides="abc", addons=[{"version": "4.0"}])
        self.assertFalse(needs_pages(snapshot, snapshot["core"], "abc"))
        self.assertTrue(needs_pages(snapshot, snapshot["core"], "changed"))
        self.assertTrue(needs_pages(snapshot, [{"version": "0.8.0"}], "abc"))

    def test_core_range(self):
        for version in ("0.7.0", "0.7.10"):
            self.assertTrue(supported(version, "[0.7.0,0.8.0)"))
            self.assertTrue(supported(version, "[0.7.0-SNAPSHOT,)"))
        for version in ("0.6.9", "0.8.0"):
            self.assertFalse(supported(version, "[0.7.0,0.8.0)"))
        self.assertFalse(supported("0.7.0", "(0.7.0,)"))
        self.assertTrue(supported("0.7.0", "[0.7.0]"))

    def test_history(self):
        def group(n):
            tag = f"v2026.12.{n}"
            files = {k: dict(name=k, bytes=1, sha256="abc") for k in ("production", "development", "guest")}
            mod = dict(id="create", version=f"3.{n}", files=files)
            manifest = dict(schema=1, tag=tag, addons=[mod], minecraft="1.21.1", compukters="0.7.0", sdk="9.0")
            return release(tag, [manifest] + [asset(ADDONS, tag, k) for k in files])

        first, second = group(2), group(10)
        for row in (first, second):
            row["assets"][0]["name"] = "release.json"
        pages = [[dict(first, draft=True), first], [second, dict(second, prerelease=True)]]
        self.assertEqual([a["version"] for a in catalog(published(pages), copy.deepcopy)], ["3.10", "3.2"])
        with self.assertRaises(ValueError):
            catalog([first, first], copy.deepcopy)
        first["assets"][1]["digest"] = "sha256:wrong"
        with self.assertRaises(ValueError):
            catalog([first], copy.deepcopy)


class WebsiteTest(unittest.TestCase):
    def test_catalog_url_changes_on_new_release(self):
        import re
        import tempfile
        from pathlib import Path
        from pages import render

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)

            def urls(version):
                item = dict(id="propulsion", name="Propulsion", version=version, minecraft="1.21.1",
                            tag="v2026.12.2", dependencies=[], notes="", url="https://github.com/",
                            files={k: dict(url="https://github.com/", sha256="abc")
                                   for k in ("production", "development", "guest")})
                render(dict(core=[dict(version="0.7.0")], addons=[item]), out)
                return [re.search(r'data-catalog="(index.json[?]v=[0-9a-f]+)"', (out / page).read_text())[1]
                        for page in ("downloads.html", "downloads-ru.html", "addons.html", "addons-ru.html")]

            before = urls("4.0")
            self.assertEqual(len(set(before)), 1)
            self.assertEqual(before, urls("4.0"))
            self.assertNotEqual(before, urls("4.1"))

    def test_letters_on_both_homepages(self):
        import tempfile
        from pathlib import Path
        from pages import render

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            render(dict(addons=[]), out)
            ru = (out / "ru.html").read_text()
            body = Path("letter-body.html").read_text()
            self.assertIn(body, (out / "letter.html").read_text())
            self.assertIn(body, ru)
            self.assertRegex(ru, r'src="quarry\.svg\?v=[0-9a-f]{16}"')
            self.assertRegex(ru, r'src="turtle\.js\?v=[0-9a-f]{16}"')
            en = (out / "index.html").read_text()
            english = Path("letter-body-en.html").read_text()
            self.assertIn(english, en)
            self.assertIn(english, (out / "letter-en.html").read_text())
            self.assertIn("turtle.js", en)
            self.assertIn('href="letter-en.html"', en)
            self.assertNotIn(body, en)
            self.assertLess(ru.index('class="hero"'), ru.index('id="letter"'))
            self.assertLess(ru.index('id="letter"'), ru.index('class="wrap gallery"'))
            error = (out / "404.html").read_text()
            self.assertIn('/Compukters-Website/docs/ru/0.7.0/WIKI/', error)
            self.assertNotIn("{{", error)
            self.assertNotIn('http-equiv="refresh"', error)

    def test_stylesheet_urls_track_content(self):
        import hashlib
        import tempfile
        from pathlib import Path
        from pages import render

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            render(dict(addons=[]), out)
            for page, css in (("ru", "style"), ("index", "style"), ("letter", "letter")):
                digest = hashlib.sha256(Path(f"public/{css}.css").read_bytes()).hexdigest()[:16]
                self.assertIn(f'href="{css}.css?v={digest}"', (out / f"{page}.html").read_text())

    def test_locales_and_escape(self):
        from pages import render
        from pathlib import Path
        import tempfile
        item = dict(tag="v2026.12.1", id="custom", name="<title>", version="1.0", minecraft="1.21.1",
                    dependencies=[], notes="<script>alert(1)</script>", url="https://github.com/",
                    files={k: dict(url="https://github.com/", sha256="abc")
                           for k in ("production", "development", "guest")})
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            render(dict(addons=[item]), out)
            for name in ("ru.html", "index.html"):
                html = (out / "addons/custom" / name).read_text()
                self.assertNotIn("{{catalog_script}}", html)
                self.assertIn('data-addon="custom"', html)
                self.assertIn('id="versions"', html)
                self.assertIn("&lt;script&gt;", html)
                self.assertRegex(html, r'href="\.\./\.\./style\.css\?v=[0-9a-f]{16}"')
                suffix = "-ru.html" if name == "ru.html" else ".html"
                self.assertIn("../../addons" + suffix, html)
                self.assertIn('id="builder"', (out / ("downloads" + suffix)).read_text())
                self.assertIn('id="list"', (out / ("addons" + suffix)).read_text())
                homepage = (out / name).read_text()
                self.assertNotIn("[[", homepage)
                self.assertNotIn('id="builder"', homepage)
                self.assertNotIn('id="list"', homepage)
                for section in ("downloads", "addons", "developers"):
                    self.assertIn(f'href="{section}{suffix}"', homepage)
                docs = "docs/ru/" if name == "ru.html" else "docs/"
                self.assertIn(f'href="{docs}0.7.0/WIKI/"', homepage)
                self.assertIn(f'href="../../{docs}nightly/TUTORIALS/"', html)
            with self.assertRaises(ValueError):
                render(dict(addons=[dict(item, id="../escape")]), out)


class GuideLinksTest(unittest.TestCase):
    def test_api_and_manual_paths(self):
        from guide_site import route
        for v in ("nightly", "0.7.0"):
            root = "/Compukters-Website/docs/" + v
            self.assertEqual(route(root + "/guest-api/guest/?x=1#main", v),
                             "/Compukters/nightly/guest-api/guest/?x=1#main")
            self.assertEqual(route(root + "/API/", v), root + "/API/")
        self.assertIn("/blob/v0.7.0/examples/", route("../../examples/space-telemetry/README.md", "0.7.0"))


class GuideSearchTest(unittest.TestCase):
    def test_shortcut_is_searchable_as_one_chord(self):
        from guide_search import plain
        self.assertEqual(plain('<span class="guide-keys"><kbd>Ctrl</kbd>+<kbd>F9</kbd></span>'), "Ctrl+F9")

    def test_terminal_localizes_only_the_heading(self):
        from guide_locale import russian_navigation
        html = """<article class="content">
            <div class="terminal-bar"><span>Terminal</span></div>
            <div class="terminal-prompt"><code>echo Terminal</code></div>
            <samp>Terminal</samp></article>"""
        page = russian_navigation(html, "0.7.0", False)
        self.assertIn("<span>Терминал</span>", page)
        self.assertIn("<code>echo Terminal</code>", page)
        self.assertIn("<samp>Terminal</samp>", page)


    def test_variant_search_links_to_translated_option_and_keeps_code(self):
        from guide_locale import russian_navigation
        from guide_search import search_entries
        html = """<title>Display</title><article class="content">
            <div class="guide-variants" role="group" aria-label="Connection method">
            <section class="guide-variant"><h3 id="by-side">By side</h3>
            <pre><code>TextDisplay.at(Side.top)</code></pre></section></div></article>"""
        page = russian_navigation(html, "nightly", False)
        self.assertIn('aria-label="Способ подключения"', page)
        _, example = search_entries(page, "/PERIPHERALS/")
        self.assertEqual(example["heading"], "По стороне")
        self.assertEqual(example["url"], "/PERIPHERALS/#by-side")
        self.assertEqual(example["text"], "TextDisplay.at(Side.top)")


    def test_sections_keep_localized_label_and_code_without_navigation(self):
        from guide_search import search_entries
        page = """<title>Getting started · Compukters</title>
            <a class="sidebar-link" href="/start/" aria-current="page">Начало работы</a>
            <article lang="en" class="content">
            <nav class="breadcrumbs">Wiki</nav><h1>Getting started</h1>
            <h2 id="setup">Install <code>SDK</code></h2>
            <pre><code><span>foo</span><span>.</span>bar() &lt; 3</code></pre>
            <h3 id="next">Next steps</h3>Done</article><footer>Footer</footer>"""
        root, setup, next_step = search_entries(page, "/ru/nightly/start/")
        self.assertEqual(root["text"], "Getting started")
        self.assertEqual(setup["title"], "Начало работы")
        self.assertEqual(setup["original"], "Getting started")
        self.assertEqual(setup["heading"], "Install SDK")
        self.assertEqual(setup["url"], "/ru/nightly/start/#setup")
        self.assertEqual(setup["text"], "foo.bar() < 3")
        self.assertEqual(next_step["text"], "Done")


class DeveloperGuideTest(unittest.TestCase):
    def test_lab_labels_keep_kotlin_constants_and_program_text(self):
        from guide_locale import russian_navigation
        html = """<article class="content">
            <label><span class="guide-label">Resolution</span>
            <select><option value="64">NORMAL</option></select></label>
            <button><span class="guide-label">Restart</span></button>
            <code>println("Restart")</code></article>"""
        page = russian_navigation(html, "nightly", False)
        self.assertIn(">Разрешение</span>", page)
        self.assertIn('value="64">NORMAL</option>', page)
        self.assertIn(">Запустить заново</span>", page)
        self.assertIn('println("Restart")', page)


    def test_device_controls_preserve_binding_names(self):
        from guide_locale import russian_navigation
        html = """<article class="content">
            <section class="guide-variant">
            <h3 id="battery">Battery</h3>
            <span class="guide-label" role="columnheader">Binding name</span>
            <code>Battery</code></section></article>"""
        page = russian_navigation(html, "0.7.0", False)
        self.assertIn('id="battery">Аккумулятор</h3>', page)
        self.assertIn('role="columnheader">Имя привязки</span>', page)
        self.assertIn('<code>Battery</code>', page)

    def test_network_guides_follow_the_selected_version(self):
        from pathlib import Path
        docs = Path(__file__).parent / "docs"
        for root, service in [(docs, "netd"), (docs / "_release/0.7.0", "netd0")]:
            handbook = root / "handbook"
            commands = (handbook / "networks-service.md").read_text().splitlines()
            self.assertIn(f"  - command: service restart {service}", commands)
            messages = (handbook / "networks-messages.md").read_text()
            self.assertEqual("/NETWORKS/replies/" in messages, root == docs)


    def test_schedule_labels_do_not_translate_program_output(self):
        from guide_locale import russian_navigation
        html = """<article class="content">
            <span class="guide-label" data-state="Ready">Ready</span>
            <span class="guide-label">Expected output</span><samp>Ready</samp>
            <code>println("Ready")</code></article>"""
        page = russian_navigation(html, "0.7.0", False)
        self.assertIn('data-state="Ready">Готова', page)
        self.assertIn('Ожидаемый вывод</span><samp>Ready</samp>', page)
        self.assertIn('println("Ready")', page)


    def test_handbook_pages_have_direct_navigation(self):
        from pathlib import Path
        import re

        navigation = Path("docs/_data/navigation.yml").read_text()
        urls = re.findall(r"^\s*url: (.+)$", navigation, re.M)
        self.assertFalse(any("#" in url for url in urls))
        for path in Path("docs/handbook").glob("*.md"):
            with self.subTest(page=path):
                article = path.read_text()
                url = re.search(r"^permalink: (.*)$", article, re.M)[1]
                self.assertEqual(urls.count(url), 1)
                self.assertEqual(article.count("\n# "), 1)
                self.assertEqual(article.count("```") % 2, 0)
                self.assertNotIn("|\n\n| ---", article)

    def test_release_examples_and_versioned_reference(self):
        from guide_site import stage_release_guides
        from pathlib import Path
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as output:
            target = Path(output)
            folder = target / "developers"
            stage_release_guides(target)
            articles = target / "handbook"
            self.assertIn('version "0.9.0"', (articles / "sdk-plugin.md").read_text())
            self.assertNotIn("Messages.request", (articles / "networks-messages.md").read_text())
            self.assertFalse((articles / "networks-replies.md").exists())
            self.assertFalse((articles / "api-requests.md").exists())
            self.assertNotIn("### Result and runCatching", (folder / "stdlib/core-text.md").read_text())
            self.assertNotIn("### Confirmed LAN commands", (folder / "guest-platform-support.md").read_text())
            for path in (folder / "stdlib").glob("*.md"):
                with self.subTest(topic=path.stem):
                    example, reference = path.read_text().split("## Library reference")
                    self.assertIn("fun main()", example)
                    self.assertIn("guide/example.html", example)
                    self.assertIn("guide/function.html", example)
                    self.assertIn("##", reference)
            for path in folder.rglob("*.md"):
                with self.subTest(guide=path):
                    self.assertNotRegex(path.read_text(), r"\*\*Evidence:|VmConformance|src/test/|LoweringTest")


class AddonSnippetTest(unittest.TestCase):
    def test_examples_keep_original_text_and_escape_markup(self):
        from html import unescape
        import re
        from guides import GUIDES
        from pages import snippet

        for key, (_, _, _, package, program) in GUIDES.items():
            with self.subTest(addon=key):
                kotlin = f"import {package}\n\nfun main() {{\n    {program}\n}}"
                toml = f'addons = ["{key}"]'
                for lang, source, token in (("kotlin", kotlin, "function"), ("toml", toml, "property")):
                    block = snippet(lang, source)
                    self.assertIn(f'class="syntax-{token}"', block)
                    self.assertEqual(unescape(re.sub("<[^>]+>", "", block)), source)
        self.assertIn("&lt;tag&gt;", snippet("kotlin", 'println("<tag>")'))
