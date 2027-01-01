// The site used to follow the computer's dark mode, and the theme saves the current mode on every visit.
// Reset it once per browser, so returning visitors get the light shelf; later choices are kept.
(() => {
  const prefix = __md_scope.pathname + ".";
  try {
    if (localStorage.getItem(prefix + "raft")) return;
    localStorage.setItem(prefix + "raft", "1");
    localStorage.removeItem(prefix + "__palette");
  } catch { return; } // storage blocked: nothing was saved, nothing to reset
  if (document.body.dataset.mdColorScheme === "slate") location.reload();
})();
