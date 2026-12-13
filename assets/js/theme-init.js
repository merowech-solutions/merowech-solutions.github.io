(function () {
  try {
    var savedTheme = localStorage.getItem("mw-theme");
    if (savedTheme === "light" || savedTheme === "dark") {
      document.documentElement.setAttribute("data-theme", savedTheme);
    }
    if (document.documentElement.hasAttribute("data-root-entry")) {
      var savedLang = localStorage.getItem("mw-lang");
      window.location.replace(savedLang === "de" ? "/de/" : "/en/");
    }
  } catch (_) {
    if (document.documentElement.hasAttribute("data-root-entry")) {
      window.location.replace("/en/");
    }
  }
})();
