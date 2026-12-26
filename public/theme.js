(() => {
  const root = document.documentElement;
  const system = matchMedia("(prefers-color-scheme: dark)");
  if (root.hasAttribute("data-error")) {
    const requested = new URLSearchParams(location.search).get("lang");
    const language = requested || (location.pathname.includes("/docs/ru/") ? "ru" : navigator.language);
    root.lang = language.startsWith("ru") ? "ru" : "en";
  }
  let choice;
  try { choice = localStorage.getItem("compukters-theme"); } catch {}
  function apply() {
    const dark = choice ? choice === "dark" : system.matches;
    root.dataset.theme = dark ? "dark" : "light";
    document.querySelector(".theme")?.setAttribute("aria-pressed", String(dark));
  }
  apply();
  system.addEventListener("change", apply);
  document.addEventListener("DOMContentLoaded", () => {
    for (const section of document.querySelectorAll(".error-language")) {
      if (section.lang !== root.lang) section.remove();
    }
    const button = document.querySelector(".theme");
    button.hidden = false;
    apply();
    button.addEventListener("click", () => {
      choice = root.dataset.theme === "dark" ? "light" : "dark";
      apply();
      try { localStorage.setItem("compukters-theme", choice); } catch {}
    });
    const alternate = document.querySelector(".lang");
    function syncLocation() {
      alternate.hash = location.hash;
      if (document.body.dataset.page !== "home") return;
      const suffix = root.lang === "ru" ? "-ru.html" : ".html";
      const destinations = {
        "#downloads": "downloads" + suffix,
        "#automatic": "downloads" + suffix + "#automatic",
        "#builder": "downloads" + suffix + "#builder",
        "#addons": "addons" + suffix,
        "#developers": "developers" + suffix,
        "#docs": document.querySelector(".topbar a[href$='/WIKI/']").href
      };
      if (destinations[location.hash]) location.replace(destinations[location.hash]);
    }
    syncLocation();
    addEventListener("hashchange", syncLocation);
  });
})();
