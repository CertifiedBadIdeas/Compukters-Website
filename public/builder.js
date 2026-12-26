"use strict";

// The key is the loader ID of the mod that enables this integration.
const integrations = {
  create: "create", connected: "create_connected", aeronautics: "simulated",
  sable: "sable", createaddition: "createaddition", propulsion: "createpropulsion",
  cosmonautics: "rocketnautics", orbitalis: "orbitalis"
};

function compareVersions(a, b) {
  const pattern = /^(\d+(?:\.\d+)*)(-SNAPSHOT)?(?:-mc\d+(?:\.\d+)*)?$/;
  const left = pattern.exec(a), right = pattern.exec(b);
  if (!left || !right) return NaN;
  const x = left[1].split(".").map(Number), y = right[1].split(".").map(Number);
  for (let i = 0; i < Math.max(x.length, y.length); i++) {
    const delta = (x[i] ?? 0) - (y[i] ?? 0);
    if (delta) return delta;
  }
  return Number(Boolean(right[2])) - Number(Boolean(left[2]));
}

function matchesVersion(version, range, minecraft) {
  const suffix = version.match(/-mc(.+)$/);
  if (suffix && suffix[1] !== minecraft) return false;
  if (range === "[" + version + "]") return true;
  if (!"[(".includes(range[0]) || !"])".includes(range.at(-1))) return false;
  const bounds = range.slice(1, -1).split(",").map(value => value.trim());
  if (bounds.length === 1) {
    return range.startsWith("[") && range.endsWith("]") && compareVersions(version, bounds[0]) === 0;
  }
  if (bounds.length !== 2) return false;
  const [lower, upper] = bounds;
  const low = compareVersions(version, lower), high = compareVersions(version, upper);
  return (!lower || low > 0 || (low === 0 && range.startsWith("["))) &&
    (!upper || high < 0 || (high === 0 && range.endsWith("]")));
}

function compatibleRows(rows, core, minecraft) {
  const line = core.split(".").slice(0, 2).join(".");
  return rows.filter(row => row.minecraft === minecraft && row.compatible.includes(core) &&
    row.core.split(".").slice(0, 2).join(".") === line)
    .sort((a, b) => compareVersions(b.version, a.version));
}

function requiredMods(row) {
  return row.dependencies.filter(dep => dep.type === "required" &&
    !["compukters", "minecraft"].includes(dep.modId));
}

function matchesMods(row, selected) {
  return requiredMods(row).every(dep => !selected.has(dep.modId) ||
    matchesVersion(selected.get(dep.modId), dep.versionRange, row.minecraft));
}

function requirementText(ranges) {
  const values = [...ranges];
  if (values.every(range => /^\[[0-9.]+,\)$/.test(range))) {
    const minimums = values.map(range => range.slice(1, -2));
    return "≥ " + minimums.sort(compareVersions).at(-1);
  }
  return values.map(range => {
    const exact = range.match(/^\[([^,]+)\]$/);
    if (exact) return exact[1];
    const [lower, upper] = range.slice(1, -1).split(",");
    return [lower && (range.startsWith("[") ? "≥ " : "> ") + lower,
      upper && (range.endsWith("]") ? "≤ " : "< ") + upper].filter(Boolean).join(", ");
  }).join(" ∩ ");
}

function buildPicker(corePicker, releases, initialRows) {
  const coreChoice = $("#build-core");
  for (const row of releases) coreChoice.add(new Option("Compukters " + row.version, row.version));
  coreChoice.onchange = () => {
    corePicker.value = coreChoice.value;
    corePicker.dispatchEvent(new Event("change"));
  };
  const container = $("#builder");
  const minecraft = $("#build-minecraft");
  const choices = $("#build-mods");
  const output = $("#build-result");
  const selected = new Map(), pins = new Map();
  let rows = initialRows;
  let groups = new Map();
  let manifest, files, basename;
  function name(id) {
    if (id === "neoforge") return "NeoForge";
    return groups.get(id)?.[0].display || rows.find(row => integrations[row.id] === id)?.display || id;
  }

  function render() {
    const core = releases[corePicker.selectedIndex];
    const mc = minecraft.value;
    const requirements = new Map();
    const addons = [];
    const problems = [];
    const list = node("div", "", "build-files");
    const coreLink = link("Compukters " + core.version + " ↓", core.builds[mc]);
    list.append(coreLink);
    for (const [id, version] of selected) {
      const candidates = groups.get(id) || [];
      const matches = candidates.filter(row => matchesMods(row, selected));
      if (!matches.length) {
        const conflicts = new Set(candidates.flatMap(requiredMods)
          .filter(dep => selected.has(dep.modId) && !matchesVersion(selected.get(dep.modId), dep.versionRange, mc))
          .map(dep => name(dep.modId) + " " + requirementText([dep.versionRange])));
        problems.push(name(id) + " " + version + t(" — requires ", " — требуется ") + [...conflicts].join(", "));
        continue;
      }
      const row = matches.find(item => item.version === pins.get(id)) || matches[0];
      if (row.version !== pins.get(id)) pins.delete(id);
      const item = node("div", "", "build-file");
      const picker = node("select");
      picker.setAttribute("aria-label", t("Addon version for ", "Версия аддона для ") + name(id));
      picker.add(new Option(t("Latest", "Последняя") + " · " + matches[0].version, ""));
      for (const entry of matches) picker.add(new Option(entry.version, entry.version));
      picker.value = pins.get(id) || "";
      picker.onchange = () => {
        pins.set(id, picker.value);
        render();
        output.querySelectorAll(".build-file")[addons.indexOf(row)]?.querySelector("select")?.focus();
      };
      item.append(link(row.display + " ↓", row.files.production.url));
      if (matches.length > 1) item.append(picker);
      else item.append(node("span", "v" + row.version, "version"));
      list.append(item);
      addons.push(row);
      for (const dep of requiredMods(row)) {
        if (selected.has(dep.modId)) continue;
        if (!requirements.has(dep.modId)) requirements.set(dep.modId, new Set());
        requirements.get(dep.modId).add(dep.versionRange);
      }
    }
    output.replaceChildren(list);
    for (const [id, ranges] of requirements) {
      const exact = [...ranges].find(range => /^\[[^,]+\]$/.test(range));
      if (exact && ![...ranges].every(range => matchesVersion(exact.slice(1, -1), range, mc))) {
        problems.push(name(id) + t(" — conflicting requirements ", " — конфликт требований ") + [...ranges].join(", "));
      }
    }
    if (requirements.size) {
      output.append(node("strong", t("Also required", "Также нужны")));
      for (const [id, ranges] of requirements) {
        output.append(node("p", name(id) + " " + requirementText(ranges)));
      }
    }
    for (const message of problems) output.append(node("p", message, "conflict"));
    if (!selected.size && groups.size) output.append(node("p", t("Select your mods to add integrations.", "Отметьте моды, чтобы добавить интеграции.")));
    if (!groups.size) output.append(node("p", t("No addons for this version pair.", "Для этих версий аддонов пока нет.")));
    $("#save-build").disabled = !!problems.length;
    basename = "compukters-" + core.version + "-" + mc;
    files = [
      {...core.jars?.[mc], id: "compukters", version: core.version, minecraft: mc},
      ...addons.map(addon => ({
        ...addon.files.production, id: "compukters_" + addon.id, version: addon.version,
        dependencies: addon.dependencies, pinned: pins.has(integrations[addon.id] || addon.id)
      }))
    ];
    const valid = files.every(validReleaseFile);
    $("#script-status").textContent = valid ? "" : t("Verified downloads are unavailable for this selection.",
      "Для выбранной сборки недоступны проверенные загрузки.");
    $("#sh-command").textContent = "sh " + basename + ".sh";
    for (const button of container.querySelectorAll(".scripts button")) {
      button.disabled = !valid || !!problems.length;
    }
    manifest = {
      minecraft: mc, compukters: {version: core.version, url: core.builds[mc]},
      mods: Object.fromEntries(selected),
      addons: addons.map(row => ({id: row.id, version: row.version, file: row.files.production, dependencies: requiredMods(row)}))
    };
  }

  function refresh() {
    groups = new Map();
    for (const row of compatibleRows(rows, corePicker.value, minecraft.value)) {
      const id = integrations[row.id] || row.id;
      if (!requiredMods(row).some(dep => dep.modId === id)) continue;
      if (!groups.has(id)) groups.set(id, []);
      groups.get(id).push(row);
    }
    for (const id of selected.keys()) {
      if (!groups.has(id)) {
        selected.delete(id);
        pins.delete(id);
      }
    }
    choices.replaceChildren();
    const sorted = [...groups].sort(([a], [b]) => name(a).localeCompare(name(b)));
    for (const [id, candidates] of sorted) {
      const line = node("div", "", "build-mod");
      const label = node("label");
      const check = node("input");
      check.type = "checkbox";
      check.value = id;
      check.checked = selected.has(id);
      label.append(check, name(id));
      const input = node("input");
      input.type = "text";
      input.setAttribute("aria-label", t("Mod version for ", "Версия мода ") + name(id));
      input.disabled = !check.checked;
      const versions = node("datalist");
      versions.id = "versions-" + id;
      const suggestions = new Set();
      for (const row of candidates) {
        const dep = requiredMods(row).find(d => d.modId === id);
        if (dep.versionRange.startsWith("[")) suggestions.add(dep.versionRange.slice(1, -1).split(",")[0]);
      }
      if (id === "create_connected" && minecraft.value === "1.21.1") suggestions.add("1.3.4");
      for (const value of suggestions) versions.append(new Option(value, value));
      input.setAttribute("list", versions.id);
      input.value = selected.get(id) ?? versions.options[0]?.value ?? "";
      check.onchange = () => {
        input.disabled = !check.checked;
        if (check.checked) selected.set(id, input.value.trim());
        else {
          selected.delete(id);
          pins.delete(id);
        }
        render();
      };
      input.oninput = () => {
        selected.set(id, input.value.trim());
        render();
      };
      line.append(label, input, versions);
      choices.append(line);
    }
    render();
  }

  function changeCore() {
    coreChoice.value = corePicker.value;
    const previous = minecraft.value;
    minecraft.replaceChildren();
    for (const version of Object.keys(releases[corePicker.selectedIndex].builds)) {
      minecraft.add(new Option("Minecraft " + version, version));
    }
    if (Object.hasOwn(releases[corePicker.selectedIndex].builds, previous)) minecraft.value = previous;
    refresh();
  }
  function save(blob, extension) {
    const url = URL.createObjectURL(blob);
    const download = link("", url);
    download.download = basename + "." + extension;
    download.click();
    setTimeout(() => URL.revokeObjectURL(url), 30000);
  }
  $("#save-build").onclick = () => {
    save(new Blob([JSON.stringify(manifest, null, 2)], {type: "application/json"}), "json");
  };
  for (const extension of ["bat", "sh"]) {
    $("#save-" + extension).onclick = () => {
      const script = downloadScript(files, extension);
      save(new Blob([script], {type: "text/plain;charset=utf-8"}), extension);
    };
  }
  $("#save-mac").onclick = $("#save-sh").onclick;
  corePicker.addEventListener("change", changeCore);
  minecraft.onchange = refresh;
  changeCore();
  container.hidden = false;
  return updated => {
    rows = updated;
    refresh();
  };
}
