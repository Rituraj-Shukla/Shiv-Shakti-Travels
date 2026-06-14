/* Shiv Shakti — motion layer
   - scroll reveal with per-parent stagger
   - count-up for stat numbers
   - top scroll-progress bar
   - subtle hover lift on cards, float on decorative blobs
   Graceful: if anything is unsupported, content stays fully visible. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function ready(fn) {
    if (document.readyState !== "loading") fn();
    else document.addEventListener("DOMContentLoaded", fn);
  }

  ready(function () {
    /* ---------- mobile nav toggle ---------- */
    var mb = document.getElementById("ss-menu-btn");
    var mm = document.getElementById("ss-mobile-menu");
    if (mb && mm) {
      mb.addEventListener("click", function () {
        mm.classList.toggle("hidden");
        mb.querySelector(".material-symbols-outlined").textContent =
          mm.classList.contains("hidden") ? "menu" : "close";
      });
    }

    /* ---------- fleet class filter ---------- */
    var fleet = document.querySelector("[data-ss-fleet]");
    if (fleet) {
      var chips = fleet.querySelectorAll(".ss-chip");
      var cars = fleet.querySelectorAll(".ss-car");
      var empty = fleet.querySelector("[data-ss-empty]");
      var ON = ["bg-primary", "text-white", "border-primary"];
      var OFF = ["bg-surface-container-lowest", "text-primary", "border-outline-variant", "hover:border-secondary"];
      function setChip(btn, on) {
        (on ? OFF : ON).forEach(function (c) { btn.classList.remove(c); });
        (on ? ON : OFF).forEach(function (c) { btn.classList.add(c); });
      }
      chips.forEach(function (btn) {
        btn.addEventListener("click", function () {
          var f = btn.getAttribute("data-ss-filter");
          chips.forEach(function (b) { setChip(b, b === btn); });
          var shown = 0;
          cars.forEach(function (car) {
            var match = f === "all" || car.getAttribute("data-ss-class") === f;
            car.style.display = match ? "" : "none";
            if (match) { shown++; car.classList.remove("in"); void car.offsetWidth; car.classList.add("in"); }
          });
          if (empty) empty.classList.toggle("hidden", shown > 0);
        });
      });
    }

    /* ---------- scroll progress bar ---------- */
    if (!reduce) {
      var bar = document.createElement("div");
      bar.id = "ss-progress";
      document.body.appendChild(bar);
      var onScroll = function () {
        var h = document.documentElement;
        var max = h.scrollHeight - h.clientHeight;
        bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
      };
      window.addEventListener("scroll", onScroll, { passive: true });
      onScroll();
    }

    /* ---------- decorative floats + card lift ---------- */
    document.querySelectorAll('[class*="blur-3xl"]').forEach(function (el) {
      el.classList.add("ss-float");
    });
    // cards = rounded bordered blocks inside sections
    document.querySelectorAll(
      'main section [class*="rounded-3xl"], main section [class*="rounded-2xl"]'
    ).forEach(function (el) {
      if (el.querySelector("form")) return;        // skip big form panels
      if (el.closest("[class*='rounded-[48px]']") === el) return;
      el.classList.add("ss-lift");
    });

    /* ---------- scroll reveal ---------- */
    var CANDIDATES =
      "main section > div, main section > div > div, .grid > *, main section h1, " +
      "main section h2, main section h3, main section > p, main section img, " +
      "main section form, footer .grid > div";

    var nodes = Array.prototype.slice.call(document.querySelectorAll(CANDIDATES));
    var targets = [];
    nodes.forEach(function (el) {
      // skip if an ancestor is already a reveal target (avoid nested double-fade)
      var p = el.parentElement;
      while (p) {
        if (p.classList && p.classList.contains("reveal")) return;
        p = p.parentElement;
      }
      el.classList.add("reveal");
      // direction variety based on grid column position / element type
      var idx = Array.prototype.indexOf.call(el.parentElement.children, el);
      el.dataset.ssIndex = idx;
      if (el.tagName === "IMG") el.classList.add("reveal--zoom");
      targets.push(el);
    });

    function show(el) {
      var idx = parseInt(el.dataset.ssIndex || "0", 10);
      el.style.transitionDelay = Math.min(idx, 6) * 80 + "ms";
      el.classList.add("in");
    }

    if (reduce || !("IntersectionObserver" in window)) {
      targets.forEach(function (el) { el.classList.add("in"); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { show(e.target); io.unobserve(e.target); }
        });
      }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
      targets.forEach(function (el) { io.observe(el); });
      // safety: force-reveal anything still hidden after 4s
      setTimeout(function () {
        targets.forEach(function (el) { if (!el.classList.contains("in")) el.classList.add("in"); });
      }, 4000);
    }

    /* ---------- count-up for stat numbers ---------- */
    if (!reduce && "IntersectionObserver" in window) {
      var stats = [];
      document.querySelectorAll("main section *, footer *").forEach(function (el) {
        if (el.children.length) return;            // leaf only
        var t = el.textContent.trim();
        var m = t.match(/^(\d{1,4})(k)?(\+|%)?$/i); // 15+, 500k+, 200+, 10k+, 100, 50%
        if (!m) return;
        var n = parseInt(m[1], 10);
        if (n < 5) return;                          // ignore tiny numbers
        el.dataset.ssTo = n;
        el.dataset.ssSuf = (m[2] || "") + (m[3] || "");
        el.textContent = "0" + el.dataset.ssSuf;
        stats.push(el);
      });

      var cio = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          var el = e.target; cio.unobserve(el);
          var to = parseInt(el.dataset.ssTo, 10), suf = el.dataset.ssSuf, t0 = null, dur = 1400;
          function step(ts) {
            if (!t0) t0 = ts;
            var p = Math.min((ts - t0) / dur, 1);
            var eased = 1 - Math.pow(1 - p, 3);
            el.textContent = Math.round(to * eased) + suf;
            if (p < 1) requestAnimationFrame(step);
          }
          requestAnimationFrame(step);
        });
      }, { threshold: 0.6 });
      stats.forEach(function (el) { cio.observe(el); });
    }
  });
})();
