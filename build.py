"""Build the static site from public GitHub release assets, including older pages."""
import json
from pages import render
import re
import shutil
import sys
import subprocess
from pathlib import Path

CORE = "CertifiedBadIdeas/Compukters"
ADDONS = CORE + "-Addons"


def api(*args):
    return json.loads(subprocess.check_output(["gh", "api", *args]))


def published(pages):
    for page in pages:
        for release in page:
            if not release["draft"] and not release["prerelease"]:
                yield release


def releases(repo):
    return published(api("--paginate", "--slurp", f"repos/{repo}/releases?per_page=100"))


def link(repo, tag, asset):
    url = asset["browser_download_url"]
    if not url.startswith(f"https://github.com/{repo}/releases/download/{tag}/"):
        raise ValueError(f"Unexpected download host or tag for {asset['name']}")
    return url


def core_catalog(rows):
    results = []
    for row in rows:
        tag = row["tag_name"]
        if not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
            continue
        version = tag[1:]
        builds = {}
        jars = {}
        sdk = None
        for asset in row["assets"]:
            name = asset["name"]
            match = re.fullmatch(r"compukters-(\d+\.\d+\.\d+)-neoforge-" + re.escape(version) + r"\.jar", name)
            if match:
                builds[match[1]] = link(CORE, tag, asset)
                jars[match[1]] = dict(name=name, bytes=asset["size"], url=builds[match[1]],
                                      sha256=(asset.get("digest") or "").removeprefix("sha256:"))
            if name == f"compukters-addon-development-{version}.zip":
                sdk = link(CORE, tag, asset)
        if builds:
            results.append(dict(version=version, builds=builds, jars=jars, sdk=sdk,
                                url=f"https://github.com/{CORE}/releases/tag/{tag}"))
    return sorted(results, key=lambda x: list(map(int, x["version"].split("."))), reverse=True)


def manifest(asset):
    return api("-H", "Accept: application/octet-stream",
               f"repos/{ADDONS}/releases/assets/{int(asset['id'])}")


def supported(version, requirement):
    """Match stable Minecraft mod versions against the intervals used by our addons."""
    value = tuple(map(int, version.split(".")))
    if requirement == f"[{version}]":
        return True
    lower, comma, upper = requirement[1:-1].partition(",")
    if not comma or requirement[0] not in "[(" or requirement[-1] not in "])":
        return False
    for bound, left in ((lower, True), (upper, False)):
        if not bound:
            continue
        if not re.fullmatch(r"\d+\.\d+\.\d+(-SNAPSHOT)?", bound):
            return False
        limit = tuple(map(int, bound.split("-")[0].split(".")))
        delta = (value > limit) - (value < limit)
        if not delta and bound.endswith("-SNAPSHOT"):
            delta = 1
        if left and (delta < 0 or (not delta and requirement[0] == "(")):
            return False
        if not left and (delta > 0 or (not delta and requirement[-1] == ")")):
            return False
    return True


def catalog(rows, load=manifest):
    results = []
    seen = set()
    for row in rows:
        tag = row["tag_name"]
        if not re.fullmatch(r"v\d{4}\.(0[1-9]|1[0-2])\.[1-9]\d*", tag):
            continue
        assets = {asset["name"]: asset for asset in row["assets"]}
        data = load(assets["release.json"])
        if data["schema"] != 1 or data["tag"] != tag or not data["addons"]:
            raise ValueError(f"Invalid manifest for {tag}")
        for addon in data["addons"]:
            identity = (addon["id"], addon["version"])
            if identity in seen:
                raise ValueError(f"Repeated addon version {identity}")
            seen.add(identity)
            for kind in ("production", "development", "guest"):
                file = addon["files"][kind]
                asset = assets[file["name"]]
                if (asset["size"] != file["bytes"] or
                        (asset.get("digest") and asset["digest"] != "sha256:" + file["sha256"])):
                    raise ValueError(f"Corrupt asset {file['name']}")
                file["url"] = link(ADDONS, tag, asset)
            results.append(dict(addon, tag=tag, minecraft=data["minecraft"],
                                core=data["compukters"], sdk=data["sdk"],
                                url=f"https://github.com/{ADDONS}/releases/tag/{tag}"))
    return sorted(results, key=lambda x: list(map(int, x["tag"][1:].split("."))), reverse=True)


def needs_pages(snapshot, core, guides):
    return snapshot.get("core") != core or snapshot.get("guides") != guides


if __name__ == "__main__":
    core = core_catalog(releases(CORE))
    if sys.argv[1:] == ["--check-pages"]:
        from guide_site import guide_digest
        print("true" if needs_pages(json.load(sys.stdin), core, guide_digest()) else "false")
        sys.exit()
    data = dict(core=core, addons=catalog(releases(ADDONS)))
    if not data["core"]:
        raise ValueError("No core downloads found")
    for addon in data["addons"]:
        requirement, = [d["versionRange"] for d in addon["dependencies"] if d["modId"] == "compukters"]
        addon["compatible"] = [c["version"] for c in data["core"]
                               if addon["minecraft"] in c["builds"] and supported(c["version"], requirement)]
    shutil.copytree("public", "dist", dirs_exist_ok=True)
    render(data, Path("dist"))
    Path("dist/index.json").write_text(json.dumps(data, indent=2) + "\n")
    print(len(data["core"]), "core releases,", len(data["addons"]), "addon versions")
