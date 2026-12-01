(function () {
  "use strict";

  var root = document.documentElement;
  var BASE = root.getAttribute("data-base") || "";
  var locale = root.getAttribute("data-locale") || "zh-Hant";
  var emptyMsg = root.getAttribute("data-search-empty") || "";
  var KEY = "dow4-guides-locale";

  document.querySelectorAll("[data-set-locale]").forEach(function (a) {
    a.addEventListener("click", function () {
      try {
        localStorage.setItem(KEY, a.getAttribute("data-set-locale"));
      } catch (err) { /* private mode */ }
    });
  });

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  document.querySelectorAll("details.acc > summary").forEach(function (summary) {
    var el = summary.parentElement;
    var panel = el.querySelector(":scope > .acc-panel");
    if (!panel) return;
    summary.addEventListener("click", function (e) {
      if (reduce) return;
      e.preventDefault();
      if (el.open) {
        panel.style.maxHeight = panel.scrollHeight + "px";
        requestAnimationFrame(function () {
          panel.style.maxHeight = "0px";
        });
        var onEnd = function (ev) {
          if (ev.propertyName !== "max-height") return;
          el.open = false;
          panel.style.maxHeight = "";
          panel.removeEventListener("transitionend", onEnd);
        };
        panel.addEventListener("transitionend", onEnd);
      } else {
        el.open = true;
        panel.style.maxHeight = "0px";
        requestAnimationFrame(function () {
          panel.style.maxHeight = panel.scrollHeight + "px";
        });
        var onOpen = function (ev) {
          if (ev.propertyName !== "max-height") return;
          panel.style.maxHeight = "none";
          panel.removeEventListener("transitionend", onOpen);
        };
        panel.addEventListener("transitionend", onOpen);
      }
    });
  });

  document.querySelectorAll("[data-acc-nav]").forEach(function (nav) {
    nav.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
      var sums = Array.prototype.slice.call(nav.querySelectorAll(":scope > details.acc > summary"));
      var i = sums.indexOf(document.activeElement);
      if (i < 0) return;
      e.preventDefault();
      var n = e.key === "ArrowDown" ? (i + 1) % sums.length : (i - 1 + sums.length) % sums.length;
      sums[n].focus();
    });
  });

  var drawer = document.getElementById("drawer");
  var toggle = document.querySelector(".menu-toggle");
  var closeBtn = drawer ? drawer.querySelector(".drawer-close") : null;
  function setDrawer(open) {
    if (!drawer || !toggle) return;
    drawer.hidden = !open;
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.style.overflow = open ? "hidden" : "";
    if (open && closeBtn) closeBtn.focus();
    if (!open) toggle.focus();
  }
  if (toggle && drawer) {
    toggle.addEventListener("click", function () {
      setDrawer(drawer.hidden);
    });
    drawer.querySelectorAll("[data-close]").forEach(function (el) {
      el.addEventListener("click", function () { setDrawer(false); });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && drawer && !drawer.hidden) setDrawer(false);
    });
  }

  var input = document.getElementById("q");
  var results = document.getElementById("search-results");
  if (!input || !results) return;

  var index = null;
  var loading = null;
  var active = -1;
  var current = [];

  function load() {
    if (index) return Promise.resolve(index);
    if (loading) return loading;
    loading = fetch(BASE + "/assets/search-index.json")
      .then(function (r) { return r.json(); })
      .then(function (data) { index = data; return data; });
    return loading;
  }

  function termsOf(q) {
    return q.toLowerCase().split(/\s+/).filter(Boolean);
  }

  function score(entry, terms) {
    var title = (entry.title || "").toLowerCase();
    var heads = (entry.headings || []).join("\n").toLowerCase();
    var text = (entry.text || "").toLowerCase();
    var hay = title + "\n" + heads + "\n" + text;
    var s = 0;
    for (var i = 0; i < terms.length; i++) {
      var t = terms[i];
      if (hay.indexOf(t) === -1) return 0;
      if (title.indexOf(t) !== -1) s += 12;
      else if (heads.indexOf(t) !== -1) s += 5;
      else s += 1;
    }
    if (entry.locale === locale) s += 6;
    return s;
  }

  function render(items, q) {
    results.innerHTML = "";
    active = -1;
    current = items;
    if (!q) {
      results.hidden = true;
      input.setAttribute("aria-expanded", "false");
      return;
    }
    results.hidden = false;
    input.setAttribute("aria-expanded", "true");
    if (!items.length) {
      var li = document.createElement("li");
      li.className = "r-meta";
      li.textContent = emptyMsg;
      li.setAttribute("role", "presentation");
      results.appendChild(li);
      return;
    }
    items.forEach(function (entry, idx) {
      var li = document.createElement("li");
      li.setAttribute("role", "presentation");
      var a = document.createElement("a");
      a.href = entry.url;
      a.id = "sr-" + idx;
      a.setAttribute("role", "option");
      var title = document.createElement("span");
      title.className = "r-title";
      title.textContent = entry.title;
      var meta = document.createElement("span");
      meta.className = "r-meta";
      meta.textContent = (entry.locale || "") + (entry.group ? " · " + entry.group : "");
      a.appendChild(title);
      a.appendChild(meta);
      li.appendChild(a);
      results.appendChild(li);
    });
  }

  function highlight(idx) {
    var links = results.querySelectorAll("a");
    links.forEach(function (a, i) {
      a.setAttribute("aria-selected", i === idx ? "true" : "false");
    });
    if (links[idx]) {
      input.setAttribute("aria-activedescendant", links[idx].id);
      links[idx].scrollIntoView({ block: "nearest" });
    } else {
      input.removeAttribute("aria-activedescendant");
    }
  }

  var timer = 0;
  input.addEventListener("input", function () {
    var q = input.value.trim();
    window.clearTimeout(timer);
    timer = window.setTimeout(function () {
      var terms = termsOf(q);
      if (!terms.length) {
        render([], "");
        return;
      }
      load().then(function (data) {
        var ranked = data
          .map(function (entry) { return { entry: entry, s: score(entry, terms) }; })
          .filter(function (row) { return row.s > 0; })
          .sort(function (a, b) { return b.s - a.s; })
          .slice(0, 12)
          .map(function (row) { return row.entry; });
        render(ranked, q);
      }).catch(function () {
        render([], q);
      });
    }, 80);
  });

  input.addEventListener("keydown", function (e) {
    var links = results.querySelectorAll("a");
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      if (!links.length) return;
      e.preventDefault();
      if (e.key === "ArrowDown") active = (active + 1) % links.length;
      else active = (active - 1 + links.length) % links.length;
      highlight(active);
    } else if (e.key === "Enter") {
      if (active >= 0 && links[active]) {
        e.preventDefault();
        window.location.href = links[active].href;
      }
    } else if (e.key === "Escape") {
      results.hidden = true;
      input.setAttribute("aria-expanded", "false");
    }
  });

  document.addEventListener("click", function (e) {
    if (!results.hidden && e.target !== input && !results.contains(e.target)) {
      results.hidden = true;
      input.setAttribute("aria-expanded", "false");
    }
  });
})();
