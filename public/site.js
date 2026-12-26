"use strict";
const ru = document.documentElement.lang === "ru";
const t = (en, rus) => ru ? rus : en;
const $ = selector => document.querySelector(selector);
function node(tag, text, cls) {
  const item = document.createElement(tag);
  if (text) item.textContent = text;
  if (cls) item.className = cls;
  return item;
}

function link(text, url) {
  const a = node("a", text);
  a.href = url;
  return a;
}

function downloads(rows) {
  const picker = node("select");
  picker.setAttribute("aria-label", t("Compukters release", "Версия Compukters"));
  for (const row of rows) picker.add(new Option("Compukters " + row.version, row.version));
  function show() {
    const row = rows[picker.selectedIndex];
    const builds = Object.entries(row.builds).map(([v, url]) => link("Minecraft " + v + " ↓", url));
    $("#builds").replaceChildren(picker, ...builds, link(t("Release notes ↗", "Что нового ↗"), row.url));
  }
  $("#builds").append(picker);
  picker.onchange = show;
  show();
  return picker;
}

function catalog(rows, builds, known) {
  const search = $('input[type="search"]'), mc = $("#mc"), core = $("#core");
  for (const value of new Set(builds.flatMap(c => Object.keys(c.builds)))) mc.add(new Option("Minecraft " + value, value));
  for (const value of new Set(builds.map(c => c.version))) core.add(new Option("Compukters " + value, value));
  function refresh() {
    const list = $("#list");
    list.replaceChildren();
    const seen = new Set();
    for (const row of rows) {
      if (seen.has(row.id) || (mc.value && mc.value !== row.minecraft) ||
          (core.value && !row.compatible.includes(core.value))) continue;
      const terms = [row.id, row.name, row.display, ...row.dependencies.map(d => d.modId)].join(" ").toLowerCase();
      if (!terms.includes(search.value.trim().toLowerCase())) continue;
      seen.add(row.id);
      const article = node("article"), actions = node("div", "", "actions");
      const href = "addons/" + row.id + "/" + t("index", "ru") + ".html";
      const guide = known.has(row.id) ? link(t("Guide & versions →", "Примеры и версии →"), href)
        : link(t("Release notes ↗", "Что нового ↗"), row.url);
      actions.append(link("JAR ↓", row.files.production.url), guide);
      article.append(node("span", "v" + row.version, "version"), node("h3", row.display),
        node("p", "Minecraft " + row.minecraft + " · NeoForge\n" + t("Built with ", "Сборка под ") + "Compukters " + row.core), actions);
      const requirements = row.dependencies
        .filter(dep => dep.type === "required" && !["minecraft", "neoforge", "compukters"].includes(dep.modId))
        .map(dep => dep.modId + " " + dep.versionRange);
      if (requirements.length) {
        article.insertBefore(node("p", t("Requires ", "Требуется ") + requirements.join(", ")), actions);
      }
      list.append(article);
    }
    if (!seen.size) list.append(node("p", rows.length ? t("No matching addons.", "Нет подходящих аддонов.") : t("No addon releases yet.", "Пока нет выпусков.")));
  }
  for (const control of [search, mc, core]) control.oninput = refresh;
  refresh();
}

const releases = "https://github.com/CertifiedBadIdeas/Compukters-Addons/releases";
const source = "https://raw.githubusercontent.com/CertifiedBadIdeas/Compukters-Addons/catalog/addons.json";

function supported(version, range) {
  if (range === "[" + version + "]") return true;
  const bounds = range.slice(1, -1).split(",");
  if (bounds.length !== 2 || !"[(".includes(range[0]) || !"])".includes(range.at(-1))) return false;
  const parts = version.split(".").map(Number);
  return bounds.every((bound, i) => {
    if (!bound) return true;
    if (!/^\d+\.\d+\.\d+(-SNAPSHOT)?$/.test(bound)) return false;
    const limit = bound.split("-")[0].split(".").map(Number);
    const delta = parts[0] - limit[0] || parts[1] - limit[1] || parts[2] - limit[2] || Number(bound.endsWith("-SNAPSHOT"));
    return i ? delta < 0 || (!delta && range.endsWith("]")) : delta > 0 || (!delta && range.startsWith("["));
  });
}

function verifiedRows(data) {
  if (data.schema !== 1 || !Array.isArray(data.addons) || !data.addons.length) throw Error("Empty catalog");
  const seen = new Set();
  for (const row of data.addons) {
    const key = row.id + "/" + row.version;
    if (seen.has(key) || !/^[a-z0-9_-]+$/.test(row.id) || !/^\d+\.\d+$/.test(row.version) ||
        !/^v\d{4}\.\d{2}\.\d+$/.test(row.tag) || row.url !== releases + "/tag/" + row.tag ||
        ![row.name, row.notes, row.minecraft, row.core].every(x => typeof x === "string") ||
        !row.dependencies.every(d => [d.modId, d.type, d.versionRange].every(x => typeof x === "string")) ||
        !row.dependencies.some(d => d.modId === "compukters")) throw Error("Invalid addon");
    seen.add(key);
    for (const kind of ["production", "development", "guest"]) {
      const file = row.files[kind];
      if (!/^[\w.+-]+\.(jar|cagb)$/.test(file.name) || !/^[a-f0-9]{64}$/.test(file.sha256) ||
          file.url !== releases + "/download/" + row.tag + "/" + file.name) throw Error("Invalid asset");
    }
  }
  return data.addons;
}

async function liveCatalog() {
  // Share one cache key per minute across both locales and detail pages.
  try {
    const response = await fetch(source + "?minute=" + Math.floor(Date.now() / 60000),
      { signal: AbortSignal.timeout(4500), credentials: "omit", referrerPolicy: "no-referrer" });
    if (!response.ok) return null;
    return verifiedRows(await response.json());
  } catch {
    return null;
  }
}

function versionCard(row) {
  const card = node("article"), deps = node("ul"), actions = node("div", "", "actions");
  card.id = "v" + row.version;
  const tag = node("p");
  tag.append(link(row.tag, row.url));
  for (const dep of row.dependencies) {
    const li = node("li", dep.modId + " ");
    li.append(node("code", dep.versionRange), " (" + dep.type + ")");
    deps.append(li);
  }
  actions.append(link(t("Mod JAR ↓", "JAR мода ↓"), row.files.production.url),
    link("Dev JAR ↓", row.files.development.url), link("CAGB ↓", row.files.guest.url));
  const checksum = node("details");
  checksum.append(node("summary", "SHA-256"), row.files.production.sha256);
  card.append(node("h3", row.version + " · Minecraft " + row.minecraft), tag,
    node("p", row.notes.replaceAll("**", "")), node("strong", t("Dependencies", "Зависимости")), deps, actions, checksum);
  return card;
}

async function start({addon, catalog: snapshot}) {
  const live = liveCatalog();
  if (addon) {
    const rows = (await live)?.filter(row => row.id === addon);
    if (rows?.length) {
      $("#versions").replaceChildren(...rows.map(versionCard));
      if (/^#v\d+\.\d+$/.test(location.hash)) document.getElementById(location.hash.slice(1))?.scrollIntoView();
    }
    return;
  }
  const data = await fetch(snapshot || "index.json", {cache: "no-cache"}).then(response => response.json());
  const known = new Map(data.addons.map(row => [row.id, row.display]));
  let update;
  if ($("#builder")) {
    update = buildPicker(downloads(data.core), data.core, data.addons);
  } else {
    catalog(data.addons, data.core, known);
    update = rows => catalog(rows, [], known);
  }
  $("#status").hidden = true;
  if (location.hash === "#builder") $("#builder")?.scrollIntoView();
  const rows = await live;
  if (!rows) return;
  for (const row of rows) {
    row.display = known.get(row.id) || row.name;
    const range = row.dependencies.find(d => d.modId === "compukters").versionRange;
    row.compatible = data.core.filter(c => row.minecraft in c.builds && supported(c.version, range)).map(c => c.version);
  }
  // Existing filters retain their selections when the fresh response arrives.
  update(rows);
}

start(document.currentScript.dataset).catch(() => {
  if (!$("#status")) return;
  $("#status").textContent = t("The catalog could not be loaded. ", "Не удалось загрузить каталог. ");
  $("#status").append(link(t("Open GitHub releases ↗", "Релизы на GitHub ↗"), "https://github.com/CertifiedBadIdeas/Compukters/releases"));
});
