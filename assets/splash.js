/* Shiv Shakti — multilingual greeting intro (home page only).
   Vanilla, ~2KB, no dependencies. Plays once per browser session. */
(function () {
  "use strict";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduce) return;

  // Show ONLY on a genuine browser refresh (Ctrl+R / F5 / reload button) — on any page.
  // Plain link navigation between pages must NOT trigger it.
  var navEntry = (performance.getEntriesByType && performance.getEntriesByType("navigation")[0]) || null;
  var isReload = navEntry
    ? navEntry.type === "reload"
    : (performance.navigation && performance.navigation.type === 1);
  if (!isReload) return;

  // greetings — Namaste first, then a quick world tour, kept short & snappy
  var GREETS = ["नमस्ते", "Hello", "ਸਤ ਸ੍ਰੀ ਅਕਾਲ", "নমস্কার", "வணக்கம்", "નમસ્તે"];
  var EACH = 250;   // ms each greeting is shown
  var BRAND_HOLD = 850;

  var root = document.documentElement;
  function build() {
    root.classList.add("ss-lock");
    document.body && document.body.classList.add("ss-lock");

    var ov = document.createElement("div");
    ov.id = "ss-splash";
    var greet = document.createElement("div");
    greet.className = "ss-greet";
    var brand = document.createElement("div");
    brand.className = "ss-brand";
    brand.innerHTML =
      '<div class="ss-brand-main">Shiv <b>Shakti</b></div>' +
      '<div class="ss-brand-sub">Tours &amp; Travels</div>' +
      '<div class="ss-rule"></div>';
    ov.appendChild(greet);
    ov.appendChild(brand);
    document.body.appendChild(ov);

    var i = 0;
    function cycle() {
      if (i >= GREETS.length) { showBrand(); return; }
      greet.textContent = GREETS[i];
      greet.classList.add("ss-show");
      setTimeout(function () {
        greet.classList.remove("ss-show");
        i++;
        setTimeout(cycle, 120);
      }, EACH);
    }
    function showBrand() {
      greet.style.display = "none";
      // force reflow so transition runs
      void brand.offsetWidth;
      brand.classList.add("ss-show");
      setTimeout(close, BRAND_HOLD);
    }
    function close() {
      ov.classList.add("ss-out");
      root.classList.remove("ss-lock");
      document.body.classList.remove("ss-lock");
      try { sessionStorage.setItem("ss_splash_seen", "1"); } catch (e) {}
      setTimeout(function () { ov.parentNode && ov.parentNode.removeChild(ov); }, 600);
    }
    setTimeout(cycle, 180);
    // hard safety: never trap the user
    setTimeout(function () { if (document.getElementById("ss-splash")) close(); }, 6000);
  }

  if (document.body) build();
  else document.addEventListener("DOMContentLoaded", build);
})();
