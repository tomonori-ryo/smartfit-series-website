(function () {
  var STORAGE_KEY = "smartfit-lang";
  var DEFAULT_LANG = "ja";

  function getPreferredLang() {
    var params = new URLSearchParams(window.location.search);
    var fromQuery = params.get("lang");
    if (fromQuery === "en" || fromQuery === "ja") {
      return fromQuery;
    }

    var stored = localStorage.getItem(STORAGE_KEY);
    if (stored === "en" || stored === "ja") {
      return stored;
    }

    return DEFAULT_LANG;
  }

  function setLang(lang) {
    document.documentElement.lang = lang;
    document.body.dataset.lang = lang;
    localStorage.setItem(STORAGE_KEY, lang);

    document.querySelectorAll("[data-lang-panel]").forEach(function (panel) {
      var isActive = panel.getAttribute("data-lang-panel") === lang;
      panel.hidden = !isActive;
    });

    document.querySelectorAll(".lang-toggle__btn").forEach(function (btn) {
      var active = btn.getAttribute("data-lang") === lang;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-pressed", active ? "true" : "false");
    });
  }

  function initLangToggle() {
    var toggle = document.querySelector(".lang-toggle");
    if (!toggle) {
      return;
    }

    toggle.addEventListener("click", function (event) {
      var btn = event.target.closest("[data-lang]");
      if (!btn) {
        return;
      }
      setLang(btn.getAttribute("data-lang"));
    });

    setLang(getPreferredLang());
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initLangToggle);
  } else {
    initLangToggle();
  }
})();
