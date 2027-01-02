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
    var closeTimer = 0;
    var openTimer = 0;
    function finishClose() {
      window.clearTimeout(closeTimer);
      panel.removeEventListener("transitionend", onEnd);
      el.open = false;
      panel.style.maxHeight = "";
    }
    function onEnd(ev) {
      if (ev.propertyName !== "max-height") return;
      finishClose();
    }
    function finishOpen() {
      window.clearTimeout(openTimer);
      panel.removeEventListener("transitionend", onOpen);
      panel.style.maxHeight = "none";
    }
    function onOpen(ev) {
      if (ev.propertyName !== "max-height") return;
      finishOpen();
    }
    summary.addEventListener("click", function (e) {
      if (reduce) return;
      e.preventDefault();
      window.clearTimeout(closeTimer);
      window.clearTimeout(openTimer);
      panel.removeEventListener("transitionend", onEnd);
      panel.removeEventListener("transitionend", onOpen);
      if (el.open) {
        panel.style.maxHeight = panel.scrollHeight + "px";
        void panel.offsetHeight;
        panel.style.maxHeight = "0px";
        panel.addEventListener("transitionend", onEnd);
        closeTimer = window.setTimeout(finishClose, 500);
      } else {
        el.open = true;
        panel.style.maxHeight = "0px";
        void panel.offsetHeight;
        panel.style.maxHeight = panel.scrollHeight + "px";
        panel.addEventListener("transitionend", onOpen);
        openTimer = window.setTimeout(finishOpen, 500);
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
  function drawerFocusables(panel) {
    return Array.prototype.slice.call(panel.querySelectorAll(
      "a[href], button:not([disabled]), summary, input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex='-1'])"
    )).filter(function (el) {
      return !el.hasAttribute("disabled") && (el.offsetWidth > 0 || el.offsetHeight > 0 || el.getClientRects().length > 0);
    });
  }
  if (toggle && drawer) {
    toggle.addEventListener("click", function () {
      setDrawer(drawer.hidden);
    });
    drawer.querySelectorAll("[data-close], a[href*='#']").forEach(function (el) {
      el.addEventListener("click", function () { setDrawer(false); });
    });
    document.addEventListener("keydown", function (e) {
      if (!drawer || drawer.hidden) return;
      if (e.key === "Escape") {
        setDrawer(false);
        return;
      }
      if (e.key !== "Tab") return;
      var panel = drawer.querySelector(".drawer-panel");
      if (!panel) return;
      var nodes = drawerFocusables(panel);
      if (!nodes.length) {
        e.preventDefault();
        return;
      }
      var first = nodes[0];
      var last = nodes[nodes.length - 1];
      var activeEl = document.activeElement;
      if (e.shiftKey && (activeEl === first || !panel.contains(activeEl))) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && (activeEl === last || !panel.contains(activeEl))) {
        e.preventDefault();
        first.focus();
      }
    });
  }

  var input = document.getElementById("q");
  var results = document.getElementById("search-results");
  if (!input || !results) return;

  var index = null;
  var loading = null;
  var active = -1;
  var timer = 0;
  var searchVersion = 0;

  function load() {
    if (index) return Promise.resolve(index);
    if (loading) return loading;
    var primary = BASE + "/assets/search-index-" + locale + ".json";
    var fallback = BASE + "/assets/search-index.json";
    function pull(url) {
      return fetch(url).then(function (r) {
        if (r.status === 404) return null;
        if (!r.ok) throw new Error("search");
        return r.json();
      });
    }
    loading = pull(primary).then(function (data) {
      if (data) return data;
      return pull(fallback).then(function (fb) {
        if (!fb) throw new Error("search");
        return fb;
      });
    }).then(function (data) {
      data.forEach(function (entry) {
        entry._title = (entry.title || "").toLowerCase();
        entry._heads = (entry.headings || []).join("\n").toLowerCase();
        entry._text = (entry.text || "").toLowerCase();
        entry._hay = entry._title + "\n" + entry._heads + "\n" + entry._text;
      });
      index = data;
      return data;
    }).catch(function (err) {
      loading = null;
      throw err;
    });
    return loading;
  }

  function termsOf(q) {
    return q.toLowerCase().split(/\s+/).filter(Boolean);
  }

  function score(entry, terms) {
    var title = entry._title;
    var heads = entry._heads;
    var hay = entry._hay;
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

  function render(items) {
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
      meta.textContent = (entry.locale || "") + (entry.group ? " · " + entry.group : "") + (entry.page && entry.page !== entry.title ? " · " + entry.page : "");
      a.appendChild(title);
      a.appendChild(meta);
      li.appendChild(a);
      results.appendChild(li);
    });
  }

  function closeResults() {
    window.clearTimeout(timer);
    timer = 0;
    searchVersion++;
    results.hidden = true;
    results.innerHTML = "";
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
    active = -1;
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

  input.addEventListener("input", function () {
    closeResults();
    var terms = termsOf(input.value);
    if (!terms.length) return;
    var version = searchVersion;
    timer = window.setTimeout(function () {
      load().then(function (data) {
        if (version !== searchVersion) return;
        var ranked = data
          .map(function (entry) { return { entry: entry, s: score(entry, terms) }; })
          .filter(function (row) { return row.s > 0; });
        var best = {};
        var plain = [];
        ranked.forEach(function (row) {
          if (!row.entry.cluster) {
            plain.push(row);
            return;
          }
          var key = row.entry.cluster;
          var prev = best[key];
          var rowHash = String(row.entry.url || "").indexOf("#") !== -1;
          var prevHash = prev && String(prev.entry.url || "").indexOf("#") !== -1;
          if (!prev || row.s > prev.s || (row.s === prev.s && prevHash && !rowHash)) {
            best[key] = row;
          }
        });
        Object.keys(best).forEach(function (key) { plain.push(best[key]); });
        var top = plain
          .sort(function (a, b) { return b.s - a.s; })
          .slice(0, 12)
          .map(function (row) { return row.entry; });
        render(top);
      }).catch(function () {
        if (version === searchVersion) render([]);
      });
    }, 80);
  });

  input.addEventListener("keydown", function (e) {
    // Arrows, Enter and Escape belong to the input method while it is composing.
    if (e.isComposing || e.keyCode === 229) return;
    var links = results.querySelectorAll("a");
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      if (!links.length) return;
      e.preventDefault();
      if (e.key === "ArrowDown") active = (active + 1) % links.length;
      else active = active <= 0 ? links.length - 1 : active - 1;
      highlight(active);
    } else if (e.key === "Enter") {
      // The field advertises a search key, so Enter alone opens the best match.
      var chosen = links[active >= 0 ? active : 0];
      if (chosen) {
        e.preventDefault();
        var href = chosen.href;
        closeResults();
        window.location.href = href;
      }
    } else if (e.key === "Escape") {
      closeResults();
    }
  });

  // A same-page anchor does not reload, so the list has to be dismissed here.
  results.addEventListener("click", function (e) {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    if (e.target.closest && e.target.closest("a")) closeResults();
  });

  document.addEventListener("click", function (e) {
    if ((timer || !results.hidden) && e.target !== input && !results.contains(e.target)) {
      closeResults();
    }
  });
})();

(function () {
  "use strict";
  var dataEl = document.getElementById("term-glossary");
  if (!dataEl) return;
  var root = document.documentElement;
  var BASE = root.getAttribute("data-base") || "";
  var locale = root.getAttribute("data-locale") || "";
  if (locale === "en") return;
  var data;
  try { data = JSON.parse(dataEl.textContent || ""); } catch (err) { return; }
  var terms = (data.terms || []).slice().sort(function (a, b) { return b.en.length - a.en.length; });
  var content = document.getElementById("content");
  if (!content || !terms.length) return;
  var coarse = window.matchMedia("(hover: none), (pointer: coarse)").matches;
  var pop = document.createElement("div");
  pop.className = "term-pop";
  pop.hidden = true;
  pop.setAttribute("role", "dialog");
  document.body.appendChild(pop);
  var current = null;
  var closeTimer = 0;

  function skip(el) {
    if (!el || el.nodeType !== 1) return false;
    var tag = el.tagName;
    if (/^H[1-6]$/.test(tag) || tag === "A" || tag === "CODE" || tag === "PRE" || tag === "SCRIPT" || tag === "STYLE" || tag === "BUTTON" || tag === "INPUT" || tag === "TEXTAREA" || tag === "FOOTER" || tag === "HEADER" || tag === "SUMMARY") return true;
    return el.classList.contains("sources-note") || el.classList.contains("cite") || el.classList.contains("term") || el.classList.contains("src-list") || el.classList.contains("term-pop") || el.classList.contains("banner") || el.classList.contains("flow-wrap") || el.classList.contains("chart") || el.classList.contains("official-panel") || el.classList.contains("site-footer") || el.classList.contains("sidebar") || el.classList.contains("drawer") || el.classList.contains("breadcrumbs") || el.classList.contains("related-block") || el.classList.contains("pager") || el.classList.contains("codex-filters");
  }

  function boundary(text, index, length) {
    var before = index > 0 ? text.charAt(index - 1) : "";
    var after = text.charAt(index + length) || "";
    return !/[A-Za-z0-9]/.test(before) && !/[A-Za-z0-9]/.test(after);
  }

  function nextMatch(text) {
    var found = null;
    terms.forEach(function (term) {
      var needle = term.en || "";
      var folded = needle.toLowerCase();
      var length = needle.length;
      if (!length) return;
      var last = text.length - length;
      for (var i = 0; i <= last; i++) {
        if (text.slice(i, i + length).toLowerCase() !== folded) continue;
        if (!boundary(text, i, length)) continue;
        if (!found || i < found.idx || (i === found.idx && length > found.term.en.length)) {
          found = { idx: i, length: length, term: term };
        }
        return;
      }
    });
    return found;
  }

  function wrapText(node) {
    var value = node.nodeValue || "";
    var found = nextMatch(value);
    if (!found) return;
    var length = found.length || found.term.en.length;
    var rest = found.idx > 0 ? node.splitText(found.idx) : node;
    var tail = rest.splitText(length);
    if (found.term.mark && found.term.forms && found.term.forms.length) {
      var span = document.createElement("span");
      span.className = "term";
      span.tabIndex = 0;
      span.setAttribute("role", "button");
      span.setAttribute("aria-expanded", "false");
      span.setAttribute("aria-haspopup", "dialog");
      span.dataset.en = found.term.en;
      span.textContent = rest.nodeValue;
      rest.parentNode.replaceChild(span, rest);
    }
    if (tail && tail.nodeValue) wrapText(tail);
  }

  function walk(el) {
    Array.prototype.slice.call(el.childNodes).forEach(function (kid) {
      if (kid.nodeType === 3) wrapText(kid);
      else if (kid.nodeType === 1 && !skip(kid)) walk(kid);
    });
  }
  walk(content);

  function termData(en) {
    for (var i = 0; i < terms.length; i++) if (terms[i].en === en) return terms[i];
    return null;
  }

  var popScrollBound = false;
  var popScrollTick = false;
  function onPopScroll() {
    if (popScrollTick || pop.hidden) return;
    popScrollTick = true;
    window.requestAnimationFrame(function () {
      popScrollTick = false;
      if (!pop.hidden) place();
    });
  }
  function bindPopScroll() {
    if (popScrollBound) return;
    popScrollBound = true;
    window.addEventListener("scroll", onPopScroll, true);
  }
  function unbindPopScroll() {
    if (!popScrollBound) return;
    popScrollBound = false;
    window.removeEventListener("scroll", onPopScroll, true);
  }

  var quietFocus = false;
  // Returning focus to a term after dismissal must not reopen its popover.
  function refocus(el) {
    quietFocus = true;
    try { el.focus(); } finally { quietFocus = false; }
  }

  function closePop() {
    window.clearTimeout(closeTimer);
    pop.hidden = true;
    pop.textContent = "";
    if (current) current.setAttribute("aria-expanded", "false");
    current = null;
    unbindPopScroll();
  }

  function overlaps(top, left, width, height, zone) {
    if (!zone || zone.width < 1 || zone.height < 1) return false;
    var right = left + width;
    var bottom = top + height;
    return !(right <= zone.left || left >= zone.right || bottom <= zone.top || top >= zone.bottom);
  }

  function headingFrom(start, step) {
    var root = start.closest("article") || document.getElementById("content") || document.body;
    var node = start;
    while (node && node !== root) {
      var sib = step === "next" ? node.nextElementSibling : node.previousElementSibling;
      while (sib) {
        if (/^H[1-6]$/.test(sib.tagName)) return sib;
        var inner = sib.querySelector && sib.querySelector("h1, h2, h3, h4, h5, h6");
        if (inner) return inner;
        sib = step === "next" ? sib.nextElementSibling : sib.previousElementSibling;
      }
      node = node.parentElement;
    }
    return null;
  }

  function place() {
    if (!current || pop.hidden) return;
    var rect = current.getBoundingClientRect();
    var blockEl = current.closest("p, li, h1, h2, h3, h4, blockquote, td") || current;
    var block = blockEl.getBoundingClientRect();
    var nextHead = headingFrom(blockEl, "next");
    var prevHead = headingFrom(blockEl, "prev");
    var gap = 10;
    var width = pop.offsetWidth;
    var height = pop.offsetHeight;
    var sidebar = document.querySelector(".sidebar");
    var side = null;
    if (sidebar) {
      var box = sidebar.getBoundingClientRect();
      if (box.width > 24 && box.height > 24) side = box;
    }
    var minLeft = side ? side.right + gap : 8;
    var maxLeft = Math.max(minLeft, window.innerWidth - width - 8);
    function pushLines(el, termLine) {
      if (!el) return null;
      var rightEdge = 0;
      try {
        var range = document.createRange();
        range.selectNodeContents(el);
        var lines = range.getClientRects();
        for (var li = 0; li < lines.length; li++) {
          if (lines[li].width < 1 || lines[li].height < 1) continue;
          zones.push(lines[li]);
          if (!termLine || (lines[li].bottom > rect.top - 1 && lines[li].top < rect.bottom + 1)) {
            rightEdge = Math.max(rightEdge, lines[li].right);
          }
        }
      } catch (err) {
        zones.push(el.getBoundingClientRect());
      }
      return rightEdge;
    }
    var zones = [];
    var lineRight = rect.right;
    try {
      var range = document.createRange();
      range.selectNodeContents(blockEl);
      var lines = range.getClientRects();
      for (var li = 0; li < lines.length; li++) {
        if (lines[li].width < 1 || lines[li].height < 1) continue;
        zones.push(lines[li]);
        if (lines[li].bottom > rect.top - 1 && lines[li].top < rect.bottom + 1) {
          lineRight = Math.max(lineRight, lines[li].right);
        }
      }
    } catch (err) {
      zones.push(block);
    }
    var follow = blockEl.nextElementSibling;
    while (follow && follow.getBoundingClientRect().height < 2) follow = follow.nextElementSibling;
    if (follow && !/^H[1-6]$/.test(follow.tagName)) pushLines(follow, false);
    if (nextHead) zones.push(nextHead.getBoundingClientRect());
    if (prevHead) zones.push(prevHead.getBoundingClientRect());
    var chrome = document.querySelectorAll(".toc-fold, blockquote.callout, .callout");
    for (var i = 0; i < chrome.length; i++) {
      var chromeBox = chrome[i].getBoundingClientRect();
      if (chromeBox.width > 8 && chromeBox.height > 8) zones.push(chromeBox);
    }
    var edge = 8;
    var maxTop = Math.max(edge, window.innerHeight - height - edge);
    function blocked(top, left) {
      if (top < edge || top + height > window.innerHeight - edge) return true;
      if (left < minLeft - 1 || left > window.innerWidth - 48) return true;
      if (side && overlaps(top, left, width, height, side)) return true;
      for (var z = 0; z < zones.length; z++) {
        if (overlaps(top, left, width, height, zones[z])) return true;
      }
      return false;
    }
    function bandRight(top) {
      var edgeR = lineRight;
      var bottom = top + height;
      for (var z = 0; z < zones.length; z++) {
        var zone = zones[z];
        if (zone.bottom > top + 1 && zone.top < bottom - 1) edgeR = Math.max(edgeR, zone.right);
      }
      return edgeR;
    }
    var top = Math.max(edge, Math.min(rect.top, maxTop));
    var beside = { top: top, left: bandRight(top) + gap };
    var chosen = null;
    if (!blocked(beside.top, beside.left)) chosen = beside;
    if (!chosen) {
      var above = { top: block.top - height - gap, left: Math.min(Math.max(rect.left, minLeft), maxLeft) };
      if (!blocked(above.top, above.left)) chosen = above;
    }
    if (!chosen && follow && !/^H[1-6]$/.test(follow.tagName)) {
      var belowTop = follow.getBoundingClientRect().bottom + gap;
      var below = { top: belowTop, left: Math.min(Math.max(rect.left, minLeft), maxLeft) };
      if (!blocked(below.top, below.left) && !(nextHead && overlaps(below.top, below.left, width, height, nextHead.getBoundingClientRect()))) {
        chosen = below;
      }
    }
    if (!chosen) chosen = beside;
    pop.style.top = Math.max(edge, Math.min(chosen.top, maxTop)) + "px";
    var maxLeftView = Math.max(edge, window.innerWidth - width - edge);
    pop.style.left = Math.max(edge, Math.min(Math.max(chosen.left, minLeft), maxLeftView)) + "px";
  }

  function inBridge(x, y) {
    if (!current || pop.hidden) return false;
    var termBox = current.getBoundingClientRect();
    var popBox = pop.getBoundingClientRect();
    var left = Math.min(termBox.left, popBox.left) - 16;
    var right = Math.max(termBox.right, popBox.right) + 16;
    var top = Math.min(termBox.top, popBox.top) - 16;
    var bottom = Math.max(termBox.bottom, popBox.bottom) + 16;
    return x >= left && x <= right && y >= top && y <= bottom;
  }

  function openPop(term, focusInside) {
    var info = termData(term.dataset.en || "");
    if (!info || !info.forms || !info.forms.length) return;
    var box = term.getBoundingClientRect();
    if (box.width < 1 || box.height < 1) return;
    window.clearTimeout(closeTimer);
    if (current && current !== term) current.setAttribute("aria-expanded", "false");
    current = term;
    term.setAttribute("aria-expanded", "true");
    pop.textContent = "";
    var bar = document.createElement("div");
    bar.className = "term-pop-bar";
    var en = document.createElement("p");
    en.className = "term-en";
    en.textContent = data.english + "：" + info.en;
    bar.appendChild(en);
    if (coarse) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "term-close";
      btn.textContent = data.close;
      btn.addEventListener("click", function () {
        closePop();
        refocus(term);
      });
      bar.appendChild(btn);
    }
    pop.appendChild(bar);
    var forms = document.createElement("div");
    forms.className = "term-forms";
    info.forms.forEach(function (form) {
      var card = document.createElement("div");
      card.className = "term-form";
      var name = document.createElement("p");
      name.className = "term-official";
      name.textContent = form.official;
      card.appendChild(name);
      if (form.explanation) {
        var exp = document.createElement("p");
        exp.className = "term-exp";
        exp.textContent = form.explanation;
        card.appendChild(exp);
      }
      var src = document.createElement("a");
      src.href = form.source;
      src.target = "_blank";
      src.rel = "noopener noreferrer";
      src.textContent = data.official + "：" + form.source_label;
      card.appendChild(src);
      forms.appendChild(card);
    });
    pop.appendChild(forms);
    if (info.link && String(info.link).trim()) {
      var guide = document.createElement("a");
      guide.className = "term-guide-link";
      guide.href = BASE + "/" + locale + "/" + String(info.link).replace(/^\/+/, "");
      guide.textContent = data.guide_link || "";
      pop.appendChild(guide);
    }
    pop.hidden = false;
    var label = pop.querySelector(".term-en");
    if (label) {
      label.id = "term-pop-label";
      pop.setAttribute("aria-labelledby", "term-pop-label");
    }
    bindPopScroll();
    place();
    if (focusInside) {
      var first = pop.querySelector(".term-forms a[href], a.term-guide-link, button");
      if (first) first.focus();
    }
  }

  content.addEventListener("mouseover", function (e) {
    if (coarse) return;
    var term = e.target.closest ? e.target.closest(".term") : null;
    if (term) openPop(term);
  });
  content.addEventListener("mouseout", function (e) {
    if (coarse) return;
    var term = e.target.closest ? e.target.closest(".term") : null;
    if (!term) return;
    var to = e.relatedTarget;
    if (to && ((term.contains && term.contains(to)) || pop.contains(to))) return;
    closeTimer = window.setTimeout(closePop, 420);
  });
  document.addEventListener("mousemove", function (e) {
    if (coarse || pop.hidden || !current) return;
    var onTerm = current.contains && current.contains(e.target);
    var onPop = pop.contains(e.target);
    if (onTerm || onPop || inBridge(e.clientX, e.clientY)) {
      window.clearTimeout(closeTimer);
      closeTimer = 0;
      return;
    }
    if (!closeTimer) closeTimer = window.setTimeout(closePop, 180);
  });
  pop.addEventListener("mouseenter", function () { window.clearTimeout(closeTimer); });
  pop.addEventListener("mouseleave", function () { closeTimer = window.setTimeout(closePop, 180); });
  content.addEventListener("click", function (e) {
    var term = e.target.closest ? e.target.closest(".term") : null;
    if (!term || !coarse) return;
    e.preventDefault();
    if (current === term && !pop.hidden) closePop();
    else openPop(term);
  });
  var pressedTerm = null;
  function releaseTerm() { pressedTerm = null; }
  content.addEventListener("pointerdown", function (e) {
    pressedTerm = e.target.closest ? e.target.closest(".term") : null;
  });
  ["click", "pointercancel", "keydown"].forEach(function (type) {
    document.addEventListener(type, releaseTerm, true);
  });
  content.addEventListener("focusin", function (e) {
    if (quietFocus) return;
    var term = e.target.closest ? e.target.closest(".term") : null;
    // On touch screens the tap itself toggles, so the focus it causes is ignored.
    if (coarse && term && term === pressedTerm) return;
    if (term) openPop(term);
  });
  document.addEventListener("focusin", function (e) {
    if (pop.hidden) return;
    if (e.target.closest && (e.target.closest(".term") || pop.contains(e.target))) return;
    closePop();
  });
  document.addEventListener("click", function (e) {
    if (pop.hidden) return;
    if (e.target.closest && (e.target.closest(".term") || pop.contains(e.target))) return;
    closePop();
  });
  function nextTabbable(from, backward) {
    var sel = "a[href], button:not([disabled]), input:not([disabled]):not([type='hidden']), select:not([disabled]), textarea:not([disabled]), summary, [tabindex]";
    var nodes = Array.prototype.slice.call(document.querySelectorAll(sel));
    function shown(el) {
      if (!el || pop.contains(el) || el.disabled) return false;
      if (el.closest && el.closest("[hidden], [inert]")) return false;
      if (el.getAttribute("tabindex") === "-1" || el.tabIndex < 0) return false;
      var closed = el.closest && el.closest("details:not([open])");
      if (closed && el.tagName !== "SUMMARY") return false;
      var style = window.getComputedStyle(el);
      if (style.display === "none" || style.visibility === "hidden") return false;
      return el.getClientRects().length > 0;
    }
    var list = nodes.filter(shown);
    list.sort(function (a, b) {
      var at = a.tabIndex > 0 ? a.tabIndex : 0;
      var bt = b.tabIndex > 0 ? b.tabIndex : 0;
      if (at !== bt) {
        if (at === 0) return 1;
        if (bt === 0) return -1;
        return at - bt;
      }
      var pos = a.compareDocumentPosition(b);
      if (pos & Node.DOCUMENT_POSITION_FOLLOWING) return -1;
      if (pos & Node.DOCUMENT_POSITION_PRECEDING) return 1;
      return 0;
    });
    var idx = list.indexOf(from);
    if (idx < 0) return null;
    return list[idx + (backward ? -1 : 1)] || null;
  }
  document.addEventListener("keydown", function (e) {
    var term = e.target.closest ? e.target.closest(".term") : null;
    if (term && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      // Focusing the term already opened the popover; activation moves into it.
      openPop(term, true);
      return;
    }
    if (!pop.hidden && current && e.key === "Tab" && pop.contains(e.target)) {
      var items = Array.prototype.slice.call(pop.querySelectorAll("a[href], button"));
      if (items.length && e.shiftKey && e.target === items[0]) {
        e.preventDefault();
        current.focus();
        return;
      }
      if (items.length && !e.shiftKey && e.target === items[items.length - 1]) {
        e.preventDefault();
        var next = nextTabbable(current, false);
        var back = current;
        closePop();
        if (next) next.focus();
        else if (back) refocus(back);
        return;
      }
    }
    if (e.key === "Escape" && !pop.hidden) {
      var back = current;
      closePop();
      if (back) refocus(back);
    }
  });
  window.addEventListener("resize", place);
})();

(function () {
  "use strict";
  var roots = document.querySelectorAll("[data-codex-filters]");
  if (!roots.length) return;

  function fillCount(el, shown, total) {
    var template = el.getAttribute("data-template");
    if (template == null || template === "") {
      el.textContent = String(shown);
      return;
    }
    var map = {
      "{n}": shown,
      "{shown}": shown,
      "{count}": shown,
      "{visible}": shown,
      "{filtered}": shown,
      "{matched}": shown,
      "{total}": total,
      "{all}": total,
      "{N}": shown,
      "{0}": shown,
      "{1}": total
    };
    var text = template;
    var hit = false;
    var keys = Object.keys(map).sort(function (a, b) { return b.length - a.length; });
    keys.forEach(function (key) {
      if (text.indexOf(key) === -1) return;
      hit = true;
      text = text.split(key).join(String(map[key]));
    });
    if (!hit && (text.indexOf("%s") !== -1 || text.indexOf("%d") !== -1)) {
      hit = true;
      text = text.replace("%s", String(shown)).replace("%s", String(total));
      text = text.replace("%d", String(shown)).replace("%d", String(total));
    }
    if (!hit) {
      var n = 0;
      text = template.replace(/\d+/g, function (num) {
        n += 1;
        if (n === 1) return String(shown);
        if (n === 2) return String(total);
        return num;
      });
      if (!n) text = String(shown);
    }
    el.textContent = text;
  }

  roots.forEach(function (root) {
    var scope = root.closest("article") || root.parentElement || document;
    var cards = Array.prototype.slice.call(scope.querySelectorAll(".codex-card"));
    if (!cards.length) return;
    var sections = Array.prototype.slice.call(scope.querySelectorAll(".codex-faction"));
    var emptyEl = scope.querySelector(".codex-empty");
    var countEl = root.querySelector("[data-codex-count]");
    var input = root.querySelector("#codex-filter-q") || document.getElementById("codex-filter-q");
    var faction = "all";
    var kind = "all";
    var mode = "all";

    function readPressed(attr) {
      var active = root.querySelector("[" + attr + "].is-active") || root.querySelector("[" + attr + "][aria-pressed='true']");
      return active ? (active.getAttribute(attr) || "all") : "all";
    }
    faction = readPressed("data-filter-faction");
    kind = readPressed("data-filter-kind");
    mode = readPressed("data-filter-mode");

    function setGroup(attr, value) {
      root.querySelectorAll("[" + attr + "]").forEach(function (btn) {
        var on = btn.getAttribute(attr) === value;
        btn.classList.toggle("is-active", on);
        btn.setAttribute("aria-pressed", on ? "true" : "false");
      });
    }

    function apply() {
      var q = input ? input.value.trim().toLowerCase() : "";
      var shown = 0;
      cards.forEach(function (card) {
        var okFaction = faction === "all" || card.getAttribute("data-faction") === faction;
        var okKind = kind === "all" || card.getAttribute("data-kind") === kind;
        var cardModes = (card.getAttribute("data-modes") || "").split(/\s+/).filter(Boolean);
        var okMode = mode === "all" || cardModes.indexOf(mode) !== -1;
        var hay = (card.getAttribute("data-search") || "").toLowerCase();
        var okQuery = !q || hay.indexOf(q) !== -1;
        var hide = !(okFaction && okKind && okMode && okQuery);
        if (hide) card.setAttribute("hidden", "");
        else {
          card.removeAttribute("hidden");
          shown += 1;
        }
      });
      sections.forEach(function (sec) {
        var hasVisible = !!sec.querySelector(".codex-card:not([hidden])");
        if (hasVisible) sec.removeAttribute("hidden");
        else sec.setAttribute("hidden", "");
      });
      if (emptyEl) {
        if (shown === 0) emptyEl.removeAttribute("hidden");
        else emptyEl.setAttribute("hidden", "");
      }
      if (countEl) {
        fillCount(countEl, shown, cards.length);
        if (!countEl.hasAttribute("aria-live")) countEl.setAttribute("aria-live", "polite");
      }
    }

    root.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest("button") : null;
      if (!btn || !root.contains(btn)) return;
      if (btn.hasAttribute("data-filter-faction")) {
        faction = btn.getAttribute("data-filter-faction") || "all";
        setGroup("data-filter-faction", faction);
        apply();
      } else if (btn.hasAttribute("data-filter-kind")) {
        kind = btn.getAttribute("data-filter-kind") || "all";
        setGroup("data-filter-kind", kind);
        apply();
      } else if (btn.hasAttribute("data-filter-mode")) {
        mode = btn.getAttribute("data-filter-mode") || "all";
        setGroup("data-filter-mode", mode);
        apply();
      }
    });

    if (input) {
      input.addEventListener("input", apply);
      if (input.form) {
        input.form.addEventListener("submit", function (e) { e.preventDefault(); });
      }
    }
    apply();
  });
})();

(function () {
  "use strict";

  function painterCount(el, shown, total) {
    var template = el.getAttribute("data-template") || "{shown} / {total}";
    el.textContent = template
      .replace(/\{shown\}/g, String(shown))
      .replace(/\{total\}/g, String(total));
  }

  // Army Painter: Copy Share Code / Hex, Community Faction Filter, and Lightbox
  document.addEventListener("click", function (e) {
    var copyBtn = e.target.closest ? e.target.closest("[data-copy-text]") : null;
    if (copyBtn) {
      var val = copyBtn.getAttribute("data-copy-text") || "";
      var labelEl = copyBtn.querySelector("[data-copy-label]");
      var doneText = copyBtn.getAttribute("data-copied-label") || "Copied";
      function markCopied() {
        if (copyBtn.classList.contains("is-copied")) return;
        var orig = labelEl ? labelEl.textContent : copyBtn.textContent;
        copyBtn.classList.add("is-copied");
        if (labelEl) labelEl.textContent = doneText;
        else copyBtn.textContent = doneText;
        window.setTimeout(function () {
          copyBtn.classList.remove("is-copied");
          if (labelEl) labelEl.textContent = orig;
          else copyBtn.textContent = orig;
        }, 1400);
      }
      function fallbackCopy() {
        var ta = document.createElement("textarea");
        ta.value = val;
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = !!document.execCommand("copy"); } catch (err) { ok = false; }
        document.body.removeChild(ta);
        if (ok) markCopied();
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(val).then(markCopied).catch(fallbackCopy);
      } else {
        fallbackCopy();
      }
      return;
    }

    var shotBtn = e.target.closest ? e.target.closest("[data-painter-shot]") : null;
    if (shotBtn) {
      var dlg = document.getElementById("painter-lightbox");
      var img = dlg ? dlg.querySelector("img") : null;
      var cap = dlg ? dlg.querySelector("[data-lightbox-cap]") : null;
      if (dlg && img) {
        img.src = shotBtn.getAttribute("data-painter-shot") || "";
        img.alt = shotBtn.getAttribute("data-painter-cap") || "";
        if (cap) cap.textContent = shotBtn.getAttribute("data-painter-cap") || "";
        if (typeof dlg.showModal === "function") dlg.showModal();
      }
    }
  });

  var pDlg = document.getElementById("painter-lightbox");
  if (pDlg) {
    pDlg.addEventListener("click", function (e) {
      if (e.target === pDlg || (e.target.closest && e.target.closest("[data-lightbox-close]"))) {
        pDlg.close();
      }
    });
  }

  document.querySelectorAll("[data-painter-filters]").forEach(function (root) {
    var scope = root.closest("section") || document;
    var cards = Array.prototype.slice.call(scope.querySelectorAll(".community-card"));
    if (!cards.length) return;
    var emptyEl = scope.querySelector("[data-painter-empty]");
    var countEl = root.querySelector("[data-painter-count]");
    var input = root.querySelector("#painter-filter-q");
    var faction = "all";

    function setActive(val) {
      root.querySelectorAll("[data-pf-faction]").forEach(function (btn) {
        var on = btn.getAttribute("data-pf-faction") === val;
        btn.classList.toggle("is-active", on);
        btn.setAttribute("aria-pressed", on ? "true" : "false");
      });
    }

    function apply() {
      var q = input ? input.value.trim().toLowerCase() : "";
      var shown = 0;
      cards.forEach(function (card) {
        var okF = faction === "all" || card.getAttribute("data-faction") === faction;
        var hay = (card.getAttribute("data-search") || "").toLowerCase();
        var okQ = !q || hay.indexOf(q) !== -1;
        if (okF && okQ) {
          card.removeAttribute("hidden");
          shown += 1;
        } else {
          card.setAttribute("hidden", "");
        }
      });
      if (emptyEl) {
        if (shown === 0) emptyEl.removeAttribute("hidden");
        else emptyEl.setAttribute("hidden", "");
      }
      if (countEl) {
        painterCount(countEl, shown, cards.length);
      }
    }

    root.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest("[data-pf-faction]") : null;
      if (!btn || !root.contains(btn)) return;
      faction = btn.getAttribute("data-pf-faction") || "all";
      setActive(faction);
      apply();
    });
    if (input) input.addEventListener("input", apply);
    apply();
  });
})();
(function () {
  "use strict";
  var sidebars = document.querySelectorAll(".sidebar, .drawer-panel");
  if (!sidebars.length) return;

  // Keep active sidebar link visible ONLY inside a scrollable sidebar (never scroll the main window)
  var sidebarEl = document.querySelector(".sidebar");
  var activeMain = sidebarEl ? sidebarEl.querySelector("a[aria-current='page']") : null;
  if (sidebarEl && activeMain && sidebarEl.scrollHeight > sidebarEl.clientHeight + 8) {
    var sRect = sidebarEl.getBoundingClientRect();
    var aRect = activeMain.getBoundingClientRect();
    if (aRect.top < sRect.top + 24 || aRect.bottom > sRect.bottom - 24) {
      sidebarEl.scrollTop += (aRect.top - sRect.top) - Math.max(40, sidebarEl.clientHeight * 0.35);
    }
  }

  // Real-time Scroll-Spy for the current page's H2 sublinks
  var activeSubLists = document.querySelectorAll("a[aria-current='page'] + .sublinks");
  if (!activeSubLists.length) return;
  var subLinks = [];
  activeSubLists.forEach(function (ul) {
    ul.querySelectorAll("a[href*='#']").forEach(function (a) {
      var hash = a.getAttribute("href").split("#")[1];
      if (!hash) return;
      var target = document.getElementById(hash);
      if (target) subLinks.push({ el: a, id: hash, target: target });
    });
  });
  if (!subLinks.length) return;

  var uniqueIds = [];
  var targets = [];
  subLinks.forEach(function (item) {
    if (uniqueIds.indexOf(item.id) === -1) {
      uniqueIds.push(item.id);
      targets.push({ id: item.id, el: item.target });
    }
  });

  function headerOffset() {
    var raw = getComputedStyle(document.documentElement).getPropertyValue("--header-offset").trim();
    var value = parseFloat(raw);
    if (!value) return 140;
    if (/rem$/i.test(raw)) return value * (parseFloat(getComputedStyle(document.documentElement).fontSize) || 16);
    return value;
  }

  function setActive(id) {
    subLinks.forEach(function (item) {
      var on = item.id === id;
      item.el.classList.toggle("is-active-sec", on);
      if (on) item.el.setAttribute("aria-current", "location");
      else item.el.removeAttribute("aria-current");
    });
  }

  function update() {
    var offset = headerOffset();
    var currentId = targets[0].id;
    for (var i = 0; i < targets.length; i++) {
      var top = targets[i].el.getBoundingClientRect().top;
      if (top <= offset) currentId = targets[i].id;
      else break;
    }
    setActive(currentId);
  }

  var ticking = false;
  window.addEventListener("scroll", function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      update();
      ticking = false;
    });
  }, { passive: true });
  update();
})();
(function () {
  "use strict";
  // Native PVP Faction Opening Filter Tabs
  document.querySelectorAll("[data-pvp-ftabs]").forEach(function (bar) {
    var btns = Array.prototype.slice.call(bar.querySelectorAll("[data-pvp-f]"));
    var cards = Array.prototype.slice.call(document.querySelectorAll("[data-pvp-fcard]"));
    bar.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest("[data-pvp-f]") : null;
      if (!btn || !bar.contains(btn)) return;
      var val = btn.getAttribute("data-pvp-f") || "all";
      btns.forEach(function (b) {
        var on = b.getAttribute("data-pvp-f") === val;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      cards.forEach(function (c) {
        if (val === "all" || c.getAttribute("data-pvp-fcard") === val) c.removeAttribute("hidden");
        else c.setAttribute("hidden", "");
      });
    });
  });

  // Native Interactive 12-Matchup Picker + Full Table Toggle
  document.querySelectorAll("[data-pvp-matchups]").forEach(function (root) {
    var data = [];
    try { data = JSON.parse(root.getAttribute("data-matchups") || "[]"); } catch (e) {}
    if (!data.length) return;
    var me = "spm", vs = "ork";
    var stage = root.querySelector("[data-m-stage]");
    if (stage) stage.setAttribute("aria-live", "polite");
    var lblBeta = root.getAttribute("data-lbl-beta") || "Beta Plan";
    var lblOff = root.getAttribute("data-lbl-off") || "Official Principle";
    var lblUnits = root.getAttribute("data-lbl-units") || "Key Units";

    function escH(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }

    function setMode(mode) {
      root.querySelectorAll("[data-m-mode]").forEach(function (b) {
        var on = b.getAttribute("data-m-mode") === mode;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      root.querySelectorAll("[data-m-pane]").forEach(function (p) {
        if (p.getAttribute("data-m-pane") === mode) p.removeAttribute("hidden");
        else p.setAttribute("hidden", "");
      });
    }

    function render() {
      root.querySelectorAll("[data-m-me]").forEach(function (b) {
        var on = b.getAttribute("data-m-me") === me;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      root.querySelectorAll("[data-m-vs]").forEach(function (b) {
        var f = b.getAttribute("data-m-vs");
        var on = f === vs;
        b.disabled = (f === me);
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      var m = data.find(function (x) { return x.me === me && x.vs === vs; }) || data[0];
      if (!stage || !m) return;
      var uHtml = (m.units || []).map(function (u) {
        return '<div class="pvp-unit"><img src="' + escH(u.img) + '" alt="' + escH(u.name) + '" width="48" height="48" loading="lazy">'
          + '<div class="pvp-unit-meta"><strong>' + escH(u.name) + '</strong><span class="pvp-unit-st">' + escH(u.stat) + '</span></div></div>';
      }).join("");
      stage.innerHTML =
        '<div class="pvp-vs-banner"><span class="pvp-vs-side"><img src="' + escH(m.meCrest) + '" alt="" width="36" height="36">' + escH(m.meName) + '</span>'
        + '<strong class="pvp-vs-bolt">VS</strong>'
        + '<span class="pvp-vs-side">' + escH(m.vsName) + '<img src="' + escH(m.vsCrest) + '" alt="" width="36" height="36"></span></div>'
        + '<div class="pvp-vs-cols">'
        + '<div class="pvp-vs-box is-beta"><h4>' + escH(lblBeta) + '</h4><p>' + escH(m.beta) + '</p></div>'
        + '<div class="pvp-vs-box is-off"><h4>' + escH(lblOff) + '</h4><p>' + escH(m.official) + '</p></div>'
        + '</div>'
        + '<div class="pvp-vs-uhead">' + escH(lblUnits) + '</div>'
        + '<div class="pvp-vs-units">' + uHtml + '</div>';
    }

    function focusCardTab() {
      var tab = root.querySelector('[data-m-mode="card"]');
      if (tab) tab.focus();
    }

    function pickRow(row, viaKeyboard) {
      var parts = (row.getAttribute("data-m-pick") || "").split(":");
      if (parts.length !== 2) return;
      var listPane = root.querySelector('[data-m-pane="table"]');
      var active = document.activeElement;
      var focusInList = !!(listPane && active && listPane.contains(active));
      me = parts[0];
      vs = parts[1];
      render();
      setMode("card");
      if (viaKeyboard || focusInList) focusCardTab();
    }

    root.addEventListener("click", function (e) {
      var modeBtn = e.target.closest ? e.target.closest("[data-m-mode]") : null;
      if (modeBtn) { setMode(modeBtn.getAttribute("data-m-mode")); return; }
      var meBtn = e.target.closest ? e.target.closest("[data-m-me]") : null;
      if (meBtn) {
        me = meBtn.getAttribute("data-m-me");
        if (vs === me) vs = ["spm", "ork", "nec", "adm"].find(function (x) { return x !== me; });
        render();
        return;
      }
      var vsBtn = e.target.closest ? e.target.closest("[data-m-vs]") : null;
      if (vsBtn && !vsBtn.disabled) {
        vs = vsBtn.getAttribute("data-m-vs");
        render();
        return;
      }
      var row = e.target.closest ? e.target.closest("tr[data-m-pick]") : null;
      if (row) pickRow(row, false);
    });
    root.addEventListener("keydown", function (e) {
      if (e.key !== "Enter" && e.key !== " ") return;
      var row = e.target.closest ? e.target.closest("tr[data-m-pick]") : null;
      if (!row || !root.contains(row)) return;
      if (e.target.closest && e.target.closest("button, a")) return;
      e.preventDefault();
      pickRow(row, true);
    });
  });
})();
