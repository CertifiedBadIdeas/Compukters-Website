# Compukters Website

[English](https://certifiedbadideas.github.io/Compukters-Website/) · [Русский](https://certifiedbadideas.github.io/Compukters-Website/ru.html)

Build from this directory using Python 3.11+ and an authenticated GitHub CLI with read access to public releases.

    python3 -m unittest
    node --check public/site.js
    python3 build.py
    python3 -m http.server 8000 --bind 127.0.0.1 --directory dist

Open http://127.0.0.1:8000/. Pushes to main and manual main runs deploy via GitHub Pages. An hourly job checks published releases and skips deployment when index.json is unchanged. Pull requests validate the build only. No client credentials are needed.

The builder follows every GitHub Releases page. Compukters supplies core NeoForge JARs and SDK archives. Compukters-Addons supplies versioned release.json manifests. Each entry links three artifacts, with size and available GitHub digests checked at build time. Drafts and prereleases are skipped. The newest matching build is shown per integration. Details include historical versions and the exact dependency ranges declared by the mod.

Documentation lives with the source repositories. The getting started, Guest API and addon development links follow nightly documentation. Inter and Space Grotesk are bundled under the licenses in public/fonts.

## Pages

Home page translations share home.html. Each pair uses [[English|Russian]]. Add program examples and bilingual summaries in guides.py. Missing guides still get download and dependency pages. Release notes remain in the author's language. The gallery uses in-game screenshots from the Compukters documentation and development stand.

The compatibility picker uses the published Minecraft builds and the Compukters dependency intervals in each manifest. Third-party requirements are listed separately. It does not infer a complete modpack dependency graph.
