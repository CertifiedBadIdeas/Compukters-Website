# Compukters Website

Build from this directory using Python 3.11+ and an authenticated GitHub CLI with read access to public releases.

    python3 -m unittest
    node --check public/site.js
    python3 build.py
    python3 -m http.server 8000 --bind 127.0.0.1 --directory dist

Open http://127.0.0.1:8000/. The workflow produces a preview artifact only. Rebuild to refresh the catalog after a release. No client credentials are needed.

The builder follows every GitHub Releases page. Compukters supplies core NeoForge JARs and SDK archives. Compukters-Addons supplies versioned release.json manifests. Each entry links three artifacts, with size and available GitHub digests checked at build time. Drafts and prereleases are skipped. The newest matching build is shown per integration. Details include historical versions and the exact dependency ranges declared by the mod.

Documentation lives with the source repositories. The getting started, Guest API and addon development links follow nightly documentation. Inter and Space Grotesk are bundled under the licenses in public/fonts.
