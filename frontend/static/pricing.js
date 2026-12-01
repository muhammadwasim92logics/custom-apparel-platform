document.addEventListener("DOMContentLoaded", function () {
  const dataEl = document.getElementById("pricing-data-json");
  if (!dataEl) return;

  const PRICING_DATA = JSON.parse(dataEl.textContent);
  const SPORTS = PRICING_DATA.sports || [];
  const BY_SPORT = PRICING_DATA.bySport || {};
  const ALL_ITEMS = PRICING_DATA.allItems || [];

  const filterInput = document.getElementById("price-filter");
  const startingCard = document.getElementById("starting-point-card");
  const startingKicker = document.getElementById("starting-kicker");
  const startingLabel = document.getElementById("starting-label");
  const startingSub = document.getElementById("starting-sub");
  const startingPrice = document.getElementById("starting-price");
  const sportTabsWrap = document.getElementById("sport-tabs");
  const groupsContainer = document.getElementById("pricing-groups-container");
  const summaryDesktop = document.getElementById("estimate-summary-d");
  const summaryMobile = document.getElementById("estimate-summary-s");
  const mobileBar = document.getElementById("mobile-estimate-bar");
  const mobileBarTitle = document.getElementById("mobile-bar-title");
  const mobileBarMin = document.getElementById("mobile-bar-min");
  const mobileBarAction = document.getElementById("mobile-bar-action");
  const mobileSheetBackdrop = document.getElementById("mobile-sheet-backdrop");
  const mobileSheet = document.getElementById("estimate-sheet");
  const mobileSheetClose = document.getElementById("mobile-sheet-close");

  let activeSport = window.__INITIAL_SPORT__ || SPORTS[0];
  let searchQuery = "";
  let quantities = {};
  let submitStatus = "idle"; // idle | sending | success | error
  let sheetOpen = false;

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function searchGroups(query) {
    const q = query.trim().toLowerCase();
    const matched = ALL_ITEMS.filter(function (item) {
      return (item.group + " " + item.label + " " + item.sport).toLowerCase().includes(q);
    });
    const groups = [];
    matched.forEach(function (item) {
      let grp = groups.find(function (g) {
        return g.label === item.group;
      });
      if (!grp) {
        grp = { label: item.group, items: [] };
        groups.push(grp);
      }
      const isShared = item.key.indexOf("extra-") === 0 || item.key.indexOf("bundle-") === 0;
      grp.items.push({
        key: item.key,
        label: isShared ? item.label : item.label + " — " + item.sport,
        from: item.from,
        deal: item.deal,
        note: item.note,
      });
    });
    return groups;
  }

  function renderStartingCard() {
    if (!startingCard) return;
    const isSearching = searchQuery.trim() !== "";
    const sportData = BY_SPORT[activeSport];
    const starting = sportData ? sportData.starting : null;

    if (isSearching || !starting) {
      startingCard.classList.add("hidden");
      return;
    }

    startingCard.classList.remove("hidden");
    startingCard.classList.add("vis");
    startingKicker.textContent = activeSport + " Starting Point";
    startingLabel.textContent = starting.label;
    startingSub.textContent =
      "A 10-piece starter order begins around $" +
      starting.from * 10 +
      ". Add-ons, decoration method, and larger roster pricing are confirmed in your exact quote.";
    startingPrice.textContent = "$" + starting.from;
  }

  function renderSportTabs() {
    if (!sportTabsWrap) return;
    const isSearching = searchQuery.trim() !== "";
    sportTabsWrap.classList.toggle("hidden", isSearching);

    const buttons = sportTabsWrap.querySelectorAll("button[data-sport]");
    buttons.forEach(function (btn) {
      const isSelected = btn.getAttribute("data-sport") === activeSport;
      btn.setAttribute("aria-pressed", isSelected ? "true" : "false");
      if (isSelected) {
        btn.className =
          "cursor-pointer border px-5 py-3 font-display text-[13px] font-bold uppercase tracking-[2px] transition-all duration-200 border-kyn bg-kyn text-white";
      } else {
        btn.className =
          "cursor-pointer border px-5 py-3 font-display text-[13px] font-bold uppercase tracking-[2px] transition-all duration-200 border-line text-bone hover:border-kyn/60 hover:text-bone";
      }
    });
  }

  function renderItemRow(item, index) {
    const qty = quantities[item.key] || 0;
    const borderClass = index > 0 ? "border-t border-line" : "";
    const dealHtml = item.deal
      ? '<span class="ml-3 inline-block whitespace-nowrap bg-kyn px-2 py-[3px] font-display text-[11px] font-bold uppercase tracking-[1.5px] text-white">' +
        escapeHtml(item.deal) +
        "</span>"
      : "";
    const priceHtml =
      item.from != null
        ? '<span class="whitespace-nowrap"><span class="font-display text-[11px] font-bold uppercase tracking-[2px] text-bone/85">from </span><span class="font-display text-[26px] font-bold uppercase leading-none text-kyn-hot">$' +
          item.from +
          "</span></span>"
        : '<span class="font-display text-[12px] font-bold uppercase tracking-[1.5px] text-bone/85">Custom quote</span>';

    const btnClass =
      "flex h-8 w-8 shrink-0 cursor-pointer items-center justify-center border border-line text-[16px] font-bold text-bone transition-colors hover:border-kyn/60 hover:text-bone";

    const stepperHtml =
      item.from != null
        ? '<span class="sm:ml-5 sm:border-l sm:border-line sm:pl-5">' +
          '<span class="flex items-center gap-1.5">' +
          '<button type="button" data-action="dec" data-key="' +
          escapeHtml(item.key) +
          '" aria-label="Fewer ' +
          escapeHtml(item.label) +
          '" class="' +
          btnClass +
          '">−</button>' +
          '<input inputMode="numeric" data-key="' +
          escapeHtml(item.key) +
          '" aria-label="Quantity of ' +
          escapeHtml(item.label) +
          '" placeholder="0" class="h-8 w-11 border border-line bg-transparent text-center text-[14px] tabular-nums text-bone outline-none focus:border-kyn" value="' +
          (qty > 0 ? qty : "") +
          '"/>' +
          '<button type="button" data-action="inc" data-key="' +
          escapeHtml(item.key) +
          '" aria-label="More ' +
          escapeHtml(item.label) +
          '" class="' +
          btnClass +
          '">+</button>' +
          "</span></span>"
        : "";

    const noteHtml = item.note
      ? '<p class="mt-1 max-w-[440px] text-[13px] leading-relaxed text-bone/85">' +
        escapeHtml(item.note) +
        "</p>"
      : "";

    return (
      '<div class="px-6 py-4 ' +
      borderClass +
      '">' +
      '<div class="flex flex-wrap items-center justify-between gap-x-6 gap-y-2">' +
      '<span class="font-display text-[15px] font-bold uppercase tracking-[1.5px] text-bone">' +
      '<span class="[text-wrap:balance]">' +
      escapeHtml(item.label) +
      "</span>" +
      dealHtml +
      "</span>" +
      '<span class="flex w-full items-center justify-between sm:w-auto sm:shrink-0 sm:justify-start">' +
      priceHtml +
      stepperHtml +
      "</span>" +
      "</div>" +
      noteHtml +
      "</div>"
    );
  }

  function renderGroups() {
    if (!groupsContainer) return;
    const isSearching = searchQuery.trim() !== "";
    const groups = isSearching
      ? searchGroups(searchQuery)
      : (BY_SPORT[activeSport] && BY_SPORT[activeSport].groups) || [];

    if (isSearching && groups.length === 0) {
      groupsContainer.innerHTML =
        '<p class="mb-10 text-[14.5px] text-bone">Nothing matches “' +
        escapeHtml(searchQuery) +
        '” — try “jersey”, “warm-up”, or clear the search. Don\'t see an item? We build it anyway — ask in your quote.</p>';
      return;
    }

    groupsContainer.innerHTML = groups
      .map(function (grp) {
        const grpId = "price-" + grp.label.replace(/[^a-z]/gi, "");
        return (
          '<div id="' +
          grpId +
          '" class="mb-10 scroll-mt-28">' +
          '<div class="mb-3 font-display text-[24px] font-bold uppercase leading-none text-kyn-hot">' +
          escapeHtml(grp.label) +
          "</div>" +
          '<div class="border border-line">' +
          grp.items.map(renderItemRow).join("") +
          "</div>" +
          "</div>"
        );
      })
      .join("");
  }

  function getSelectedItems() {
    return ALL_ITEMS.filter(function (item) {
      return (quantities[item.key] || 0) > 0 && item.from != null;
    }).map(function (item) {
      const isShared = item.key.indexOf("bundle-") === 0 || item.key.indexOf("extra-") === 0;
      return {
        key: item.key,
        label: isShared ? item.label : item.label + " (" + item.sport + ")",
        qty: quantities[item.key],
        from: item.from,
      };
    });
  }

  function buildSummaryInnerHtml(variant, selected, totalQty, totalCost) {
    const pieceWord = totalQty === 1 ? "piece" : "pieces";

    if (totalQty === 0) {
      return (
        '<div class="display mb-3 text-[22px] text-bone">Team Budget Builder</div>' +
        '<p class="text-[14px] leading-relaxed text-bone/85">Build a quick starting total before you take the order to a coach, booster board, or parent group. Exact pricing comes back itemized within one business day.</p>' +
        '<div class="mt-5 border-t border-line pt-4 font-display text-[11px] font-bold uppercase tracking-[2px] text-bone/75">No payment · No commitment · 10-piece minimum</div>'
      );
    }

    if (submitStatus === "success") {
      return (
        '<div class="py-6 text-center" role="alert" aria-live="assertive">' +
        '<svg class="check-draw mx-auto mb-5" width="72" height="72" viewBox="0 0 44 44" fill="none" aria-hidden="true">' +
        '<circle cx="22" cy="22" r="18" stroke="var(--color-kyn)" stroke-width="2"></circle>' +
        '<path d="M13 22.5l6 6 12-13" stroke="var(--color-kyn)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"></path>' +
        "</svg>" +
        '<div class="display pop-in text-[34px]">List<br><span class="text-kyn">Sent.</span></div>' +
        '<p class="mx-auto mt-3 max-w-[280px] text-[13.5px] leading-relaxed text-bone">Your exact, itemized quote lands in your inbox within one business day — and your dedicated rep will reach out to talk design ideas and timelines.</p>' +
        '<button type="button" data-action="reset-list" class="btn btn-outline mt-6">Start a New List</button>' +
        "</div>"
      );
    }

    const linesHtml = selected
      .map(function (item) {
        return (
          '<li class="flex items-baseline justify-between gap-4 text-[13.5px] text-bone">' +
          "<span>" +
          item.qty +
          "× " +
          escapeHtml(item.label) +
          "</span>" +
          '<span class="whitespace-nowrap tabular-nums text-bone">$' +
          item.qty * item.from +
          "</span>" +
          "</li>"
        );
      })
      .join("");

    const minWarning =
      totalQty < 10
        ? '<p class="mt-2 text-[12.5px] leading-relaxed text-kyn-hot">Add ' +
          (10 - totalQty) +
          " more " +
          (10 - totalQty === 1 ? "piece" : "pieces") +
          " to reach the 10-piece minimum.</p>"
        : "";

    const summaryString =
      selected
        .map(function (t) {
          return t.qty + "x " + t.label + " (from $" + t.from + " ea)";
        })
        .join("; ") +
      " — " +
      totalQty +
      " " +
      pieceWord +
      " total, starting estimate $" +
      totalCost;

    const errorHtml =
      submitStatus === "error"
        ? '<p role="alert" class="mt-3 text-[12.5px] text-kyn-hot">Something went wrong. Please try again, or email Texleathindustries@gmail.com.</p>'
        : "";

    const sending = submitStatus === "sending";

    return (
      '<div class="display mb-4 text-[22px] text-bone">Your Estimate</div>' +
      '<ul class="space-y-2">' +
      linesHtml +
      "</ul>" +
      '<div class="mt-4 flex items-baseline justify-between border-t border-line pt-4">' +
      '<span class="font-display text-[12px] font-bold uppercase tracking-[2px] text-bone">' +
      totalQty +
      " " +
      pieceWord +
      " · starting at</span>" +
      '<span class="font-display text-[30px] font-bold uppercase leading-none text-kyn-hot">$' +
      totalCost +
      "</span>" +
      "</div>" +
      minWarning +
      '<form class="estimate-quote-form mt-5">' +
      '<input type="checkbox" name="botcheck" class="hidden" tabindex="-1" autocomplete="off"/>' +
      '<input type="hidden" name="estimate" value="' +
      escapeHtml(summaryString) +
      '"/>' +
      '<input type="hidden" name="estimate_total" value="' +
      totalCost +
      '"/>' +
      '<label class="field-label" for="est-name-' +
      variant +
      '">Name *</label>' +
      '<input class="field-input" id="est-name-' +
      variant +
      '" type="text" name="name" placeholder="Your name" required autocomplete="name"/>' +
      '<label class="field-label mt-3 block" for="est-email-' +
      variant +
      '">Email *</label>' +
      '<input class="field-input" id="est-email-' +
      variant +
      '" type="email" name="email" placeholder="your@email.com" required autocomplete="email"/>' +
      '<label class="field-label mt-3 block" for="est-phone-' +
      variant +
      '">Phone (optional)</label>' +
      '<input class="field-input" id="est-phone-' +
      variant +
      '" type="tel" name="phone" placeholder="(555) 000-0000" autocomplete="tel"/>' +
      '<label class="field-label mt-3 block" for="est-msg-' +
      variant +
      '">Message (optional)</label>' +
      '<textarea class="field-input min-h-[80px]" id="est-msg-' +
      variant +
      '" name="message" placeholder="Team colors, sport, deadline — anything that helps us quote it right."></textarea>' +
      errorHtml +
      '<button type="submit" ' +
      (sending ? "disabled " : "") +
      'class="btn btn-primary mt-4 w-full text-center disabled:cursor-not-allowed disabled:opacity-50">' +
      (sending ? "Sending…" : "Send For Exact Quote") +
      "</button>" +
      "</form>" +
      '<button type="button" data-action="clear-list" class="mt-3 block w-full cursor-pointer text-center font-display text-[11px] font-bold uppercase tracking-[2px] text-bone/85 transition-colors hover:text-bone">Clear List</button>' +
      '<p class="mt-4 text-[12px] leading-relaxed text-bone/85">Starting estimate only — decoration method and add-ons affect the final price. No payment, no spam — one email with your real numbers.</p>'
    );
  }

  function renderSummaries() {
    const selected = getSelectedItems();
    const totalQty = selected.reduce(function (sum, item) {
      return sum + item.qty;
    }, 0);
    const totalCost = selected.reduce(function (sum, item) {
      return sum + item.qty * item.from;
    }, 0);
    const pieceWord = totalQty === 1 ? "piece" : "pieces";

    if (summaryDesktop) {
      summaryDesktop.innerHTML = buildSummaryInnerHtml("d", selected, totalQty, totalCost);
    }
    if (summaryMobile) {
      summaryMobile.innerHTML = buildSummaryInnerHtml("s", selected, totalQty, totalCost);
    }

    if (totalQty === 0 && sheetOpen) {
      setSheetOpen(false);
    }

    if (mobileBar && mobileBarTitle && mobileBarAction) {
      const showMobileBar = totalQty > 0 && !sheetOpen;
      document.body.classList.toggle("has-mobile-estimate-bar", showMobileBar);
      if (showMobileBar) {
        mobileBar.classList.remove("hidden");
        mobileBar.classList.add("flex");
      } else {
        mobileBar.classList.add("hidden");
        mobileBar.classList.remove("flex");
      }

      if (submitStatus === "success") {
        mobileBarTitle.innerHTML = "List sent ✓";
        mobileBarAction.textContent = "View ↑";
      } else {
        mobileBarTitle.innerHTML =
          totalQty +
          " " +
          pieceWord +
          ' · from <span class="text-kyn-hot">$' +
          totalCost +
          "</span>";
        mobileBarAction.textContent = "Review & Send ↑";
      }

      if (mobileBarMin) {
        if (submitStatus !== "success" && totalQty > 0 && totalQty < 10) {
          mobileBarMin.classList.remove("hidden");
          mobileBarMin.innerHTML =
            '<span class="sr-only">. </span>' + (10 - totalQty) + " more to reach the minimum";
        } else {
          mobileBarMin.classList.add("hidden");
        }
      }
    }
  }

  function setSheetOpen(open) {
    sheetOpen = open;
    if (mobileSheetBackdrop) {
      mobileSheetBackdrop.classList.toggle("hidden", !open);
    }
    if (mobileSheet) {
      mobileSheet.classList.toggle("hidden", !open);
    }
    if (mobileBar) {
      mobileBar.setAttribute("aria-expanded", open ? "true" : "false");
    }
    renderSummaries();
  }

  function setQty(key, nextQty) {
    if (submitStatus === "success") {
      submitStatus = "idle";
    }
    const clamped = Math.max(0, Math.min(999, nextQty || 0));
    if (clamped === 0) {
      delete quantities[key];
    } else {
      quantities[key] = clamped;
    }
    renderSummaries();
  }

  // Event listeners
  if (sportTabsWrap) {
    sportTabsWrap.addEventListener("click", function (e) {
      const btn = e.target.closest("button[data-sport]");
      if (!btn) return;
      activeSport = btn.getAttribute("data-sport");
      renderStartingCard();
      renderSportTabs();
      renderGroups();
    });
  }

  if (filterInput) {
    filterInput.addEventListener("input", function () {
      searchQuery = filterInput.value || "";
      renderStartingCard();
      renderSportTabs();
      renderGroups();
    });
  }

  if (groupsContainer) {
    groupsContainer.addEventListener("click", function (e) {
      const btn = e.target.closest("button[data-action]");
      if (!btn) return;
      const key = btn.getAttribute("data-key");
      const action = btn.getAttribute("data-action");
      const delta = action === "inc" ? 1 : -1;
      const nextQty = Math.max(0, Math.min(999, (quantities[key] || 0) + delta));
      setQty(key, nextQty);
      const input = groupsContainer.querySelector('input[data-key="' + CSS.escape(key) + '"]');
      if (input) {
        input.value = nextQty > 0 ? String(nextQty) : "";
      }
    });

    groupsContainer.addEventListener("input", function (e) {
      const input = e.target.closest("input[data-key]");
      if (!input) return;
      const key = input.getAttribute("data-key");
      const cleaned = input.value.replace(/\D/g, "");
      const parsed = Math.max(0, Math.min(999, parseInt(cleaned, 10) || 0));
      input.value = parsed > 0 ? String(parsed) : "";
      setQty(key, parsed);
    });
  }

  function bindSummaryContainer(container) {
    if (!container) return;
    container.addEventListener("click", function (e) {
      const btn = e.target.closest("button[data-action]");
      if (!btn) return;
      const action = btn.getAttribute("data-action");
      if (action === "clear-list") {
        quantities = {};
        submitStatus = "idle";
        renderGroups();
        renderSummaries();
      } else if (action === "reset-list") {
        quantities = {};
        submitStatus = "idle";
        renderGroups();
        renderSummaries();
      }
    });

    container.addEventListener("submit", async function (e) {
      const form = e.target.closest(".estimate-quote-form");
      if (!form) return;
      e.preventDefault();
      if (form.botcheck && form.botcheck.checked) return;

      const payload = {
        name: (form.name.value || "").trim(),
        email: (form.email.value || "").trim(),
        phone: (form.phone.value || "").trim(),
        message: (form.message.value || "").trim(),
        estimate: form.estimate.value,
        estimate_total: parseFloat(form.estimate_total.value || "0") || 0,
      };

      submitStatus = "sending";
      renderSummaries();

      try {
        const res = await fetch("/api/estimate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
        if (!res.ok) throw new Error("Request failed");
        submitStatus = "success";
      } catch (_err) {
        submitStatus = "error";
      }
      renderSummaries();
    });
  }

  bindSummaryContainer(summaryDesktop);
  bindSummaryContainer(summaryMobile);

  if (mobileBar) {
    mobileBar.addEventListener("click", function () {
      setSheetOpen(true);
    });
  }
  if (mobileSheetBackdrop) {
    mobileSheetBackdrop.addEventListener("click", function () {
      setSheetOpen(false);
    });
  }
  if (mobileSheetClose) {
    mobileSheetClose.addEventListener("click", function () {
      setSheetOpen(false);
    });
  }

  // FAQ Accordions (matches Pricing.js smooth CSS grid-template-rows animation)
  document.querySelectorAll(".faq-accordion-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      const expanded = btn.getAttribute("aria-expanded") === "true";
      const next = !expanded;
      btn.setAttribute("aria-expanded", next ? "true" : "false");
      const icon = btn.querySelector("svg");
      if (icon) icon.classList.toggle("rotate-180", next);
      const panel = btn.nextElementSibling;
      if (panel) {
        panel.style.gridTemplateRows = next ? "1fr" : "0fr";
      }
    });
  });

  renderStartingCard();
  renderSportTabs();
  renderSummaries();
});
