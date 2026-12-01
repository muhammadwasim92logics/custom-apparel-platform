document.addEventListener("DOMContentLoaded", function () {
  // 1. Scroll progress bar & navbar scroll hide/show
  const progressEl = document.getElementById("scroll-progress");
  const navEl = document.getElementById("site-nav");
  const mobileDrawer = document.getElementById("mobile-drawer");
  let lastY = window.scrollY || 0;
  let deltaAccum = 0;
  let rafId = 0;
  let mobileOpen = false;

  function updateScrollState() {
    rafId = 0;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const currentY = Math.min(Math.max(0, window.scrollY || 0), Math.max(0, docHeight));
    if (progressEl) {
      const ratio = docHeight > 0 ? currentY / docHeight : 0;
      progressEl.style.transform = "scaleX(" + ratio + ")";
    }

    const diff = currentY - lastY;
    lastY = currentY;
    if ((diff > 0 && deltaAccum < 0) || (diff < 0 && deltaAccum > 0)) {
      deltaAccum = 0;
    }
    deltaAccum += diff;

    if (navEl) {
      if (currentY < 400 || mobileOpen) {
        navEl.classList.remove("-translate-y-full");
        navEl.classList.add("translate-y-0");
      } else if (deltaAccum > 24) {
        navEl.classList.add("-translate-y-full");
        navEl.classList.remove("translate-y-0");
      } else if (deltaAccum < -24) {
        navEl.classList.remove("-translate-y-full");
        navEl.classList.add("translate-y-0");
      }
    }
  }

  updateScrollState();
  window.addEventListener(
    "scroll",
    function () {
      if (!rafId) {
        rafId = window.requestAnimationFrame(updateScrollState);
      }
    },
    { passive: true }
  );

  // 2. Header dropdown menus (Sports Wear & Fashion Wear Categories)
  const dropdownWraps = Array.from(document.querySelectorAll("[data-dropdown]"));

  function setDropdownOpen(wrap, open) {
    const btn = wrap.querySelector("[data-dropdown-btn]");
    const menu = wrap.querySelector("[data-dropdown-menu]");
    const chevron = wrap.querySelector("[data-dropdown-chevron]");
    if (!btn || !menu) return;
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    menu.hidden = !open;
    if (chevron) {
      chevron.classList.toggle("rotate-180", open);
    }
  }

  function closeAllDropdowns(exceptWrap) {
    dropdownWraps.forEach(function (wrap) {
      if (wrap !== exceptWrap) {
        setDropdownOpen(wrap, false);
      }
    });
  }

  dropdownWraps.forEach(function (wrap) {
    const btn = wrap.querySelector("[data-dropdown-btn]");
    if (!btn) return;
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      const isOpen = btn.getAttribute("aria-expanded") === "true";
      closeAllDropdowns(wrap);
      setDropdownOpen(wrap, !isOpen);
    });
  });

  if (dropdownWraps.length > 0) {
    document.addEventListener("click", function (e) {
      const insideAny = dropdownWraps.some(function (wrap) {
        return wrap.contains(e.target);
      });
      if (!insideAny) {
        closeAllDropdowns(null);
      }
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        closeAllDropdowns(null);
      }
    });
  }

  // 3. Mobile navigation drawer
  const mobileToggle = document.getElementById("mobile-menu-toggle");
  if (mobileToggle && mobileDrawer) {
    const bars = mobileToggle.querySelectorAll("span");

    function setMobileMenu(open) {
      mobileOpen = open;
      mobileToggle.setAttribute("aria-expanded", open ? "true" : "false");
      mobileToggle.setAttribute("aria-label", open ? "Close navigation menu" : "Open navigation menu");
      mobileDrawer.classList.toggle("visible", open);
      mobileDrawer.classList.toggle("opacity-100", open);
      mobileDrawer.classList.toggle("invisible", !open);
      mobileDrawer.classList.toggle("opacity-0", !open);
      document.body.style.overflow = open ? "hidden" : "";

      if (bars.length === 3) {
        bars[0].classList.toggle("translate-y-[7px]", open);
        bars[0].classList.toggle("rotate-45", open);
        bars[1].classList.toggle("opacity-0", open);
        bars[2].classList.toggle("-translate-y-[7px]", open);
        bars[2].classList.toggle("-rotate-45", open);
      }
    }

    mobileToggle.addEventListener("click", function () {
      setMobileMenu(!mobileOpen);
    });

    mobileDrawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        setMobileMenu(false);
      });
    });
  }

  // 4. Reveal-on-scroll animations (matches House of Kynetic Shared.js)
  const reveals = document.querySelectorAll(".reveal");
  if (reveals.length > 0) {
    if ("IntersectionObserver" in window) {
      const observer = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("vis");
              observer.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.01, rootMargin: "0px 0px 220px 0px" }
      );
      reveals.forEach(function (el) {
        observer.observe(el);
      });
    } else {
      reveals.forEach(function (el) {
        el.classList.add("vis");
      });
    }
  }
});
