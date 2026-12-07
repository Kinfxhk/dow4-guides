"""Buildings and tech-tree pages. Loaded by scripts/build.py."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
BASE = "/dow4-guides"
LOCALES = ["zh-Hant", "zh-Hans", "en", "ja", "ko"]
TECH_OVERVIEW_SLUG = "buildings-tech"
TECH_FACTION_SLUGS = [
    "tech-space-marines",
    "tech-orks",
    "tech-necrons",
    "tech-adeptus-mechanicus",
]
_URL = re.compile(r"https?://")
SRC_HEADING = {
    "zh-Hant": "來源",
    "zh-Hans": "来源",
    "en": "Sources",
    "ja": "出典",
    "ko": "출처",
}
# Host labels live in scripts/tech_pages.py (imported as HOST_LABELS).
HOST_LABELS = {
    "store.steampowered.com": "Steam",
    "api.steampowered.com": "Steam API",
    "cdn.akamai.steamstatic.com": "Steam manual",
    "www.deepsilver.com": "Deep Silver",
    "deepsilver.com": "Deep Silver",
    "presse.plaion.com": "PLAION",
    "press.plaion.com": "PLAION",
    "to.plaion.com": "PLAION",
    "dawnofwar4.com": "dawnofwar4.com",
    "www.dawnofwar4.com": "dawnofwar4.com",
    "www.warhammer-community.com": "Warhammer Community",
    "dow.fandom.com": "Fandom",
    "dow4.wiki": "dow4.wiki",
    "game.wiki": "game.wiki",
    "www.pcgames.de": "PC Games",
    "www.gamesradar.com": "GamesRadar+",
    "www.techradar.com": "TechRadar",
    "www.pcgamer.com": "PC Gamer",
    "www.reddit.com": "Reddit",
    "help.relic.com": "Relic Help",
    "wh40k.lexicanum.com": "Lexicanum",
    "en.wikipedia.org": "Wikipedia",
    "segaretro.org": "Sega Retro",
    "www.feralinteractive.com": "Feral",
    "dawnofwar2.wiki.gg": "Dawn of War II wiki",
    "strategywiki.org": "StrategyWiki",
    "www.ign.com": "IGN",
    "www.gamespot.com": "GameSpot",
    "www.metacritic.com": "Metacritic",
    "www.dawnofwar4db.com": "DawnOfWar4DB",
    "dawnofwar4db.com": "DawnOfWar4DB",
    "metabot.gg": "Metabot",
    "www.metabot.gg": "Metabot",
    "dawnofwar4.wiki.fextralife.com": "Fextralife",
    "dawnofwar4.wikitactics.com": "WikiTactics",
    "allthings.how": "AllThings.How",
    "www.allthings.how": "AllThings.How",
    "gamerblurb.com": "GamerBlurb",
    "www.gamerblurb.com": "GamerBlurb",
    "guides-factory.com": "Guides Factory",
    "www.guides-factory.com": "Guides Factory",
    "thegameswiki.com": "TheGamesWiki",
    "www.thegameswiki.com": "TheGamesWiki",
    "dow4guides.com": "DoW4 Guides",
    "www.dow4guides.com": "DoW4 Guides",
    "dow4stats.com": "DoW4Stats",
    "www.dow4stats.com": "DoW4Stats",
}


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def page_url(locale: str, slug: str) -> str:
    if slug in ("", "index"):
        return f"{BASE}/{locale}/"
    return f"{BASE}/{locale}/{slug}/"


def _need(value: object, locale: str, what: str):
    if not isinstance(value, dict) or locale not in value or value[locale] in (None, "", []):
        raise SystemExit(f"content/buildings-tech.json missing {locale} for {what}")
    return value[locale]


def _lab(labels: dict, key: str) -> str:
    value = labels.get(key)
    if not isinstance(value, str) or not value.strip():
        raise SystemExit(f"content/buildings-tech.json labels missing {key}")
    return value


def load_pack() -> dict:
    data = json.loads((CONTENT / "buildings-tech.json").read_text(encoding="utf-8"))
    factions = data.get("factions") or []
    slugs = [item.get("slug") for item in factions]
    if slugs != TECH_FACTION_SLUGS:
        raise SystemExit(f"tech faction slug order mismatch: {slugs}")
    return data


def tech_updated() -> str:
    raw = str(load_pack().get("updated") or "").strip()
    return raw[:10] or "2026-12-04"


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


def _plain(value: object, locale: str) -> str:
    if value is None or isinstance(value, bool):
        return ""
    if isinstance(value, dict):
        if any(loc in value for loc in LOCALES):
            return _text(value, locale)
        parts = []
        for key, item in value.items():
            shown = _plain(item, locale)
            if shown:
                parts.append(shown if str(key).isdigit() else f"{key}: {shown}")
        return " · ".join(parts)
    if isinstance(value, list):
        return " · ".join(part for part in (_plain(item, locale) for item in value) if part)
    return str(value).strip()


def _faction(pack: dict, slug: str) -> dict:
    for item in pack["factions"]:
        if item["slug"] == slug:
            return item
    raise SystemExit(f"missing tech faction: {slug}")


def _host_label(url: str) -> str:
    host = urlparse(url).netloc.lower()
    if host in HOST_LABELS:
        return HOST_LABELS[host]
    if host.startswith("www."):
        host = host[4:]
    return host or url


def _source_items(pack: dict, slug: str | None) -> list:
    found: list = []
    if slug is None:
        found.extend(pack.get("sources") or [])
        overview = pack.get("overview") or {}
        if isinstance(overview, dict):
            found.extend(overview.get("sources") or [])
        for item in pack.get("factions") or []:
            found.extend(item.get("sources") or [])
        return found
    return list(_faction(pack, slug).get("sources") or [])


def _sources_note(urls: list, locale: str) -> str:
    """Same markup as build.py sources_note_html / source_item_html. URLs stay here, never in the body."""
    cleaned: list[tuple[str, str]] = []
    seen: set[str] = set()
    for item in urls:
        label = ""
        if isinstance(item, dict):
            url = str(item.get("url") or "").strip()
            label = str(item.get("label") or "").strip()
        else:
            url = str(item or "").strip()
        if not url.startswith(("http://", "https://")) or url in seen:
            continue
        seen.add(url)
        cleaned.append((url, label or _host_label(url)))
    if not cleaned:
        return ""
    rows = []
    for number, (url, label) in enumerate(cleaned, 1):
        # Tech pages have no inline #cite-N anchors. A back-link fails check_built_links.
        rows.append(
            f'<li id="src-{number}">'
            f'<span class="src-back">({number})</span> '
            f'<span class="src-label">{esc(label)}</span> '
            f'<a class="src-url" href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(url)}</a>'
            f"</li>"
        )
    heading = SRC_HEADING[locale]
    return (
        f'<section class="sources-note" aria-labelledby="page-sources">'
        f'<h2 id="page-sources">{esc(heading)}</h2>'
        f'<ol class="src-list">{"".join(rows)}</ol>'
        f"</section>"
    )


def _guard(html_body: str, what: str) -> str:
    if _URL.search(html_body):
        raise SystemExit(f"tech page HTML contains a bare URL ({what})")
    return html_body


def _switch(locale: str, current: str, pack: dict) -> str:
    labels = _need(pack["labels"], locale, "labels")
    home = current == TECH_OVERVIEW_SLUG
    home_attr = ' aria-current="page"' if home else ""
    bits = [
        f'<a class="pvp-switch-home{" is-current" if home else ""}" '
        f'href="{page_url(locale, TECH_OVERVIEW_SLUG)}"{home_attr}>'
        f"{esc(_lab(labels, 'overview_nav'))}</a>"
    ]
    for item in pack["factions"]:
        here = item["slug"] == current
        here_attr = ' aria-current="page"' if here else ""
        bits.append(
            f'<a class="pvp-switch-f faction-{esc(item["key"])}{" is-current" if here else ""}" '
            f'href="{page_url(locale, item["slug"])}"{here_attr}>'
            f'<img src="{BASE}/assets/icons/pvp/crest_{esc(item["short"])}.png" alt="" width="20" height="20">'
            f'{esc(_need(item["name"], locale, item["slug"] + " name"))}</a>'
        )
    return (
        f'<nav class="pvp-switch" aria-label="{esc(_lab(labels, "switch_aria"))}">'
        + "".join(bits)
        + "</nav>"
    )


def _stamp(labels: dict, pack: dict) -> str:
    bits = []
    badge = labels.get("data_badge")
    badge_text = badge.strip() if isinstance(badge, str) else ""
    if badge_text:
        bits.append(f'<span class="tech-badge">{esc(badge_text)}</span>')
    patch = str(pack.get("patch_label") or "").strip()
    if patch and patch.lower() != badge_text.lower():
        bits.append(f'<span class="tech-patch">{esc(patch)}</span>')
    if not bits:
        return ""
    return f'<p class="tech-stamp">{"".join(bits)}</p>'


def _links(locale: str, labels: dict, item: dict | None = None) -> str:
    if item is None:
        anchors = [
            (page_url(locale, "units-codex"), _lab(labels, "link_codex")),
            (page_url(locale, "competitive"), _lab(labels, "link_pvp")),
            (page_url(locale, "factions"), _lab(labels, "link_factions")),
        ]
    else:
        anchors = [
            (page_url(locale, TECH_OVERVIEW_SLUG), _lab(labels, "link_overview")),
            (page_url(locale, "units-codex") + "#" + item["key"], _lab(labels, "link_codex")),
            (page_url(locale, item["pvp_slug"]), _lab(labels, "link_pvp")),
            (page_url(locale, "factions"), _lab(labels, "link_factions")),
        ]
    bits = "".join(f'<a href="{href}">{esc(text)}</a>' for href, text in anchors)
    return f'<div class="pvp-links">{bits}</div>'


def _table(headers: list[str], rows: list[list[str]], label: str) -> str:
    head = "".join(f"<th>{esc(name)}</th>" for name in headers)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    return (
        f'<div class="tech-table-wrap" tabindex="0" role="region" aria-label="{esc(label)}">'
        f'<table class="tech-table">'
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def _dash(text: str) -> str:
    return esc(text) if text else "—"


def _cat(labels: dict, category: object, locale: str) -> str:
    raw = _plain(category, locale)
    cats = labels.get("cats") or {}
    if isinstance(cats, dict) and raw:
        mapped = cats.get(raw)
        if isinstance(mapped, dict):
            return _text(mapped, locale) or raw
        if isinstance(mapped, str) and mapped.strip():
            return mapped.strip()
    return raw


def _flow(locale: str, labels: dict, item: dict) -> str:
    from tech_tree_diagram import render_faction_tree

    return render_faction_tree(locale, labels, item)


def _tracks(locale: str, labels: dict, factions: list) -> str:
    from tech_tree_diagram import render_overview_tracks

    return render_overview_tracks(locale, labels, factions)


def _building_rows(locale: str, labels: dict, buildings: list) -> list[list[str]]:
    rows = []
    for bldg in buildings:
        role = _text(bldg.get("role"), locale)
        role_html = f'<span class="tech-role">{esc(role)}</span>' if role else ""
        rows.append(
            [
                f"<strong>{_dash(_plain(bldg.get('name'), locale))}</strong>{role_html}",
                _dash(_cat(labels, bldg.get("category"), locale)),
                _dash(_plain(bldg.get("tier"), locale)),
                _dash(_plain(bldg.get("cost"), locale)),
                _dash(_plain(bldg.get("stats"), locale)),
                _dash(_plain(bldg.get("unlocks"), locale)),
            ]
        )
    return rows


def _research_headers(labels: dict, include_time: bool) -> list[str]:
    headers = [
        _lab(labels, "col_tech"),
        _lab(labels, "col_source_bldg"),
        _lab(labels, "col_tier"),
        _lab(labels, "col_cost"),
    ]
    if include_time:
        headers.append(_lab(labels, "col_time"))
    headers.append(_lab(labels, "col_effect"))
    return headers


def _research_row(locale: str, item: dict, include_time: bool) -> list[str]:
    row = [
        _dash(_plain(item.get("name"), locale)),
        _dash(_plain(item.get("building"), locale)),
        _dash(_plain(item.get("tier"), locale)),
        _dash(_plain(item.get("cost"), locale)),
    ]
    if include_time:
        row.append(_dash(_plain(item.get("time"), locale)))
    row.append(_dash(_text(item.get("effect"), locale)))
    return row


def _research(locale: str, labels: dict, research: list) -> str:
    playable = [item for item in research if item.get("available", True) is not False]
    locked = [item for item in research if item.get("available", True) is False]
    include_time = any(_plain(item.get("time"), locale) for item in research)
    headers = _research_headers(labels, include_time)
    parts = []
    if playable:
        parts.append(_table(headers, [_research_row(locale, item, include_time) for item in playable], _lab(labels, "h_research")))
    if locked:
        summary = _lab(labels, "unresearchable_summary")
        parts.append(
            f'<details class="tech-unavail"><summary>{esc(summary)} ({len(locked)})</summary>'
            + _table(headers, [_research_row(locale, item, include_time) for item in locked], summary)
            + "</details>"
        )
    return "".join(parts)


def _notes(notes: list) -> str:
    items = "".join(f"<li>{esc(note)}</li>" for note in notes)
    return f'<ul class="tech-notes">{items}</ul>'


def _compare(locale: str, labels: dict, rows: list) -> str:
    headers = [
        _lab(labels, "col_faction"),
        _lab(labels, "col_gate"),
        _lab(labels, "col_hq"),
        _lab(labels, "col_outpost"),
        _lab(labels, "col_research_bldg"),
        _lab(labels, "col_superheavy"),
    ]
    body = []
    for row in rows:
        name = esc(_need(row["name"], locale, str(row.get("slug") or "compare") + " name"))
        crest = f'{BASE}/assets/icons/pvp/crest_{esc(row["short"])}.png'
        faction = (
            f'<a class="tech-faction-link faction-{esc(row["key"])}" href="{page_url(locale, row["slug"])}">'
            f'<img src="{crest}" alt="" width="22" height="22">{name}</a>'
        )
        body.append(
            [
                faction,
                _dash(_plain(row.get("gate"), locale)),
                _dash(_plain(row.get("hq"), locale)),
                _dash(_plain(row.get("outpost"), locale)),
                _dash(_plain(row.get("research_bldg"), locale)),
                _dash(_plain(row.get("superheavy"), locale)),
            ]
        )
    return _table(headers, body, _lab(labels, "h_compare"))


def _portals(locale: str, labels: dict, factions: list) -> str:
    cards = []
    for item in factions:
        cards.append(
            f'<article class="pvp-card pvp-portal faction-{esc(item["key"])}">'
            f'<div class="pvp-card-head"><img src="{BASE}/assets/icons/pvp/crest_{esc(item["short"])}.png" '
            f'alt="" width="38" height="38"><h3>{esc(_need(item["name"], locale, item["slug"]))}</h3></div>'
            f'<p>{esc(_need(item["lede"], locale, item["slug"] + " lede"))}</p>'
            f'<a class="pvp-deck-btn" href="{page_url(locale, item["slug"])}">{esc(_lab(labels, "cta"))}</a>'
            f"</article>"
        )
    return f'<div class="pvp-portal-grid">{"".join(cards)}</div>'


def _overview(locale: str, pack: dict) -> tuple[str, list[tuple[str, str]], str, str]:
    labels = _need(pack["labels"], locale, "labels")
    overview = pack.get("overview") or {}
    title = _lab(labels, "overview_title")
    h2s = [
        ("tech-compare", _lab(labels, "h_compare")),
        ("tech-factions", _lab(labels, "h_factions")),
    ]
    lede = _need(overview["lede"], locale, "overview lede")
    html_body = (
        _switch(locale, TECH_OVERVIEW_SLUG, pack)
        + f'<p class="pvp-lede">{esc(lede)}</p>'
        + _stamp(labels, pack)
        + f'<h2 id="tech-compare">{esc(h2s[0][1])}</h2>'
        + _tracks(locale, labels, pack["factions"])
        + _compare(locale, labels, overview.get("compare_rows") or [])
        + f'<h2 id="tech-factions">{esc(h2s[1][1])}</h2>'
        + _portals(locale, labels, pack["factions"])
        + _links(locale, labels)
    )
    return _guard(html_body, TECH_OVERVIEW_SLUG), h2s, title, _sources_note(_source_items(pack, None), locale)


def _faction_page(locale: str, slug: str, pack: dict) -> tuple[str, list[tuple[str, str]], str, str]:
    labels = _need(pack["labels"], locale, "labels")
    item = _faction(pack, slug)
    title = _need(item["title"], locale, slug + " title")
    h2s = [
        ("tech-tree", _lab(labels, "h_tree")),
        ("tech-buildings", _lab(labels, "h_buildings")),
        ("tech-research", _lab(labels, "h_research")),
        ("tech-notes", _lab(labels, "h_notes")),
    ]
    building_headers = [
        _lab(labels, "col_building"),
        _lab(labels, "col_category"),
        _lab(labels, "col_tier"),
        _lab(labels, "col_cost"),
        _lab(labels, "col_stats"),
        _lab(labels, "col_unlocks"),
    ]
    html_body = (
        _switch(locale, slug, pack)
        + f'<p class="pvp-lede">{esc(_need(item["lede"], locale, slug + " lede"))}</p>'
        + f'<p class="tech-mechanic">{esc(_need(item["mechanic"], locale, slug + " mechanic"))}</p>'
        + _stamp(labels, pack)
        + f'<h2 id="tech-tree">{esc(h2s[0][1])}</h2>'
        + _flow(locale, labels, item)
        + f'<h2 id="tech-buildings">{esc(h2s[1][1])}</h2>'
        + _table(building_headers, _building_rows(locale, labels, item.get("buildings") or []), h2s[1][1])
        + f'<h2 id="tech-research">{esc(h2s[2][1])}</h2>'
        + _research(locale, labels, item.get("research") or [])
        + f'<h2 id="tech-notes">{esc(h2s[3][1])}</h2>'
        + _notes(_need(item["notes"], locale, slug + " notes"))
        + _links(locale, labels, item)
    )
    return _guard(html_body, slug), h2s, title, _sources_note(_source_items(pack, slug), locale)


def render_tech_overview(locale: str) -> tuple[str, list[tuple[str, str]], str, str]:
    return _overview(locale, load_pack())


def render_tech_faction(locale: str, slug: str) -> tuple[str, list[tuple[str, str]], str, str]:
    return _faction_page(locale, slug, load_pack())
