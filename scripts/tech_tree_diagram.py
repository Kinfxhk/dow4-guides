"""AoE2 / SC2-style tech-tree diagram for buildings-tech pages.

Image URLs are emitted only after the file is confirmed under src/icons/.
Inline SVGs omit xmlns so the body never contains a bare http URL.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
BASE = "/dow4-guides"
LOCALES = ["zh-Hant", "zh-Hans", "en", "ja", "ko"]

TREE_UI = {
    "zh-Hant": {
        "legend": "圖例",
        "bldg": "建築",
        "unit": "單位",
        "tech": "研究",
        "super": "超重型",
        "tree": "視覺科技樹",
        "tracks": "四陣營科技進程",
        "from": "來自",
    },
    "zh-Hans": {
        "legend": "图例",
        "bldg": "建筑",
        "unit": "单位",
        "tech": "研究",
        "super": "超重型",
        "tree": "视觉科技树",
        "tracks": "四阵营科技进程",
        "from": "来自",
    },
    "en": {
        "legend": "Legend",
        "bldg": "Building",
        "unit": "Unit",
        "tech": "Research",
        "super": "Super-Heavy",
        "tree": "Visual tech tree",
        "tracks": "Four-faction tech tracks",
        "from": "From",
    },
    "ja": {
        "legend": "凡例",
        "bldg": "建造物",
        "unit": "ユニット",
        "tech": "研究",
        "super": "超重装甲",
        "tree": "ビジュアルテックツリー",
        "tracks": "4陣営のテック進行",
        "from": "生産元",
    },
    "ko": {
        "legend": "범례",
        "bldg": "건물",
        "unit": "유닛",
        "tech": "연구",
        "super": "초중장갑",
        "tree": "시각 테크 트리",
        "tracks": "4진영 테크 진행",
        "from": "생산처",
    },
}

_SKIP_UNITS = {"lion-el-jonson", "skitarii-rangers-ruststalkers"}
_SUPER_IDS = {
    "spm-repulsor",
    "ork-gorkanaut",
    "nec-monolith",
    "nec-void-dragon",
    "knight-castellan",
}
_ALIASES = {
    "infiltrator squad": "infiltrators-eliminators",
    "eliminator squad": "infiltrators-eliminators",
}
_BLDG_ICONS = {
    "chapel barracks": "pvp/bldg_spm_barracks.png",
    "thunderhawk relay": "pvp/bldg_spm_relay.png",
    "boyz fort": "pvp/bldg_ork_fort.png",
    "beast snagga hut": "pvp/bldg_ork_snagga.png",
    "resurrection gallery": "pvp/bldg_nec_gallery.png",
    "protocol relay": "pvp/bldg_nec_buoy.png",
    "war cohort altar": "pvp/bldg_adm_prod1.png",
    "emanatus field generator": "pvp/bldg_adm_shield.png",
}
_CAT_ORDER = [
    "headquarters",
    "production",
    "attachment",
    "research",
    "fortification",
    "economy",
    "utility",
    "superheavy",
]
_UNIT_CACHE: list[dict] | None = None
_EMBLEMS = {
    "headquarters": (
        '<path d="M5 26V15l3-2V10h3v3l5-4 5 4v3h3v-3h3v5l3 2v11H5Z" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M13 26v-6h6v6" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    ),
    "production": (
        '<path d="M6 26V12h20v14" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M10 12V8h12v4M13 26v-7h6v7M6 16h20" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    ),
    "economy": (
        '<circle cx="16" cy="16" r="8" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M17.2 11.4 13.2 16.4h3.3L14.6 21.2" fill="currentColor"/>'
    ),
    "research": (
        '<circle cx="16" cy="16" r="4.2" fill="none" stroke="currentColor" stroke-width="1.6"/>'
        '<path d="M16 5.2v3.4M16 23.4v3.4M5.2 16h3.4M23.4 16h3.4M8.4 8.4l2.4 2.4M21.2 21.2l2.4 2.4M23.6 8.4l-2.4 2.4M10.8 21.2l-2.4 2.4" stroke="currentColor" stroke-width="1.5"/>'
    ),
    "fortification": (
        '<path d="M7 26V15l9-7 9 7v11" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M16 8V4.5M12.5 6h7M10 26v-6h12v6M7 18h18" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    ),
    "superheavy": (
        '<path d="M9 26l3-9h8l3 9M12 17l4-8 4 8M14 9V5h4v4M7 26h5M20 26h5" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    ),
    "attachment": (
        '<rect x="7" y="12" width="18" height="9" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M12 12V8h8v4M16 17v5M11 22h10" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    ),
    "utility": (
        '<path d="M16 26V13" stroke="currentColor" stroke-width="1.5"/>'
        '<circle cx="16" cy="9" r="3.2" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M8 16c2.4-2 5-3 8-3s5.6 1 8 3M6 21c3.2-2.6 6.4-3.8 10-3.8s6.8 1.2 10 3.8" fill="none" stroke="currentColor" stroke-width="1.4"/>'
    ),
}


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def page_url(locale: str, slug: str) -> str:
    if slug in ("", "index"):
        return f"{BASE}/{locale}/"
    return f"{BASE}/{locale}/{slug}/"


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


def _lab(labels: dict, key: str) -> str:
    value = labels.get(key)
    if not isinstance(value, str) or not value.strip():
        raise SystemExit(f"content/buildings-tech.json labels missing {key}")
    return value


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


def _need(value: object, locale: str, what: str):
    if not isinstance(value, dict) or locale not in value or value[locale] in (None, "", []):
        raise SystemExit(f"content/buildings-tech.json missing {locale} for {what}")
    return value[locale]


def _ui(locale: str, key: str) -> str:
    table = TREE_UI.get(locale) or TREE_UI["en"]
    return table.get(key) or TREE_UI["en"][key]


def _norm(text: object) -> str:
    raw = str(text or "").lower().replace("'", "").replace("’", "").replace("‘", "")
    raw = re.sub(r"\([^)]*\)", " ", raw)
    raw = re.sub(r"[^a-z0-9]+", " ", raw)
    return " ".join(raw.split())


def _frags(value: object) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip() and str(item).strip() != "—"]
    text = str(value or "").strip()
    if not text or text == "—":
        return []
    return [part.strip() for part in re.split(r"[·•|]", text) if part.strip() and part.strip() != "—"]


def _mentions(name: str, fragment: str) -> bool:
    needle = _norm(name)
    hay = _norm(fragment)
    if not needle or not hay:
        return False
    if len(needle) <= 4:
        return hay == needle
    return hay == needle or hay.startswith(needle + " ") or f" {needle} " in f" {hay} "


def _icon(rel: str) -> str | None:
    if not (ROOT / "src" / "icons" / rel).is_file():
        return None
    return f"{BASE}/assets/icons/{rel}"


def _svg_arrow() -> str:
    return (
        '<span class="rts-col-arrow" aria-hidden="true">'
        '<svg viewBox="0 0 36 24" width="36" height="24" focusable="false">'
        '<path d="M1 12H22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="square"/>'
        '<path d="M18 5.2 33 12 18 18.8Z" fill="currentColor"/>'
        "</svg></span>"
    )


def _emblem(category: str, size: int = 32) -> str:
    body = _EMBLEMS.get(category) or _EMBLEMS["utility"]
    return (
        f'<svg class="rts-emblem" viewBox="0 0 32 32" width="{size}" height="{size}" '
        f'focusable="false" aria-hidden="true">{body}</svg>'
    )


def _cost_pill(cost: object) -> str:
    raw = str(cost or "").strip()
    if not raw or raw == "—":
        return ""
    kept = []
    for part in (piece.strip() for piece in raw.split(",")):
        if not part or re.fullmatch(r"\d+s", part):
            continue
        kept.append(re.sub(r"\bPower\b", "Pwr", part))
    return " · ".join(kept)


def _time_pill(cost: object) -> str:
    match = re.search(r"\b(\d+s)\b", str(cost or ""))
    return match.group(1) if match else ""


def _load_units() -> list[dict]:
    global _UNIT_CACHE
    if _UNIT_CACHE is not None:
        return _UNIT_CACHE
    data = json.loads((CONTENT / "codex.json").read_text(encoding="utf-8"))
    found = []
    for entry in data.get("entries") or []:
        eid = str(entry.get("id") or "")
        if not eid or eid in _SKIP_UNITS or entry.get("kind") == "mechanic":
            continue
        image = str(entry.get("image") or "").strip()
        if not image.startswith("assets/icons/"):
            continue
        url = _icon(image[len("assets/icons/") :])
        if not url:
            continue
        name = entry.get("name") if isinstance(entry.get("name"), dict) else {}
        role = entry.get("role") if isinstance(entry.get("role"), dict) else {}
        found.append(
            {
                "id": eid,
                "faction": str(entry.get("faction") or ""),
                "kind": str(entry.get("kind") or ""),
                "name": name,
                "name_en": str(name.get("en") or eid),
                "role_en": str(role.get("en") or ""),
                "url": url,
            }
        )
    _UNIT_CACHE = found
    return found


def _match_unit(fragment: str, units: list[dict]) -> dict | None:
    folded = _norm(fragment)
    if len(folded) < 4:
        return None
    alias = _ALIASES.get(folded)
    if alias:
        for unit in units:
            if unit["id"] == alias:
                return unit
        return None
    exact = [unit for unit in units if _norm(unit["name_en"]) == folded]
    if len(exact) == 1:
        return exact[0]
    stripped = [unit for unit in units if _norm(unit["name_en"]).removesuffix(" squad") == folded]
    if len(stripped) == 1:
        return stripped[0]
    plural = [
        unit
        for unit in units
        if len(folded) >= 6 and _norm(unit["name_en"]).rstrip("s") == folded.rstrip("s")
    ]
    if len(plural) == 1:
        return plural[0]
    contained = [unit for unit in units if len(_norm(unit["name_en"])) >= 6 and _norm(unit["name_en"]) in folded]
    if contained:
        contained.sort(key=lambda unit: len(_norm(unit["name_en"])), reverse=True)
        best = _norm(contained[0]["name_en"])
        top = [unit for unit in contained if _norm(unit["name_en"]) == best]
        if len(top) == 1:
            return top[0]
    prefixed = [unit for unit in units if _norm(unit["name_en"]).startswith(folded + " ")]
    if prefixed and len(folded) >= 5:
        prefixed.sort(key=lambda unit: len(_norm(unit["name_en"])))
        shortest = len(_norm(prefixed[0]["name_en"]))
        top = [unit for unit in prefixed if len(_norm(unit["name_en"])) == shortest]
        if len(top) == 1:
            return top[0]
    roles = [
        unit
        for unit in units
        if unit["kind"] == "commander" and len(folded) >= 8 and folded in _norm(unit["role_en"])
    ]
    if len(roles) == 1:
        return roles[0]
    return None


def _blocked_by_building(fragment: str, buildings: list[dict]) -> bool:
    folded = _norm(fragment)
    for building in buildings:
        needle = _norm(building.get("name"))
        if needle and len(needle) >= 4 and (folded == needle or folded.startswith(needle + " ")):
            return True
    return False


def _cat_index(category: object) -> int:
    try:
        return _CAT_ORDER.index(str(category or ""))
    except ValueError:
        return len(_CAT_ORDER)


def _parent_score(building: dict, unit: dict) -> int:
    category = str(building.get("category") or "")
    order = (
        ["headquarters", "production", "research", "attachment", "fortification", "utility", "economy"]
        if unit["kind"] == "commander"
        else ["production", "headquarters", "research", "attachment", "fortification", "utility", "economy"]
    )
    try:
        return order.index(category)
    except ValueError:
        return 9


def _building_column(building: dict, tiers: list) -> int:
    if building.get("category") == "headquarters":
        return 0
    for index, tier in enumerate(tiers):
        if any(_mentions(str(building.get("name") or ""), frag) for frag in _frags(tier.get("unlocks"))):
            return index
    gate = _norm(building.get("tier"))
    for index, tier in enumerate(tiers):
        if gate and _norm(tier.get("gate")) == gate:
            return index
    return 0


def _research_column(row: dict, tiers: list, buildings: list, columns: list[int]) -> int:
    found = []
    gate = _norm(row.get("tier"))
    name = _norm(row.get("name"))
    for index, tier in enumerate(tiers):
        if gate and _norm(tier.get("gate")) == gate:
            found.append(index)
        if any(name == _norm(frag) for frag in _frags(tier.get("unlocks"))):
            found.append(index)
    for index, building in enumerate(buildings):
        if _norm(building.get("name")) == _norm(row.get("building")):
            found.append(columns[index])
        if any(name == _norm(frag) for frag in _frags(building.get("unlocks"))):
            found.append(columns[index])
    return max(found) if found else 0


def _assemble(item: dict) -> tuple[list[dict], list[dict], list[int]]:
    tiers = item.get("tiers") or []
    buildings = list(item.get("buildings") or [])
    units = [unit for unit in _load_units() if unit["faction"] == item.get("key")]
    research = [row for row in (item.get("research") or []) if row.get("available", True) is not False]
    columns = [_building_column(building, tiers) for building in buildings]
    boards = [{"buildings": [], "units": [], "research": [], "supers": [], "chips": []} for _ in tiers]
    research_names = {_norm(row.get("name")) for row in research}
    seen: set[str] = set()

    def parents_for(unit: dict) -> list[int]:
        hits = []
        for index, building in enumerate(buildings):
            if _norm(building.get("name")) == _norm(unit["name_en"]):
                hits.append(index)
                continue
            for frag in _frags(building.get("unlocks")):
                if _blocked_by_building(frag, buildings) and _norm(frag) != _norm(unit["name_en"]):
                    continue
                hit = _match_unit(frag, units)
                if hit and hit["id"] == unit["id"]:
                    hits.append(index)
                    break
        return hits

    def choose_parent(cands: list[int], unit: dict) -> int | None:
        if not cands:
            return None
        return sorted(cands, key=lambda index: (_parent_score(buildings[index], unit), index))[0]

    def place_unit(unit: dict, column: int, parent: int | None, fragment: str) -> None:
        if unit["id"] in seen or not (0 <= column < len(boards)):
            return
        seen.add(unit["id"])
        record = {"unit": unit, "parent": parent, "fragment": fragment}
        super_parent = parent is not None and buildings[parent].get("category") == "superheavy"
        if unit["id"] in _SUPER_IDS or super_parent:
            boards[column]["supers"].append(record)
        else:
            boards[column]["units"].append(record)

    for index, tier in enumerate(tiers):
        for frag in _frags(tier.get("unlocks")):
            blocked = _blocked_by_building(frag, buildings)
            if blocked and _norm(frag) not in {_norm(unit["name_en"]) for unit in units}:
                continue
            if _norm(frag) in research_names:
                continue
            if blocked and not any(_norm(unit["name_en"]) == _norm(frag) for unit in units):
                continue
            hit = _match_unit(frag, units)
            if not hit:
                continue
            if blocked and _norm(hit["name_en"]) != _norm(frag):
                continue
            cands = parents_for(hit)
            same = [cand for cand in cands if columns[cand] == index]
            place_unit(hit, index, choose_parent(same or cands, hit), frag)

    for index, building in enumerate(buildings):
        for frag in _frags(building.get("unlocks")):
            if _blocked_by_building(frag, buildings) and _norm(frag) != _norm(building.get("name")):
                continue
            hit = _match_unit(frag, units)
            if not hit or hit["id"] in seen:
                continue
            place_unit(hit, columns[index], index, frag)

    for index, building in enumerate(buildings):
        if building.get("category") == "superheavy":
            continue
        boards[columns[index]]["buildings"].append(index)
    for board in boards:
        board["buildings"].sort(key=lambda index: (_cat_index(buildings[index].get("category")), index))

    for row in research:
        column = _research_column(row, tiers, buildings, columns)
        named = None
        listers = []
        for index, building in enumerate(buildings):
            if columns[index] != column or building.get("category") == "superheavy":
                continue
            if _norm(building.get("name")) == _norm(row.get("building")):
                named = index
            if any(_norm(row.get("name")) == _norm(frag) for frag in _frags(building.get("unlocks"))):
                listers.append(index)
        boards[column]["research"].append({"row": row, "parent": named if named is not None else (listers[0] if listers else None)})

    for index, tier in enumerate(tiers):
        for frag in _frags(tier.get("unlocks")):
            folded = _norm(frag)
            building_hit = next(
                (bindex for bindex, building in enumerate(buildings) if _mentions(str(building.get("name") or ""), frag)),
                None,
            )
            if building_hit is not None and columns[building_hit] == index:
                continue
            if folded in research_names:
                continue
            hit = _match_unit(frag, units)
            if hit and hit["id"] in seen:
                continue
            boards[index]["chips"].append(frag)
    return boards, buildings, columns


def _unit_label(unit: dict, locale: str) -> str:
    return _text(unit["name"], locale) or unit["name_en"]


def _unit_tile(locale: str, unit: dict, label: str) -> str:
    href = page_url(locale, "units-codex") + "#unit-" + unit["id"]
    return (
        f'<a class="rts-node-unit" href="{esc(href)}">'
        f'<img src="{esc(unit["url"])}" alt="" width="36" height="36" loading="lazy">'
        f"<span>{esc(label)}</span></a>"
    )


def _bldg_face(building: dict) -> str:
    rel = _BLDG_ICONS.get(_norm(building.get("name")))
    if rel:
        url = _icon(rel)
        if url:
            return f'<img src="{esc(url)}" alt="" width="32" height="32" loading="lazy">'
    return _emblem(str(building.get("category") or "utility"), 32)


def _research_node(locale: str, row: dict) -> str:
    name = _plain(row.get("name"), locale) or "—"
    effect = _text(row.get("effect"), locale)
    timing = _time_pill(row.get("cost"))
    label = f"{name}. {effect}" if effect else name
    time_html = f'<span class="rts-tech-time">{esc(timing)}</span>' if timing else ""
    effect_html = f'<span class="rts-tech-effect">{esc(effect)}</span>' if effect else ""
    return (
        "<li>"
        f'<span class="rts-node-tech" aria-label="{esc(label)}">'
        f'{_emblem("research", 16)}'
        f'<span class="rts-tech-copy"><span class="rts-tech-name">{esc(name)}</span>{effect_html}</span>'
        f"{time_html}</span></li>"
    )


def _from_line(locale: str, name: str) -> str:
    if not name or name == "—":
        return ""
    return f'<p class="rts-from"><span>{esc(_ui(locale, "from"))}</span> {esc(name)}</p>'


def _branch(locale: str, records: list[dict]) -> str:
    if not records:
        return ""
    ordered = sorted(records, key=lambda rec: (0 if rec["unit"]["kind"] == "commander" else 1))
    items = "".join(
        f'<li>{_unit_tile(locale, rec["unit"], _unit_label(rec["unit"], locale))}</li>' for rec in ordered
    )
    return f'<ul class="rts-branch">{items}</ul>'


def _tech_list(locale: str, records: list[dict]) -> str:
    if not records:
        return ""
    return f'<ul class="rts-techs">{"".join(_research_node(locale, rec["row"]) for rec in records)}</ul>'


def _super_card(locale: str, rec: dict, buildings: list[dict]) -> str:
    unit = rec["unit"]
    label = _unit_label(unit, locale)
    source = next((building for building in buildings if _norm(building.get("name")) == _norm(unit["name_en"])), None)
    cost = _cost_pill(source.get("cost")) if source else ""
    cost_html = f'<span class="rts-cost">{esc(cost)}</span>' if cost else ""
    href = page_url(locale, "units-codex") + "#unit-" + unit["id"]
    return (
        f'<a class="rts-node-super" href="{esc(href)}">'
        f'<img src="{esc(unit["url"])}" alt="" width="48" height="48" loading="lazy">'
        f'<span class="rts-super-copy"><span class="rts-super-kicker">{esc(_ui(locale, "super"))}</span>'
        f"<strong>{esc(label)}</strong>{cost_html}</span></a>"
    )


def _legend(locale: str) -> str:
    ui_legend = _ui(locale, "legend")
    items = [
        ("is-bldg", _emblem("headquarters", 16), _ui(locale, "bldg")),
        ("is-unit", "", _ui(locale, "unit")),
        ("is-tech", _emblem("research", 16), _ui(locale, "tech")),
        ("is-super", _emblem("superheavy", 16), _ui(locale, "super")),
    ]
    bits = [
        f'<span class="rts-legend-item {kind}" role="listitem">'
        f'<span class="rts-swatch" aria-hidden="true">{icon}</span>{esc(label)}</span>'
        for kind, icon, label in items
    ]
    return f'<div class="rts-legend" role="list" aria-label="{esc(ui_legend)}">{"".join(bits)}</div>'


def _column(locale: str, labels: dict, tier: dict, board: dict, buildings: list[dict]) -> str:
    gate = _plain(tier.get("gate"), locale)
    title = _text(tier.get("title"), locale) or gate or "—"
    prereq = _text(tier.get("prereq"), locale)
    prereq_html = f'<p class="tech-prereq rts-prereq">{esc(prereq)}</p>' if prereq else ""
    head = (
        '<header class="rts-col-head">'
        f'<span class="tech-gate">{esc(gate) if gate else "—"}</span>'
        f"<h3>{esc(title)}</h3>{prereq_html}</header>"
    )
    body = ['<div class="rts-nodes">']
    used_units: set[str] = set()
    used_tech: set[int] = set()
    for bindex in board["buildings"]:
        building = buildings[bindex]
        name = _plain(building.get("name"), locale) or "—"
        role = _text(building.get("role"), locale)
        cost = _cost_pill(building.get("cost"))
        cat = _cat(labels, building.get("category"), locale)
        cost_html = f'<span class="rts-cost">{esc(cost)}</span>' if cost else ""
        cat_html = f'<span class="rts-cat">{esc(cat)}</span>' if cat else ""
        role_html = f'<span class="rts-bldg-role">{esc(role)}</span>' if role else ""
        children = [rec for rec in board["units"] if rec["parent"] == bindex]
        techs = [rec for rec in board["research"] if rec["parent"] == bindex]
        used_units.update(rec["unit"]["id"] for rec in children)
        used_tech.update(id(rec["row"]) for rec in techs)
        body.append(
            f'<div class="rts-node-bldg">'
            f'<div class="rts-bldg-main"><span class="rts-ico">{_bldg_face(building)}</span>'
            f'<span class="rts-bldg-copy">{cat_html}<strong>{esc(name)}</strong>{cost_html}{role_html}</span></div>'
            f"{_branch(locale, children)}{_tech_list(locale, techs)}</div>"
        )
    orphans: dict[str, list] = {}
    for rec in board["units"]:
        if rec["unit"]["id"] in used_units:
            continue
        parent = rec["parent"]
        source = _plain(buildings[parent].get("name"), locale) if parent is not None else ""
        orphans.setdefault(source, []).append(rec)
    for source, records in orphans.items():
        body.append(f'<div class="rts-orphans">{_from_line(locale, source)}{_branch(locale, records)}</div>')
    tech_orphans: dict[str, list] = {}
    for rec in board["research"]:
        if id(rec["row"]) in used_tech:
            continue
        source = _plain(rec["row"].get("building"), locale)
        tech_orphans.setdefault(source, []).append(rec)
    for source, records in tech_orphans.items():
        body.append(f'<div class="rts-orphans">{_from_line(locale, source)}{_tech_list(locale, records)}</div>')
    for rec in board["supers"]:
        body.append(_super_card(locale, rec, buildings))
    if board["chips"]:
        chips = "".join(f"<li>{esc(chip)}</li>" for chip in board["chips"])
        body.append(f'<p class="rts-kicker">{esc(_lab(labels, "unlocks"))}</p><ul class="rts-misc">{chips}</ul>')
    body.append("</div>")
    return f'<section class="tech-step"><div class="rts-col">{head}{"".join(body)}</div></section>'


def render_faction_tree(locale: str, labels: dict, item: dict) -> str:
    tiers = item.get("tiers") or []
    if not tiers:
        return ""
    boards, buildings, _columns = _assemble(item)
    key = esc(item["key"])
    columns = []
    for index, tier in enumerate(tiers):
        if index:
            columns.append(_svg_arrow())
        columns.append(_column(locale, labels, tier, boards[index], buildings))
    return (
        f'<div class="rts-tree-wrap faction-{key}">'
        f"{_legend(locale)}"
        f'<div class="tech-flow faction-{key} rts-tree-board" tabindex="0" role="region" '
        f'aria-label="{esc(_ui(locale, "tree"))}">{"".join(columns)}</div></div>'
    )


def render_overview_tracks(locale: str, labels: dict, factions: list) -> str:
    rows = []
    for item in factions:
        miles = []
        for index, tier in enumerate(item.get("tiers") or []):
            if index:
                miles.append(_svg_arrow())
            gate = _plain(tier.get("gate"), locale) or "—"
            title = _text(tier.get("title"), locale)
            title_html = (
                f'<span class="rts-mile-title">{esc(title)}</span>'
                if title and _norm(title) != _norm(gate)
                else ""
            )
            miles.append(
                f'<span class="rts-mile"><span class="rts-mile-gate">{esc(gate)}</span>{title_html}</span>'
            )
        short = str(item.get("short") or "")
        crest_rel = f"pvp/crest_{short}.png"
        crest = _icon(crest_rel)
        if not crest:
            raise SystemExit(f"missing faction crest: {crest_rel}")
        name = esc(_need(item["name"], locale, item["slug"] + " name"))
        rows.append(
            f'<div class="rts-track faction-{esc(item["key"])}">'
            f'<a class="rts-track-id" href="{page_url(locale, item["slug"])}"><img src="{esc(crest)}" alt="" width="28" height="28">'
            f"<strong>{name}</strong></a>"
            f'<div class="rts-track-rail">{"".join(miles)}</div>'
            f'<a class="rts-track-go" href="{page_url(locale, item["slug"])}">{esc(_lab(labels, "cta"))}</a></div>'
        )
    return (
        f'<div class="rts-tracks" aria-label="{esc(_ui(locale, "tracks"))}">{"".join(rows)}</div>'
    )
