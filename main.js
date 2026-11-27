/* OSL Consulting — shared behaviour.
   Pages are pre-rendered per language by build-i18n.py, so no translation happens here. */
(function () {
  document.addEventListener("DOMContentLoaded", function () {
    // mobile nav
    var burger = document.querySelector(".hamburger");
    var links = document.querySelector(".nav-links");
    if (burger && links) {
      burger.addEventListener("click", function () {
        var open = links.classList.toggle("open");
        burger.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }

    // WhatsApp button: on the homepage, keep it out of the way until the hero has been scrolled past
    var fab = document.querySelector(".wa-float");
    var trust = document.querySelector(".trustbar");
    if (fab && trust) {
      var check = function () {
        var past = trust.getBoundingClientRect().bottom < 0;
        fab.classList.toggle("wa-hidden", !past);
      };
      check();
      window.addEventListener("scroll", check, { passive: true });
    }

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
