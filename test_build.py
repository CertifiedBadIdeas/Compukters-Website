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
                        for page in ("index.html", "ru.html")]

            before = urls("4.0")
            self.assertEqual(before[0], before[1])
            self.assertEqual(before, urls("4.0"))
            self.assertNotEqual(before, urls("4.1"))

    def test_letter_on_russian_homepage(self):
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
            self.assertNotIn("turtle.js", (out / "index.html").read_text())
            self.assertLess(ru.index('class="hero"'), ru.index('id="letter"'))
            self.assertLess(ru.index('id="letter"'), ru.index('class="wrap gallery"'))
            self.assertNotIn('id="letter"', (out / "index.html").read_text())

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
                self.assertIn("../../" + name + "#addons", html)
                self.assertNotIn("[[", (out / name).read_text())
            with self.assertRaises(ValueError):
                render(dict(addons=[dict(item, id="../escape")]), out)


class GuideLinksTest(unittest.TestCase):
    def test_api_and_manual_paths(self):
        from guide_site import route
        for v in ("nightly", "0.6.0"):
            root = "/Compukters-Website/docs/" + v
            self.assertEqual(route(root + "/guest-api/guest/?x=1#main", v),
                             "/Compukters/" + v + "/guest-api/guest/?x=1#main")
            self.assertEqual(route(root + "/API/", v), root + "/API/")
        self.assertIn("/blob/v0.6.0/examples/", route("../../examples/space-telemetry/README.md", "0.6.0"))
