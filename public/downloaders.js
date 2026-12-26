"use strict";

// Only literal, shell-safe GitHub release paths can enter the generated scripts.
function validReleaseFile(file) {
  return !!file && /^compukters(?:_[a-z0-9_-]+)?$/.test(file.id) &&
    /^\d+\.\d+(?:\.\d+)?$/.test(file.version) && /^[a-f0-9]{64}$/.test(file.sha256) &&
    /^compukters-[a-zA-Z0-9._+-]+\.jar$/.test(file.name) &&
    /^https:\/\/github\.com\/CertifiedBadIdeas\/Compukters(?:-Addons)?\/releases\/download\/v\d+\.\d+\.\d+\/compukters-[a-zA-Z0-9._+-]+\.jar$/.test(file.url) &&
    file.url.endsWith("/" + file.name);
}

function downloadScript(files, extension) {
  if (!files.length || !files.every(validReleaseFile)) throw Error("Invalid release metadata");
  if (extension === "sh") {
    const commands = files.map(file => "download '" + file.name + "' '" + file.sha256 + "' '" + file.url + "'");
    return shellHeader + commands.join("\n") + '\necho "All JARs verified."\n';
  }
  if (extension !== "bat") throw Error("Unknown script format");
  const plan = files.map(({id, version, name, url, sha256, minecraft, dependencies, pinned}) => ({
    id, version, name, url, sha256, minecraft, pinned,
    dependencies: dependencies?.filter(dep => dep.type === "required")
      .map(({modId, versionRange}) => ({modId, versionRange}))
  }));
  return batchTemplate.replace("{{plan}}", () => JSON.stringify(plan, null, 2)).replaceAll("\n", "\r\n");
}

const shellHeader = `#!/bin/sh
set -eu
cd -P "$(dirname "$0")"
if command -v sha256sum >/dev/null 2>&1; then
  checksum() { sha256sum < "$1"; }
else
  checksum() { shasum -a 256 < "$1"; }
fi
temp=
cleanup() {
  if [ -n "$temp" ]; then rm -f "$temp"; fi
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
download() {
  name=$1
  expected=$2
  url=$3
  echo "$name"
  if [ -e "$name" ]; then
    actual=$(checksum "$name")
    if [ "\${actual%% *}" = "$expected" ]; then return; fi
    echo "Existing file differs: $name" >&2
    exit 1
  fi
  temp=$(mktemp "./.compukters.XXXXXXXX")
  curl --proto '=https' --proto-redir '=https' --fail --location --retry 3 --output "$temp" "$url"
  actual=$(checksum "$temp")
  if [ "\${actual%% *}" != "$expected" ]; then
    echo "SHA-256 mismatch: $name" >&2
    exit 1
  fi
  ln "$temp" "$name"
  cleanup
  temp=
}
`;
