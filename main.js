/* OSL Consulting — shared behaviour */
(function () {
  var LANGS = ["en", "ms", "zh"];
  var HTML_LANG = { en: "en", ms: "ms", zh: "zh-CN" };

  function currentLang() {
    try {
      var saved = localStorage.getItem("osl-lang");
      if (saved && LANGS.indexOf(saved) !== -1) return saved;
    } catch (e) {}
    return "en";
  }

  function applyLang(lang) {
    if (typeof I18N === "undefined") return;
    var dict = I18N[lang] || I18N.en;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      if (dict[key] !== undefined) el.innerHTML = dict[key];
    });
    document.querySelectorAll("[data-i18n-ph]").forEach(function (el) {
      var key = el.getAttribute("data-i18n-ph");
      if (dict[key] !== undefined) el.setAttribute("placeholder", dict[key]);
    });

    document.documentElement.lang = HTML_LANG[lang];
    document.querySelectorAll(".lang-switch button").forEach(function (b) {
      b.classList.toggle("active", b.getAttribute("data-lang") === lang);
    });
    try { localStorage.setItem("osl-lang", lang); } catch (e) {}
  }

  document.addEventListener("DOMContentLoaded", function () {
    // language switch
    document.querySelectorAll(".lang-switch button").forEach(function (b) {
      b.addEventListener("click", function () {
        applyLang(b.getAttribute("data-lang"));
      });
    });
    applyLang(currentLang());

    // mobile nav
    var burger = document.querySelector(".hamburger");
    var links = document.querySelector(".nav-links");
    if (burger && links) {
      burger.addEventListener("click", function () {
        links.classList.toggle("open");
      });
    }

    // active nav link
    var path = location.pathname.split("/").pop() || "index.html";
    document.querySelectorAll(".nav-links a").forEach(function (a) {
      var href = a.getAttribute("href");
      if (href === path) a.classList.add("active");
    });

    // contact form success message (after FormSubmit redirect)
    if (location.search.indexOf("sent=1") !== -1) {
      var ok = document.querySelector(".form-success");
      if (ok) {
        ok.style.display = "block";
        ok.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    }
  });
})();
