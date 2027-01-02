// After building dist, run with jsdom installed for tests only.
// npm install --no-save --no-package-lock jsdom@31 && node --test scripts/check_site.cjs
const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { setImmediate: settle } = require("node:timers/promises");
const { JSDOM } = require("jsdom");

function page(t, slug = "gameplay-basics", { locale = "en", coarse = false } = {}) {
  const { window } = new JSDOM(readFileSync(`dist/${locale}/${slug}/index.html`, "utf8"), {
    runScripts: "outside-only", url: `https://kinfxhk.github.io/dow4-guides/${locale}/${slug}/`
  });
  t.after(() => window.close());
  window.matchMedia = query => ({ matches: coarse && query.includes("coarse") });
  window.HTMLElement.prototype.getBoundingClientRect = () => ({ top: 200, left: 100, right: 160, bottom: 220, width: 60, height: 20 });
  window.HTMLElement.prototype.scrollIntoView = () => {};
  const { document } = window;
  const q = document.getElementById("q");
  const results = document.getElementById("search-results");

  // Control the debounce, clipboard feedback and the initial index fetch independently.
  t.mock.timers.enable({ apis: ["setTimeout"] });
  window.setTimeout = setTimeout;
  window.clearTimeout = clearTimeout;
  const tick = () => t.mock.timers.tick(1500);
  const request = Promise.withResolvers();
  window.fetch = () => request.promise;
  window.eval(readFileSync("dist/assets/site.js", "utf8"));

  function input(text) {
    q.value = text;
    q.dispatchEvent(new window.Event("input"));
  }
  function key(key) {
    q.dispatchEvent(new window.KeyboardEvent("keydown", { key, bubbles: true, cancelable: true }));
  }
  async function finish(error) {
    if (error) request.reject(error);
    else request.resolve({ ok: true, json: () => JSON.parse(readFileSync("dist/assets/search-index-en.json")) });
    await settle();
  }
  return { window, document, q, results, input, key, tick, finish };
}

test("mobile section links close the drawer and unlock scrolling", t => {
  const { document } = page(t);
  const drawer = document.getElementById("drawer");
  const toggle = document.querySelector(".menu-toggle");
  toggle.click();
  assert.equal(drawer.hidden, false);
  drawer.querySelector(".sublinks a").click();
  assert.equal(drawer.hidden, true);
  assert.equal(document.body.style.overflow, "");
  assert.equal(toggle.getAttribute("aria-expanded"), "false");
});

for (const [name, dismiss, error] of [
  ["clear", p => p.input("")],
  ["outside click", p => p.document.body.click()],
  ["Escape", p => p.key("Escape")],
  ["Escape and failed fetch", p => p.key("Escape"), new Error("offline")]
]) {
  test("ignore stale search after " + name, async t => {
    const p = page(t);
    p.input("ork");
    p.tick();
    dismiss(p);
    p.tick();
    await p.finish(error);
    assert.equal(p.results.hidden, true);
  });
}

test("Escape cancels a search before the debounce expires", async t => {
  const { input, key, tick, finish, results } = page(t);
  input("ork");
  key("Escape");
  tick();
  await finish();
  assert.equal(results.hidden, true);
});

test("only the latest query renders when the index arrives", async t => {
  const { input, tick, finish, results } = page(t);
  input("ork");
  tick();
  input("necrons");
  await finish();
  assert.equal(results.hidden, true);
  tick();
  await settle();
  assert.equal(results.hidden, false);
  assert.match(results.textContent, /necron/i);
});

test("ArrowUp starts at the last option and ArrowDown wraps", async t => {
  const { input, key, q, results, tick, finish } = page(t);
  input("ork");
  tick();
  await finish();
  const links = results.querySelectorAll("a");
  assert.ok(links.length > 1);
  key("ArrowUp");
  assert.equal(q.getAttribute("aria-activedescendant"), links[links.length - 1].id);
  key("ArrowDown");
  assert.equal(q.getAttribute("aria-activedescendant"), links[0].id);
});

test("dismissed results cannot be selected", async t => {
  const { input, key, q, tick, finish } = page(t);
  input("ork");
  tick();
  await finish();
  key("ArrowDown");
  key("Escape");
  key("ArrowDown");
  assert.equal(q.hasAttribute("aria-activedescendant"), false);
});

test("copying a swatch twice restores its hex label", async t => {
  const { document, window, tick } = page(t, "army-painter");
  const button = document.querySelector(".slot-item [data-copy-text]");
  const original = button.textContent;
  const copies = [];
  window.navigator.clipboard = { writeText: async value => copies.push(value) };
  button.click();
  await settle();
  assert.notEqual(button.textContent, original);
  button.click();
  await settle();
  tick();
  assert.deepEqual(copies, [original, original]);
  assert.equal(button.textContent, original);
});

test("keys used by an input method do not drive the result list", async t => {
  const { window, input, q, results, tick, finish } = page(t);
  input("ork");
  tick();
  await finish();
  for (const key of ["ArrowDown", "Enter", "Escape"]) {
    q.dispatchEvent(new window.KeyboardEvent("keydown", { key, isComposing: true, bubbles: true, cancelable: true }));
  }
  assert.equal(q.hasAttribute("aria-activedescendant"), false);
  assert.equal(results.hidden, false);
});

test("Enter opens the best match and choosing a result closes the list", async t => {
  const { window, input, key, results, tick, finish } = page(t);
  input("ork");
  tick();
  await finish();
  results.querySelector("a").href = "#best";
  key("Enter");
  assert.equal(window.location.hash, "#best");
  assert.equal(results.hidden, true);
  input("ork");
  tick();
  await settle();
  const link = results.querySelector("a");
  link.href = "#again";
  link.click();
  assert.equal(results.hidden, true);
});

function glossary(t, coarse) {
  const p = page(t, "overview", { locale: "zh-Hant", coarse });
  const term = p.document.querySelector("span.term");
  const pop = p.document.querySelector(".term-pop");
  const press = key => p.document.activeElement.dispatchEvent(
    new p.window.KeyboardEvent("keydown", { key, bubbles: true, cancelable: true }));
  const tap = el => {
    el.dispatchEvent(new p.window.Event("pointerdown", { bubbles: true }));
    el.focus();
    el.click();
  };
  return { ...p, term, pop, press, tap };
}

test("Enter enters a glossary popover and Escape dismisses it", t => {
  const { document, term, pop, press } = glossary(t, false);
  term.focus();
  assert.equal(pop.hidden, false);
  press("Enter");
  assert.equal(pop.hidden, false);
  assert.ok(pop.contains(document.activeElement));
  press("Escape");
  assert.equal(pop.hidden, true);
  assert.equal(document.activeElement, term);
});

test("focus opens a glossary popover after an earlier tap elsewhere", t => {
  const { window, term, pop } = glossary(t, true);
  term.parentElement.dispatchEvent(new window.Event("pointerdown", { bubbles: true }));
  term.parentElement.click();
  term.focus();
  assert.equal(pop.hidden, false);
});

test("one tap opens a glossary popover and its close button dismisses it", t => {
  const { term, pop, tap } = glossary(t, true);
  tap(term);
  assert.equal(pop.hidden, false);
  pop.querySelector(".term-close").click();
  assert.equal(pop.hidden, true);
  tap(term);
  tap(term);
  assert.equal(pop.hidden, true);
});
