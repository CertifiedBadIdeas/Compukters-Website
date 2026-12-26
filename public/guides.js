for (const alternate of document.querySelectorAll("[data-switch]")) {
  alternate.search = location.search;
  alternate.hash = location.hash;
}

const tr = (ru, en) => document.documentElement.lang === "ru" ? ru : en;
function element(tag, className, text = "") {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text;
  return node;
}

function guideSearch(editions) {
  const label = tr("Поиск по документации", "Search documentation");
  const trigger = element("button", "search-trigger", tr("Поиск", "Search"));
  trigger.setAttribute("aria-label", label);
  trigger.setAttribute("aria-haspopup", "dialog");
  trigger.append(element("kbd", "", /Mac/.test(navigator.platform) ? "⌘ K" : "Ctrl K"));
  editions.before(trigger);

  const dialog = element("dialog", "guide-search");
  dialog.setAttribute("aria-label", label);
  const bar = element("div", "search-bar");
  const input = element("input", "");
  input.type = "search";
  input.placeholder = label;
  input.setAttribute("aria-label", label);
  input.autofocus = true;
  const close = element("button", "", "×");
  close.setAttribute("aria-label", tr("Закрыть", "Close"));
  close.onclick = () => dialog.close();
  bar.append(input, close);
  const status = element("div", "search-status");
  status.setAttribute("role", "status");
  const results = element("div", "search-results");
  dialog.append(bar, status, results);
  document.body.append(dialog);

  let index;
  let loading = false;
  function showResults() {
    if (!index) return;
    const query = input.value.trim().toLowerCase();
    results.replaceChildren();
    if (!query) {
      status.textContent = tr("Введите название статьи, термин или фрагмент кода", "Enter an article title, term or code snippet");
      return;
    }
    const terms = query.split(/\s+/);
    const matches = [];
    for (const entry of index) {
      if (!terms.every(term => entry.body.includes(term) || entry.names.includes(term))) continue;
      const exact = entry.heading
        ? entry.heading.toLowerCase() === query
        : [entry.title, entry.original].some(name => name.toLowerCase() === query);
      const score = (exact ? 20 : 0) + (entry.names.includes(query) ? 10 : 0) +
        terms.filter(term => entry.names.includes(term)).length + (entry.heading ? 0 : 1);
      matches.push({entry, score});
    }
    matches.sort((a, b) => b.score - a.score);
    status.textContent = matches.length
      ? tr("Найдено разделов", "Matching sections") + " · " + matches.length
      : tr("Ничего не найдено. Попробуйте термин на английском.", "No results. Try a different term.");
    for (const {entry} of matches) {
      const link = element("a", "search-hit");
      link.href = entry.url;
      link.append(element("strong", "", [entry.title, entry.heading].filter(Boolean).join(" › ")));
      const term = terms.find(t => entry.body.includes(t));
      const start = term ? Math.max(0, entry.body.indexOf(term) - 48) : 0;
      const snippet = entry.text.slice(start, start + 160);
      link.append(element("span", "", (start ? "…" : "") + snippet + (entry.text.length > start + 160 ? "…" : "")));
      results.append(link);
    }
    results.scrollTop = 0;
  }
  async function openSearch() {
    if (dialog.open) return;
    document.querySelector("#wiki-menu[open]")?.close();
    dialog.showModal();
    input.select();
    if (index || loading) return;
    loading = true;
    status.textContent = tr("Загрузка…", "Loading…");
    try {
      const response = await fetch(editions.dataset.search);
      if (!response.ok) throw new Error(response.status);
      index = (await response.json()).map(entry => ({
        ...entry, body: entry.text.toLowerCase(),
        names: [entry.title, entry.original, entry.heading].join(" ").toLowerCase()
      }));
      showResults();
    } catch {
      status.textContent = tr("Не удалось загрузить поиск. Откройте его ещё раз.", "Search failed to load. Reopen to retry.");
    } finally {
      loading = false;
    }
  }
  trigger.onclick = openSearch;
  input.oninput = showResults;
  results.onclick = event => {
    if (event.target.closest("a")) dialog.close();
  };
  dialog.addEventListener("keydown", event => {
    const hit = event.target.closest("a");
    if (event.key === "Enter" && event.target === input) results.firstElementChild?.click();
    if (!["ArrowDown", "ArrowUp"].includes(event.key)) return;
    event.preventDefault();
    if (event.key === "ArrowDown") (hit ? hit.nextElementSibling : results.firstElementChild)?.focus();
    else (hit ? hit.previousElementSibling || input : results.lastElementChild)?.focus();
  });
  document.addEventListener("keydown", event => {
    if ((event.ctrlKey || event.metaKey) && event.code === "KeyK") {
      event.preventDefault();
      openSearch();
    }
  });
}

function foldLibraryReference(start) {
  // Leave the short guide and its examples visible. Each reference entry
  // keeps its original heading and fragment, including in search results.
  const reference = element("div", "library-reference");
  start.after(reference);
  let container = reference;
  while (reference.nextElementSibling) {
    const node = reference.nextElementSibling;
    if (node.matches("h2, h3")) {
      if (node.matches("h2") && node.nextElementSibling?.matches("h3")) {
        reference.append(node);
        container = reference;
        continue;
      }
      container = element("details", "");
      const summary = element("summary", "");
      summary.append(node);
      container.append(summary);
      reference.append(container);
    } else {
      container.append(node);
    }
  }

  function reveal() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || !reference.contains(target)) return;
    const entry = target.closest("details");
    if (entry) entry.open = true;
    target.scrollIntoView({behavior: "instant"});
  }
  window.addEventListener("hashchange", reveal);
  reveal();
}

// Keep each example readable under its own heading when scripting is unavailable.
function setupVariants(group, groupIndex) {
  const panels = [...group.querySelectorAll(":scope > .guide-variant")];
  const choices = element("div", "guide-options");
  choices.lang = document.documentElement.lang;
  const headings = panels.map(panel => panel.querySelector("h3"));
  const options = [];
  function select(index) {
    panels.forEach((panel, i) => { panel.hidden = i !== index; });
  }
  panels.forEach((panel, i) => {
    const heading = headings[i];
    const option = element("input", "");
    option.type = "radio";
    option.name = "example-" + groupIndex;
    options.push(option);
    option.addEventListener("change", () => {
      select(i);
      history.replaceState(history.state, "", "#" + heading.id);
    });
    const label = element("label", "");
    label.append(option, element("span", "", heading.textContent));
    choices.append(label);
    heading.hidden = true;
  });
  group.prepend(choices);
  function revealVariant() {
    const index = headings.findIndex(heading => heading.id === location.hash.slice(1));
    if (index < 0) return;
    options[index].checked = true;
    select(index);
    group.scrollIntoView({behavior: "instant"});
  }
  options[0].checked = true;
  select(0);
  window.addEventListener("hashchange", revealVariant);
  revealVariant();
}

function copyButton(code) {
  const label = tr("Копировать", "Copy");
  const button = element("button", "copy-code", label);
  button.setAttribute("aria-live", "polite");
  let reset;
  button.onclick = async () => {
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = tr("Скопировано", "Copied");
    } catch {
      button.textContent = tr("Нет доступа", "Access denied");
    }
    clearTimeout(reset);
    reset = setTimeout(() => { button.textContent = label; }, 1800);
  };
  return button;
}

// Keep the full trace and its numbered explanations readable without scripting.
function setupSchedule(figure) {
  const rows = [...figure.querySelectorAll("tbody tr")];
  const notes = [...figure.querySelectorAll("ol > li")];
  if (!rows.length || rows.length !== notes.length) return;
  const controls = element("div", "schedule-controls");
  controls.lang = document.documentElement.lang;
  const back = element("button", "", tr("← Назад", "← Back"));
  const next = element("button", "", tr("Далее →", "Next →"));
  const position = element("span", "");
  position.setAttribute("aria-live", "polite");
  controls.append(back, position, next);
  const list = figure.querySelector("ol");
  list.before(controls);
  list.setAttribute("aria-live", "polite");

  let current = 0;
  function show(index) {
    current = index;
    rows.forEach((row, i) => {
      if (i === index) row.setAttribute("aria-current", "step");
      else row.removeAttribute("aria-current");
      notes[i].hidden = i !== index;
    });
    position.textContent = tr("Шаг ", "Step ") + (index + 1) + " / " + rows.length;
    back.disabled = index === 0;
    next.disabled = index === rows.length - 1;
  }
  back.onclick = () => show(current - 1);
  next.onclick = () => show(current + 1);
  show(0);
}

function setupCanvas(lab) {
  const [columns, rows, mode] = lab.querySelectorAll("select");
  const tiles = lab.querySelector(".canvas-tiles");
  const [size, corner] = lab.querySelectorAll("strong");
  function draw() {
    const w = Number(columns.value), h = Number(rows.value);
    const width = w * mode.value, height = h * mode.value;
    size.textContent = width + " × " + height + " px";
    corner.textContent = `(${width - 1}, ${height - 1})`;
    tiles.style.width = 15 * w / Math.max(w, h) + "rem";
    tiles.style.aspectRatio = w + " / " + h;
    tiles.style.backgroundSize = (100 / w) + "% " + (100 / h) + "%";
  }
  lab.lang = document.documentElement.lang;
  lab.addEventListener("change", draw);
  draw();
  lab.hidden = false;
}

function setupSignal(lab) {
  const input = lab.querySelector("input");
  const [level, program, output] = lab.querySelectorAll("strong");
  const segments = lab.querySelectorAll("i");
  let phase;
  function update() {
    const n = input.valueAsNumber;
    if (phase === "waiting" && n >= 7) phase = "lit";
    if (phase === "lit" && n === 0) phase = "finished";
    const lit = phase === "lit";
    level.textContent = n;
    segments.forEach((segment, i) => segment.classList.toggle("active", i < n));
    lab.classList.toggle("lit", lit);
    program.textContent = phase === "finished" ? tr("Завершена", "Finished")
      : lit ? "await(0)" : "awaitAtLeast(7)";
    output.textContent = lit ? tr("15 · Горит", "15 · On") : tr("0 · Не горит", "0 · Off");
  }
  function restart() {
    phase = "waiting";
    input.value = 0;
    update();
  }
  lab.lang = document.documentElement.lang;
  input.addEventListener("input", update);
  lab.querySelector("button").addEventListener("click", restart);
  restart();
  lab.hidden = false;
}

function articleNavigation(article) {
  article.querySelectorAll(".canvas-lab").forEach(setupCanvas);
  article.querySelectorAll(".signal-lab").forEach(setupSignal);
  article.querySelectorAll(".guide-schedule").forEach(setupSchedule);
  article.querySelectorAll(".guide-variants").forEach(setupVariants);
  const reference = article.querySelector("#library-reference");
  if (reference) foldLibraryReference(reference);
  const headings = [...article.querySelectorAll(":scope > h2[id]")];
  if (headings.length > 1) {
    const toc = element("details", "article-toc");
    toc.append(element("summary", "", tr("На этой странице", "On this page")));
    for (const heading of headings) {
      const link = element("a", "", heading.textContent);
      link.href = "#" + encodeURIComponent(heading.id);
      toc.append(link);
    }
    const wide = matchMedia("(min-width: 80rem)");
    function place() {
      toc.open = wide.matches;
      if (wide.matches) article.after(toc);
      else (article.querySelector("h1") || article).after(toc);
    }
    wide.addEventListener("change", place);
    place();
  }

  const pageLink = document.querySelector(".sidebar-link[aria-current]");
  if (pageLink) {
    const section = pageLink.closest(".sidebar-section");
    const links = [...section.querySelectorAll(".sidebar-link")];
    const current = links.indexOf(pageLink);
    const pager = element("nav", "guide-pager");
    for (const delta of [-1, 1]) {
      const item = links[current + delta];
      if (!item) continue;
      const link = element("a", delta < 0 ? "previous" : "next");
      link.href = item.href;
      const direction = delta < 0 ? tr("← Назад", "← Previous") : tr("Далее →", "Next →");
      link.append(element("small", "", direction), item === links[0] ? section.querySelector("summary").textContent : item.textContent);
      pager.append(link);
    }
    if (pager.childElementCount) article.append(pager);
  }

  for (const command of article.querySelectorAll(".terminal-prompt code")) {
    if (!navigator.clipboard) break;
    const button = copyButton(command);
    button.lang = document.documentElement.lang;
    button.setAttribute("aria-label", tr("Копировать команду ", "Copy command ") + command.textContent);
    command.after(button);
  }
  for (const code of article.querySelectorAll("pre > code")) {
    const block = code.closest("div.highlighter-rouge");
    const language = block?.className.match(/language-([\w-]+)/)?.[1];
    const names = {kotlin: "Kotlin", toml: "TOML", shell: "Shell", text: tr("Текст", "Text")};
    const title = code.closest("[data-code-title]")?.dataset.codeTitle;
    const toolbar = element("div", "example-toolbar", title || names[language] || language || "");
    if (navigator.clipboard) toolbar.append(copyButton(code));
    code.parentElement.before(toolbar);
  }
}

const editions = document.querySelector("[data-search]");
if (editions && window.HTMLDialogElement) guideSearch(editions);
articleNavigation(document.querySelector("article.content"));
