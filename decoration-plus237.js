document.addEventListener("DOMContentLoaded", function () {
  const menu = document.querySelector(".mobile-menu");

  if (!menu) return;

  menu.querySelectorAll("a").forEach(function (link) {
    link.addEventListener("click", function () {
      menu.open = false;
    });
  });

  document.addEventListener("click", function (event) {
    if (menu.open && !menu.contains(event.target)) {
      menu.open = false;
    }
  });
});
