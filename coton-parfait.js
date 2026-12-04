/* Coton Parfait — interactions légères, sans dépendance externe */
(() => {
  document.documentElement.classList.add("js");

  const header = document.querySelector("[data-header]");
  const menu = document.querySelector(".mobile-menu");
  const filterButtons = [...document.querySelectorAll("[data-filter]")];
  const filterLinks = [...document.querySelectorAll("[data-filter-link]")];
  const productCards = [...document.querySelectorAll("[data-category]")];

  const updateHeader = () => {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 18);
  };

  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });

  if (menu) {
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

    const desktop = window.matchMedia("(min-width: 981px)");
    desktop.addEventListener("change", (event) => {
      if (event.matches) menu.open = false;
    });
  }

  const applyFilter = (filter) => {
    filterButtons.forEach((button) => {
      const active = button.dataset.filter === filter;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", String(active));
    });

    productCards.forEach((card) => {
      card.hidden = filter !== "all" && card.dataset.category !== filter;
    });
  };

  filterButtons.forEach((button) => {
    button.addEventListener("click", () => applyFilter(button.dataset.filter || "all"));
  });

  filterLinks.forEach((link) => {
    link.addEventListener("click", (event) => {
      const filter = link.dataset.filterLink;
      if (!filter) return;
      event.preventDefault();
      applyFilter(filter);
      const section = document.querySelector("#selection");
      if (section) section.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  const revealItems = [...document.querySelectorAll(".reveal")];
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    revealItems.forEach((item) => observer.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }
})();
