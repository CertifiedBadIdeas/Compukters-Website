# Compukters Website

[English](https://certifiedbadideas.github.io/Compukters-Website/) · [Русский](https://certifiedbadideas.github.io/Compukters-Website/ru.html)

Build from this directory using Python 3.11+ and an authenticated GitHub CLI with read access to public releases.

    python3 -m unittest
    node --check public/site.js
    python3 build.py
    python3 -m http.server 8000 --bind 127.0.0.1 --directory dist

Open http://127.0.0.1:8000/. Pushes to main and manual main runs deploy via GitHub Pages. The hourly job checks core downloads and documentation inputs before building Pages.
Addon releases update [the JSON feed](https://raw.githubusercontent.com/CertifiedBadIdeas/Compukters-Addons/catalog/addons.json)
independently. The downloads page, addon catalog and addon histories read that feed at page load, using a shared per-minute cache key.
If the request fails or validation fails, the bundled snapshot remains available. A new addon with no guide yet links
to its GitHub release until the next site build. Changes to guide text still require a website deployment. Pull requests validate the build only. No client credentials are needed.

The builder follows every GitHub Releases page. Compukters supplies core NeoForge JARs and SDK archives. Compukters-Addons supplies versioned release.json manifests. Each entry links three artifacts, with size and available GitHub digests checked at build time. Drafts and prereleases are skipped. The newest matching build is shown per integration. Details include historical versions and the exact dependency ranges declared by the mod.

Editable guides live in docs here. Compukters generates the versioned Guest API with Dokka and owns its changelog and IDE palette. Inter and Space Grotesk are bundled under the licenses in public/fonts.

## Pages

The homepage, downloads, addon catalog and developer pages share layout.html and header.html. Their content lives in home.html, downloads.html, addons.html and developers.html. Each pair uses [[English|Russian]]. Add program examples and bilingual summaries in guides.py. Missing guides still get download and dependency pages. Release notes remain in the author's language. The gallery uses in-game screenshots from the Compukters documentation and development stand.

The build picker matches Minecraft, the Compukters target line and dependency range, and entered mod versions. It offers the latest compatible addon by default and exports JSON and standalone Windows or POSIX download scripts. Scripts download production JARs from GitHub Releases and verify SHA-256. Run the BAT beside a populated mods folder and enter the Minecraft version if logs/latest.log and launcher metadata are unavailable. The universal compukters-install.bat scans mod metadata, offers compatible integrations and accepts numbered ranges and exclusions. Both Windows modes support cancellation, replacement or a ZIP backup of replaced JARs. The SH saves files beside itself. Version suggestions come from manifest bounds and known development targets. Extra required mods are listed separately. The picker only evaluates dependencies declared by the integrations.

## Reusable guide components

See [the display connection example](docs/players/peripherals.md) for a complete article. The includes in `docs/_includes/guide/` accept Markdown.

- Pass a front matter list to `{% include guide/steps.html items=page.steps %}` for numbered instructions.
- Use `{% include guide/note.html kind="result" title="Expected result" body="The lamp lights up." %}` for an outcome. Other kinds are `tip` and `warning`.
- Group alternatives in `<div class="guide-variants" role="group" aria-label="Connection method">`. Capture each example with Liquid and include `{% include guide/variant.html id="by-side" title="By side" body=example %}`. Use unique, stable IDs on the page. Search links open the matching example directly. Without JavaScript each example appears under its own heading.
- Add the group label and option titles to `guide_locale.py`. The article and code stay in the original language.

The [computer overview](docs/computer.md) also uses the following components. Define lists in page front matter so commands, labels and output stay alongside the example.

- `{% include guide/canvas.html columns=2 rows=1 mode="LOW" %}` previews a rectangular display. Use 1–8 blocks on each axis and a `DisplayMode` name.
- `{% include guide/signal.html %}` illustrates the single run of the [redstone example](docs/players/redstone.md). Both interactive examples stay hidden without JavaScript, so explain the outcome in the article as well.
- Use `guide/link.html` with `mode="radio"` or `mode="cable"` for two computers. To show a message from B to A, supply `mode="send"`, `payload` and an optional `reply`. Describe the diagram in `caption`.
- `{% include guide/bindings.html devices=page.devices %}` lists each `block`, its binding `name` and its `action`. The [addon example](docs/players/addons/index.md) also uses `guide/project.html` to generate both files from the same device list. Use Kotlin identifiers for names in generated examples.
- `{% include guide/terminal.html lines=page.session %}` renders a list of `command` strings with optional `output` fields. Use YAML `|-` for multiline output. Each copy button takes only its command.
- `{% include guide/tree.html items=page.files %}` renders entries with a `name`, optional Markdown `note` and nested `children`. Use `open: true` to expand a folder initially. Files always show their notes alongside their names.
- `{% include guide/keys.html chord="Ctrl+F9" %}` works in paragraphs and table cells.
- `{% include guide/flow.html items=page.deployment %}` shows ordered stages with `title`, Markdown `body` and an `icon`. Use up to three stages per diagram. Icons shared with the file tree include `file`, `folder`, `program`, `terminal`, `computer`, `service` and `message`.

Programming guides use four more includes. Capture fenced Kotlin blocks with Liquid so Rouge can highlight them.

- `guide/compare.html` accepts `left` and `right` captures, with optional `left_title` and `right_title`. See [Guest Kotlin](docs/developers/kotlin-support.md).
- `guide/example.html` accepts a `source` capture, expected `output` and optional `input`. Use a YAML literal scalar for multiline output. These are authored examples. The site does not run Guest code.
- `guide/function.html` takes a `signature`, optional `params` list of `name` and `body` pairs, a `returns` description and optional `failure`. See [random numbers](docs/developers/stdlib/random.md).
- `guide/schedule.html` takes `lanes` and `steps`. Each step has one entry in `states` per lane plus a Markdown `note`. Keep at most one task running per computer. See [the task walkthrough](docs/developers/kotlin/tasks.md).

## Building the guides

The catalog build above runs without Jekyll. For a full preview, stage the current Compukters checkout and the release docs from the 0.7.0 tag alongside this website as follows. Use a clean build directory.

    mkdir -p build/core build/stable
    git -C ../Compukters archive dev docs/CHANGELOG.md docs/_data/ide_palette.json | tar -x -C build/core
    git -C ../Compukters archive v0.7.0 docs | tar -x -C build/stable
    python3 guide_site.py stage
    for v in nightly 0.7.0; do
      jekyll build --source build/sources/$v --destination build/rendered/$v
    done
    python3 guide_site.py compose

Serve dist at /Compukters-Website/ for the project-relative guide URLs. CI uses the GitHub Pages Jekyll image. The version selector retains the current topic when both editions contain it. New guides should have stable permalinks. The unversioned core documentation URLs still point to the original release or nightly topic.

Guide sources were imported from [Compukters](https://github.com/CertifiedBadIdeas/Compukters/tree/c0af7f5377d62f9575dff1799040a8e7a4f5b271/docs). See [license](docs/LICENSE.txt) and [media credits](https://github.com/CertifiedBadIdeas/Compukters/blob/dev/MEDIA-LICENSES.md).
