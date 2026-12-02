"""Standalone faction PvP pages. Loaded by scripts/build.py."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
BASE = "/dow4-guides"
LOCALES = ["zh-Hant", "zh-Hans", "en", "ja", "ko"]
PVP_FACTION_SLUGS = [
    "pvp-space-marines",
    "pvp-orks",
    "pvp-necrons",
    "pvp-adeptus-mechanicus",
]


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def page_url(locale: str, slug: str) -> str:
    if slug in ("", "index"):
        return f"{BASE}/{locale}/"
    return f"{BASE}/{locale}/{slug}/"


def _need(value: object, locale: str, what: str):
    if not isinstance(value, dict) or locale not in value or value[locale] in (None, "", []):
        raise SystemExit(f"content/pvp-factions.json missing {locale} for {what}")
    return value[locale]


def load_pack() -> dict:
    data = json.loads((CONTENT / "pvp-factions.json").read_text(encoding="utf-8"))
    factions = data.get("factions") or []
    slugs = [item.get("slug") for item in factions]
    if slugs != PVP_FACTION_SLUGS:
        raise SystemExit(f"pvp faction slug order mismatch: {slugs}")
    return data


def _codex() -> dict[str, dict]:
    payload = json.loads((CONTENT / "codex.json").read_text(encoding="utf-8"))
    return {str(entry["id"]): entry for entry in payload["entries"]}


def _text(value: object, locale: str) -> str:
    if isinstance(value, dict):
        own = value.get(locale)
        if own not in (None, "", []):
            return str(own).strip()
        for loc in ("zh-Hant", "en", *LOCALES):
            fallback = value.get(loc)
            if fallback not in (None, "", []):
                return str(fallback).strip()
        return ""
    return str(value or "").strip()


def _faction(pack: dict, slug: str) -> dict:
    for item in pack["factions"]:
        if item["slug"] == slug:
            return item
    raise SystemExit(f"missing pvp faction: {slug}")


def _switch(locale: str, current: str, pack: dict) -> str:
    labels = _need(pack["labels"], locale, "labels")
    bits = [
        f'<a class="pvp-switch-home{" is-current" if current == "competitive" else ""}" '
        f'href="{page_url(locale, "competitive")}"'
        f'{" aria-current=\"page\"" if current == "competitive" else ""}>'
        f'{esc(labels["overview"])}</a>'
    ]
    for item in pack["factions"]:
        here = item["slug"] == current
        bits.append(
            f'<a class="pvp-switch-f faction-{esc(item["key"])}{" is-current" if here else ""}" '
            f'href="{page_url(locale, item["slug"])}"'
            f'{" aria-current=\"page\"" if here else ""}>'
            f'<img src="{BASE}/assets/icons/pvp/crest_{esc(item["short"])}.png" alt="" width="20" height="20">'
            f'{esc(_need(item["name"], locale, item["slug"] + " name"))}</a>'
        )
    return (
        f'<nav class="pvp-switch" aria-label="{esc(labels["switch"])}">'
        + "".join(bits)
        + "</nav>"
    )


def pvp_portal_html(locale: str) -> str:
    pack = load_pack()
    labels = _need(pack["labels"], locale, "labels")
    cards = []
    for item in pack["factions"]:
        cards.append(
            f'<article class="pvp-card pvp-portal faction-{esc(item["key"])}">'
            f'<div class="pvp-card-head"><img src="{BASE}/assets/icons/pvp/crest_{esc(item["short"])}.png" '
            f'alt="" width="38" height="38"><h3>{esc(_need(item["name"], locale, item["slug"]))}</h3></div>'
            f'<p>{esc(_need(item["playstyle"], locale, item["slug"] + " playstyle"))}</p>'
            f'<a class="pvp-deck-btn" href="{page_url(locale, item["slug"])}">{esc(labels["cta"])}</a>'
            f"</article>"
        )
    return (
        f'<p class="pvp-portals-lead">{esc(labels["portals_lead"])}</p>'
        + _switch(locale, "competitive", pack)
        + f'<div class="pvp-portal-grid">{"".join(cards)}</div>'
    )


def render_pvp_faction(locale: str, slug: str) -> tuple[str, list[tuple[str, str]], str]:
    pack = load_pack()
    labels = _need(pack["labels"], locale, "labels")
    item = _faction(pack, slug)
    codex = _codex()
    title = _need(item["title"], locale, slug + " title")
    h2s = [
        ("pvp-identity", labels["h_identity"]),
        ("pvp-buildings", labels["h_buildings"]),
        ("pvp-units", labels["h_units"]),
        ("pvp-build", labels["h_build"]),
        ("pvp-plan", labels["h_plan"]),
    ]

    identity = "".join(f"<p>{esc(part)}</p>" for part in _need(item["identity"], locale, slug + " identity"))
    buildings = []
    for bldg in item["buildings"]:
        buildings.append(
            f'<div class="pvp-bldg"><img src="{BASE}/assets/icons/pvp/bldg_{esc(bldg["icon"])}.png" alt="" '
            f'width="34" height="34" loading="lazy"><div><strong>{esc(_need(bldg["name"], locale, "bldg"))}</strong>'
            f'<span>{esc(_need(bldg["role"], locale, "bldg role"))}</span></div></div>'
        )
    eff = item.get("efficiency") or {}
    eff_html = ""
    if eff:
        box = _need(eff, locale, slug + " efficiency")
        eff_html = (
            f'<div class="pvp-eff-box">'
            f'<div class="pvp-eff-bad"><strong>{esc(box["bad_title"])}</strong><span>{esc(box["bad"])}</span></div>'
            f'<div class="pvp-eff-good"><strong>{esc(box["good_title"])}</strong><span>{esc(box["good"])}</span></div>'
            f"</div>"
        )
    tech = "".join(f"<li>{esc(step)}</li>" for step in _need(item["tech"], locale, slug + " tech"))

    units = []
    for unit in item["units"]:
        entry = codex.get(unit["id"])
        if not entry:
            raise SystemExit(f"pvp faction unit missing from codex: {unit['id']}")
        raw_stats = entry.get("stats")
        stats = raw_stats if isinstance(raw_stats, dict) else {}
        name = _text(entry.get("name"), locale) or unit["id"]
        en_name = _text(entry.get("name"), "en")
        role = _text(entry.get("role"), locale)
        stat = " · ".join(part for part in (str(stats.get("hp") or "").strip(), str(stats.get("cost") or "").strip()) if part)
        produced = str(stats.get("building") or "").strip()
        produced_html = f'<span class="pvp-unit-role">{esc(labels["produced"])}: {esc(produced)}</span>' if produced else ""
        en_html = f'<span class="pvp-unit-en">{esc(en_name)}</span>' if en_name and en_name != name else ""
        href = page_url(locale, "units-codex") + "#unit-" + unit["id"]
        units.append(
            f'<div class="pvp-unit is-guide">'
            f'<img src="{BASE}/assets/icons/units/{esc(unit["img"])}.jpg" alt="{esc(en_name or name)}" '
            f'width="56" height="56" loading="lazy">'
            f'<div class="pvp-unit-meta">'
            f'<div class="pvp-unit-top"><strong>{esc(name)}</strong>'
            f'<span class="pvp-ubadge">{esc(_need(unit["tag"], locale, unit["id"]))}</span></div>'
            f"{en_html}"
            f'<span class="pvp-unit-st">{esc(stat)}</span>'
            f"{produced_html}"
            f'<span class="pvp-unit-role">{esc(role)}</span>'
            f'<a class="pvp-unit-link" href="{href}">{esc(labels["unit_link"])}</a>'
            f"</div></div>"
        )

    phases = []
    for key, label_key in (("early", "early"), ("mid", "mid"), ("late", "late")):
        steps = "".join(f"<li>{esc(step)}</li>" for step in _need(item["build"][key], locale, slug + " " + key))
        phases.append(
            f'<section class="pvp-phase" id="pvp-{key}"><h3>{esc(labels[label_key])}</h3><ol>{steps}</ol></section>'
        )
    plan = "".join(f"<li>{esc(step)}</li>" for step in _need(item["plan"], locale, slug + " plan"))
    traps = "".join(
        f'<p class="pvp-trap-line"><span class="pvp-tag tag-trap">{esc(labels["trap"])}</span> {esc(step)}</p>'
        for step in _need(item["traps"], locale, slug + " traps")
    )
    links = (
        f'<div class="pvp-links">'
        f'<a href="{page_url(locale, "competitive")}">{esc(labels["overview"])}</a>'
        f'<a href="{page_url(locale, "competitive")}#pvp-matchups">{esc(labels["matchups"])}</a>'
        f'<a href="{page_url(locale, "units-codex")}#{esc(item["key"])}">{esc(labels["codex"])}</a>'
        f'<a href="{page_url(locale, "commanders-equipment")}">{esc(labels["commanders"])}</a>'
        f"</div>"
    )
    html_body = (
        _switch(locale, slug, pack)
        + f'<p class="pvp-lede">{esc(_need(item["playstyle"], locale, slug + " playstyle"))}</p>'
        + f'<h2 id="pvp-identity">{esc(labels["h_identity"])}</h2>{identity}'
        + f'<h2 id="pvp-buildings">{esc(labels["h_buildings"])}</h2>'
        + f'<div class="pvp-bldg-row">{"".join(buildings)}</div>{eff_html}<ul class="pvp-tech">{tech}</ul>'
        + f'<h2 id="pvp-units">{esc(labels["h_units"])}</h2><div class="pvp-unit-grid">{"".join(units)}</div>'
        + f'<h2 id="pvp-build">{esc(labels["h_build"])}</h2>'
        + f'<p class="pvp-build-note">{esc(labels["build_note"])}</p>'
        + f'<div class="pvp-phases">{"".join(phases)}</div>'
        + f'<h2 id="pvp-plan">{esc(labels["h_plan"])}</h2><ul class="pvp-plan">{plan}</ul>{traps}{links}'
    )
    return html_body, h2s, title
