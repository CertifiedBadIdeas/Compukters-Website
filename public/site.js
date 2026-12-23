"use strict";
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
  picker.setAttribute("aria-label", "Compukters release");
  for (const row of rows) picker.add(new Option("Compukters " + row.version, row.version));
  $("#current").textContent = " · v" + rows[0].version;
  function show() {
    const row = rows[picker.selectedIndex];
    const builds = Object.entries(row.builds).map(([v, url]) => link("Minecraft " + v + " ↓", url));
    $("#builds").replaceChildren(picker, ...builds, link("Release notes ↗", row.url));
    $("#sdk").hidden = !row.sdk;
    if (row.sdk) {
      $("#sdk").href = row.sdk;
      $("#sdk").textContent = "SDK for " + row.version + " ↓";
    }
  }
  $("#builds").append(picker);
  picker.onchange = show;
  show();
}

function versions(entry, rows) {
  $("#title").textContent = entry.name;
  $("#history").replaceChildren();
  for (const row of rows.filter(r => r.id === entry.id)) {
    const part = node("article");
    const dependencies = row.dependencies.map(d => d.modId + " " + d.versionRange +
      (d.type === "required" ? "" : " (" + d.type + ")"));
    const buttons = node("div", "", "actions");
    buttons.append(link("Mod JAR ↓", row.files.production.url),
      link("Dev JAR ↓", row.files.development.url), link("CAGB ↓", row.files.guest.url));
    part.append(node("h3", row.version + " · Minecraft " + row.minecraft),
      link("Release " + row.tag + " ↗", row.url), node("p", row.notes.replaceAll("**", "")),
      node("strong", "Dependencies"), node("p", dependencies.join("\n")), buttons,
      node("p", "SHA-256 " + row.files.production.sha256));
    $("#history").append(part);
  }
  $("dialog").showModal();
  $("dialog").scrollTop = 0;
}

function catalog(rows) {
  const search = $("input"), mc = $("#mc"), core = $("#core");
  for (const value of new Set(rows.map(r => r.minecraft))) mc.add(new Option("Minecraft " + value, value));
  for (const value of new Set(rows.flatMap(r => r.compatible))) core.add(new Option("Compukters " + value, value));
  function refresh() {
    const list = $("#list");
    list.replaceChildren();
    const seen = new Set();
    for (const row of rows) {
      if (seen.has(row.id) || (mc.value && mc.value !== row.minecraft) ||
          (core.value && !row.compatible.includes(core.value))) continue;
      const terms = [row.id, row.name, ...row.dependencies.map(d => d.modId)].join(" ").toLowerCase();
      if (!terms.includes(search.value.trim().toLowerCase())) continue;
      seen.add(row.id);
      const article = node("article"), actions = node("div", "", "actions");
      const button = node("button", "All versions & details");
      button.onclick = () => versions(row, rows);
      actions.append(link("JAR ↓", row.files.production.url), button);
      article.append(node("span", "v" + row.version, "version"), node("h3", row.name),
        node("p", "Minecraft " + row.minecraft + " · NeoForge\nBuilt with Compukters " + row.core), actions);
      list.append(article);
    }
    if (!seen.size) list.append(node("p", rows.length ? "No matching addons." : "No addon releases yet."));
  }
  for (const control of [search, mc, core]) control.oninput = refresh;
  refresh();
}

fetch("index.json").then(response => response.json()).then(data => {
  downloads(data.core);
  catalog(data.addons);
  $("#status").hidden = true;
}).catch(() => {
  $("#status").textContent = "The catalog could not be loaded. ";
  $("#status").append(link("Open GitHub releases ↗", "https://github.com/CertifiedBadIdeas/Compukters/releases"));
});
