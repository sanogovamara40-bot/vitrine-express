/* CHIVAM'S — profondeur, micro-interactions et apparitions fluides */
(() => {
  const root = document.documentElement;
  const header = document.querySelector(".site-header");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  root.classList.add("js");

  /* Barre de progression de lecture */
  const progress = document.createElement("div");
  progress.className = "scroll-progress";
  progress.setAttribute("aria-hidden", "true");
  document.body.append(progress);

  let raf = 0;
  const updateScroll = () => {
    raf = 0;
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    progress.style.setProperty("--progress", `${ratio * 100}%`);
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 16);
  };
  const requestScroll = () => {
    if (raf) return;
    raf = window.requestAnimationFrame(updateScroll);
  };
  updateScroll();
  window.addEventListener("scroll", requestScroll, { passive: true });
  window.addEventListener("resize", requestScroll, { passive: true });

  /* Apparitions douces au défilement */
  const revealSelectors = [
    ".hero-content",
    ".hero-panel",
    ".trust-item",
    ".section-head",
    ".balea-head",
    ".service-card",
    ".balea-card",
    ".service-feature",
    ".step",
    ".split-media",
    ".split-body",
    ".centre-panel",
    ".contact-card",
    ".footer-grid > *"
  ].join(",");

  const revealItems = [...document.querySelectorAll(revealSelectors)];
  if (!reduceMotion && "IntersectionObserver" in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -7% 0px", threshold: 0.06 }
    );

    revealItems.forEach((item, index) => {
      const rect = item.getBoundingClientRect();
      const alreadyInView = rect.top < window.innerHeight * 0.92 && rect.bottom > 0;
      if (alreadyInView || item.offsetParent === null) return;
      item.classList.add("reveal");
      item.style.setProperty("--reveal-i", String(index % 8));
      observer.observe(item);
    });
  }

  /* Effet de profondeur 3D au survol (souris uniquement) */
  if (finePointer && !reduceMotion) {
    const tiltItems = [
      ...document.querySelectorAll(
        ".service-card, .balea-card, .service-feature, .step, .contact-card, .centre-panel"
      )
    ];

    tiltItems.forEach((card) => {
      let frame = 0;

      const update = (event) => {
        frame = 0;
        const rect = card.getBoundingClientRect();
        const px = (event.clientX - rect.left) / rect.width;
        const py = (event.clientY - rect.top) / rect.height;
        card.style.setProperty("--ry", `${(px - 0.5) * 5.5}deg`);
        card.style.setProperty("--rx", `${(0.5 - py) * 5.5}deg`);
        card.style.setProperty("--mx", `${px * 100}%`);
        card.style.setProperty("--my", `${py * 100}%`);
      };

      card.addEventListener("pointermove", (event) => {
        if (frame) return;
        frame = window.requestAnimationFrame(() => update(event));
      });

      const reset = () => {
        if (frame) {
          window.cancelAnimationFrame(frame);
          frame = 0;
        }
        card.style.removeProperty("--rx");
        card.style.removeProperty("--ry");
        card.style.removeProperty("--mx");
        card.style.removeProperty("--my");
      };

      card.addEventListener("pointerleave", reset);
      card.addEventListener("blur", reset);
    });
  }
})();
