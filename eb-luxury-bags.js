/* Luxury BAGS by EB — fermeture accessible du menu mobile */
(() => {
  const menu = document.querySelector(".mobile-menu");
  if (!menu) return;

  menu.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (link && menu.contains(link)) menu.open = false;
  });

  document.addEventListener("click", (event) => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !menu.open) return;
    menu.open = false;
    const summary = menu.querySelector("summary");
    if (summary) summary.focus();
  });

  window.matchMedia("(min-width: 981px)").addEventListener("change", (event) => {
    if (event.matches) menu.open = false;
  });
})();
