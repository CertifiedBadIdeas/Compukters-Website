const alternate = document.querySelector("[data-switch]");
if (alternate) {
  alternate.search = location.search;
  alternate.hash = location.hash;
}
