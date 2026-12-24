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
  $("#current").textContent = " · v" + rows[0].version;
  function show() {
    const row = rows[picker.selectedIndex];
    const builds = Object.entries(row.builds).map(([v, url]) => link("Minecraft " + v + " ↓", url));
    $("#builds").replaceChildren(picker, ...builds, link(t("Release notes ↗", "Что нового ↗"), row.url));
    $("#sdk").hidden = !row.sdk;
    if (row.sdk) {
      $("#sdk").href = row.sdk;
      $("#sdk").textContent = t("SDK for ", "SDK для ") + row.version + " ↓";
    }
  }
  $("#builds").append(picker);
  picker.onchange = show;
  show();
}

function catalog(rows, builds) {
  const search = $("input"), mc = $("#mc"), core = $("#core");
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
      actions.append(link("JAR ↓", row.files.production.url), link(t("Guide & versions →", "Примеры и версии →"), href));
      article.append(node("span", "v" + row.version, "version"), node("h3", row.display),
        node("p", "Minecraft " + row.minecraft + " · NeoForge\n" + t("Built with ", "Сборка под ") + "Compukters " + row.core), actions);
      list.append(article);
    }
    if (!seen.size) list.append(node("p", rows.length ? t("No matching addons.", "Нет подходящих аддонов.") : t("No addon releases yet.", "Пока нет выпусков.")));
  }
  for (const control of [search, mc, core]) control.oninput = refresh;
  refresh();
}

fetch(document.currentScript.dataset.catalog || "index.json", { cache: "no-cache" }).then(response => response.json()).then(data => {
  downloads(data.core);
  catalog(data.addons, data.core);
  $("#status").hidden = true;
}).catch(() => {
  $("#status").textContent = t("The catalog could not be loaded. ", "Не удалось загрузить каталог. ");
  $("#status").append(link(t("Open GitHub releases ↗", "Релизы на GitHub ↗"), "https://github.com/CertifiedBadIdeas/Compukters/releases"));
});
