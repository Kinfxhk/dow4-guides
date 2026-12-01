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
      .then(function (r) {
        if (!r.ok) throw new Error("search");
        return r.json();
      })
      .then(function (data) {
        index = data;
        return data;
      })
      .catch(function (err) {
        loading = null;
        throw err;
      });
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

(function () {
  "use strict";
  var dataEl = document.getElementById("term-glossary");
  if (!dataEl) return;
  var locale = document.documentElement.getAttribute("data-locale") || "";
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
    if (/^H[1-6]$/.test(tag) || tag === "A" || tag === "CODE" || tag === "PRE" || tag === "SCRIPT" || tag === "STYLE" || tag === "BUTTON" || tag === "INPUT" || tag === "TEXTAREA" || tag === "FOOTER" || tag === "HEADER") return true;
    return el.classList.contains("sources-note") || el.classList.contains("cite") || el.classList.contains("term") || el.classList.contains("src-list") || el.classList.contains("term-pop") || el.classList.contains("banner") || el.classList.contains("flow-wrap") || el.classList.contains("chart") || el.classList.contains("official-panel") || el.classList.contains("site-footer") || el.classList.contains("sidebar") || el.classList.contains("drawer");
  }

  function boundary(text, index, length) {
    var before = index > 0 ? text.charAt(index - 1) : "";
    var after = text.charAt(index + length) || "";
    return !/[A-Za-z0-9]/.test(before) && !/[A-Za-z0-9]/.test(after);
  }

  function nextMatch(text) {
    var found = null;
    terms.forEach(function (term) {
      var from = 0;
      while (from < text.length) {
        var idx = text.indexOf(term.en, from);
        if (idx < 0) return;
        if (boundary(text, idx, term.en.length)) {
          if (!found || idx < found.idx || (idx === found.idx && term.en.length > found.term.en.length)) {
            found = { idx: idx, term: term };
          }
          return;
        }
        from = idx + 1;
      }
    });
    return found;
  }

  function wrapText(node) {
    var found = nextMatch(node.nodeValue || "");
    if (!found) return;
    var rest = found.idx > 0 ? node.splitText(found.idx) : node;
    var tail = rest.splitText(found.term.en.length);
    if (found.term.mark && found.term.forms && found.term.forms.length) {
      var span = document.createElement("span");
      span.className = "term";
      span.tabIndex = 0;
      span.setAttribute("role", "button");
      span.setAttribute("aria-expanded", "false");
      span.setAttribute("aria-haspopup", "dialog");
      span.dataset.en = found.term.en;
      span.textContent = found.term.en;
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

  function closePop() {
    window.clearTimeout(closeTimer);
    pop.hidden = true;
    pop.textContent = "";
    if (current) current.setAttribute("aria-expanded", "false");
    current = null;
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
    var zones = [rect];
    var lineRight = pushLines(blockEl, true) || rect.right;
    var follow = blockEl.nextElementSibling;
    while (follow && follow.getBoundingClientRect().height < 2) follow = follow.nextElementSibling;
    var followBottom = follow && !/^H[1-6]$/.test(follow.tagName) ? follow.getBoundingClientRect().bottom : block.bottom;
    var followBox = follow && !/^H[1-6]$/.test(follow.tagName) ? follow.getBoundingClientRect() : null;
    var sentenceBox = block;
    var article = blockEl.closest("article") || document.getElementById("content");
    if (article) {
      var walker = document.createTreeWalker(article, NodeFilter.SHOW_TEXT, null);
      var textNode;
      var textRange = document.createRange();
      while ((textNode = walker.nextNode())) {
        if (!textNode.nodeValue || !textNode.nodeValue.trim()) continue;
        if (pop.contains(textNode)) continue;
        textRange.selectNodeContents(textNode);
        var textRects = textRange.getClientRects();
        for (var ti = 0; ti < textRects.length; ti++) {
          if (textRects[ti].width < 1 || textRects[ti].height < 1) continue;
          if (textRects[ti].bottom < 0 || textRects[ti].top > window.innerHeight) continue;
          zones.push(textRects[ti]);
        }
      }
    }
    if (nextHead) zones.push(nextHead.getBoundingClientRect());
    if (prevHead) zones.push(prevHead.getBoundingClientRect());
    var chrome = document.querySelectorAll("h1, .toc-fold, blockquote.callout, .callout, .site-header");
    for (var i = 0; i < chrome.length; i++) {
      var chromeBox = chrome[i].getBoundingClientRect();
      if (chromeBox.width > 8 && chromeBox.height > 8) zones.push(chromeBox);
    }
    var edge = 8;
    var maxTop = Math.max(edge, window.innerHeight - height - edge);
    function fits(top, left) {
      return top >= edge && top + height <= window.innerHeight - edge && left >= minLeft - 1 && left + width <= window.innerWidth - edge;
    }
    function overlapsZones(top, left) {
      if (side && overlaps(top, left, width, height, side)) return true;
      for (var z = 0; z < zones.length; z++) {
        if (overlaps(top, left, width, height, zones[z])) return true;
      }
      return false;
    }
    function hits(top, left) {
      if (!fits(top, left)) return true;
      return overlapsZones(top, left);
    }
    var align = Math.min(Math.max(rect.left, minLeft), maxLeft);
    var preferred = [
      { top: rect.top, left: lineRight + gap },
      { top: block.top - height - gap, left: align },
      { top: followBottom + gap, left: align },
      { top: followBottom + gap, left: maxLeft }
    ];
    var chosen = null;
    for (var c = 0; c < preferred.length; c++) {
      if (!hits(preferred[c].top, preferred[c].left)) {
        chosen = preferred[c];
        break;
      }
    }
    if (!chosen) {
      var best = null;
      var bestDist = Infinity;
      var partial = null;
      var partialArea = Infinity;
      var partialDist = Infinity;
      for (var top = edge; top <= maxTop; top += 16) {
        for (var left = minLeft; left <= maxLeft; left += 16) {
          if (!fits(top, left)) continue;
          var area = 0;
          var spot = { left: left, right: left + width, top: top, bottom: top + height };
          for (var z = 0; z < zones.length; z++) {
            var zone = zones[z];
            var overlapW = Math.min(spot.right, zone.right) - Math.max(spot.left, zone.left);
            var overlapH = Math.min(spot.bottom, zone.bottom) - Math.max(spot.top, zone.top);
            if (overlapW > 0 && overlapH > 0) {
              var onSentence = zone.top < sentenceBox.bottom && zone.bottom > sentenceBox.top && zone.left < sentenceBox.right && zone.right > sentenceBox.left;
              var onFollow = followBox && zone.top < followBox.bottom && zone.bottom > followBox.top && zone.left < followBox.right && zone.right > followBox.left;
              var weight = onSentence || onFollow ? 1e9 : 1;
              area += overlapW * overlapH * weight;
            }
          }
          if (side && overlaps(top, left, width, height, side)) area += 100000;
          var dist = Math.abs(top - rect.top) + Math.abs(left - rect.left);
          if (area === 0 && dist < bestDist) {
            bestDist = dist;
            best = { top: top, left: left };
          }
          if (area < partialArea || (area === partialArea && dist < partialDist)) {
            partialArea = area;
            partialDist = dist;
            partial = { top: top, left: left };
          }
        }
      }
      chosen = best || null;
      if (!chosen) {
        var beside = { top: rect.top, left: lineRight + gap };
        if (beside.left < window.innerWidth - 48 && beside.left >= minLeft && beside.top >= edge && beside.top + height <= window.innerHeight - edge && !overlapsZones(beside.top, beside.left)) {
          chosen = beside;
        }
      }
      chosen = chosen || partial || { top: Math.max(edge, Math.min(rect.top, maxTop)), left: maxLeft };
    }
    pop.style.top = Math.max(edge, Math.min(chosen.top, maxTop)) + "px";
    pop.style.left = Math.max(chosen.left, minLeft) + "px";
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

  function openPop(term) {
    var info = termData(term.dataset.en || "");
    if (!info || !info.forms || !info.forms.length) return;
    var box = term.getBoundingClientRect();
    if (box.width < 1 || box.height < 1) return;
    window.clearTimeout(closeTimer);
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
        term.focus();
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
    pop.hidden = false;
    place();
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
  content.addEventListener("focusin", function (e) {
    var term = e.target.closest ? e.target.closest(".term") : null;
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
  document.addEventListener("keydown", function (e) {
    var term = e.target.closest ? e.target.closest(".term") : null;
    if (term && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      if (current === term && !pop.hidden) closePop();
      else openPop(term);
      return;
    }
    if (e.key === "Escape" && !pop.hidden) {
      var back = current;
      closePop();
      if (back) back.focus();
    }
  });
  window.addEventListener("resize", place);
  window.addEventListener("scroll", place, true);
})();
