# Compukters Website

[English](https://certifiedbadideas.github.io/Compukters-Website/) · [Русский](https://certifiedbadideas.github.io/Compukters-Website/ru.html)

Build from this directory using Python 3.11+ and an authenticated GitHub CLI with read access to public releases.

    python3 -m unittest
    node --check public/site.js
    python3 build.py
    python3 -m http.server 8000 --bind 127.0.0.1 --directory dist

Open http://127.0.0.1:8000/. Pushes to main and manual main runs deploy via GitHub Pages. The hourly job checks core downloads and documentation inputs before building Pages.
Addon releases update [the JSON feed](https://raw.githubusercontent.com/CertifiedBadIdeas/Compukters-Addons/catalog/addons.json)
independently. The homepage and addon histories read that feed at page load, using a shared per-minute cache key.
If the request fails or validation fails, the bundled snapshot remains available. A new addon with no guide yet links
to its GitHub release until the next site build. Changes to guide text still require a website deployment. Pull requests validate the build only. No client credentials are needed.

The builder follows every GitHub Releases page. Compukters supplies core NeoForge JARs and SDK archives. Compukters-Addons supplies versioned release.json manifests. Each entry links three artifacts, with size and available GitHub digests checked at build time. Drafts and prereleases are skipped. The newest matching build is shown per integration. Details include historical versions and the exact dependency ranges declared by the mod.

Editable guides live in docs here. Compukters generates the versioned Guest API with Dokka and owns its changelog and IDE palette. Inter and Space Grotesk are bundled under the licenses in public/fonts.

## Pages

Home page translations share home.html. Each pair uses [[English|Russian]]. Add program examples and bilingual summaries in guides.py. Missing guides still get download and dependency pages. Release notes remain in the author's language. The gallery uses in-game screenshots from the Compukters documentation and development stand.

The compatibility picker uses the published Minecraft builds and the Compukters dependency intervals in each manifest. Third-party requirements are listed separately. It does not infer a complete modpack dependency graph.

## Building the guides

The catalog build above runs without Jekyll. For a full preview, stage the current Compukters checkout and the historical docs from the 0.6.0 tag alongside this website as follows. Use a clean build directory.

    mkdir -p build/core build/legacy
    git -C ../Compukters archive dev docs/CHANGELOG.md docs/_data/ide_palette.json | tar -x -C build/core
    git -C ../Compukters archive v0.6.0 docs | tar -x -C build/legacy
    python3 guide_site.py stage
    for v in nightly 0.6.0; do
      jekyll build --source build/sources/$v --destination build/rendered/$v
    done
    python3 guide_site.py compose

Serve dist at /Compukters-Website/ for the project-relative guide URLs. CI uses the GitHub Pages Jekyll image. The version selector retains the current topic when both editions contain it. New guides should have stable permalinks. The unversioned core documentation URLs still point to the original release or nightly topic.

Guide sources were imported from [Compukters](https://github.com/CertifiedBadIdeas/Compukters/tree/c0af7f5377d62f9575dff1799040a8e7a4f5b271/docs). See [license](docs/LICENSE.txt) and [media credits](https://github.com/CertifiedBadIdeas/Compukters/blob/dev/MEDIA-LICENSES.md).
