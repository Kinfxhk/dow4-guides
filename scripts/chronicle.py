"""Campaign chronicle for insertion at the top of the campaign page.

``chronicle(locale)`` returns a self-contained HTML fragment. It does not
describe endings. Mission advice stays outside the spoiler gates so save
and crash warnings remain reachable. Opening lore and fan leads stay
collapsed.

Primary material is ``content/dow4/pages/{locale}/`` campaign,
characters-story, and easter-eggs. Heading fragments are computed with
the same rules as ``scripts/build.py`` (``slug_anchor`` plus the
beginner/advanced override) so links hit the built pages.

Handle: chronicle

Stable anchors (every locale):
  chronicle, chronicle-title, chronicle-nav,
  chronicle-advice, chronicle-advice-title,
  chronicle-order, chronicle-types, chronicle-count, chronicle-play,
  chronicle-saves, chronicle-crash,
  chronicle-lore, chronicle-clock, chronicle-join, chronicle-forks,
  chronicle-eggs, chronicle-index, chronicle-endings
"""

from __future__ import annotations

import re
import sys
from html import escape
from pathlib import Path

LOCALES = ("zh-Hant", "zh-Hans", "en", "ja", "ko")
HANDLE = "chronicle"
ANCHORS = (
    "chronicle",
    "chronicle-title",
    "chronicle-nav",
    "chronicle-advice",
    "chronicle-advice-title",
    "chronicle-order",
    "chronicle-types",
    "chronicle-count",
    "chronicle-play",
    "chronicle-saves",
    "chronicle-crash",
    "chronicle-lore",
    "chronicle-clock",
    "chronicle-join",
    "chronicle-forks",
    "chronicle-eggs",
    "chronicle-index",
    "chronicle-endings",
)

_ROOT = Path(__file__).resolve().parents[1]
_PAGES = _ROOT / "content" / "dow4" / "pages"
_H2 = re.compile(r"^## (.+)$", re.M)

URL = {
    "ds": "https://www.deepsilver.com/games/dawn-of-war-iv",
    "overview": "https://www.deepsilver.com/games/dawn-of-war-iv/news/official-game-overview-trailer",
    "beta": "https://www.deepsilver.com/games/dawn-of-war-iv/news/game-overview-trailer-previews-closed-beta",
    "steam_launch": "https://store.steampowered.com/news/app/2272360/view/1850460852999539",
    "pcgames": "https://www.pcgames.de/Dawn-of-War-4-Spiel-75354/Specials/Vorschau-Preview-Hands-on-Warhammer-40k-1557336/",
    "radar": "https://www.gamesradar.com/games/real-time-strategy/warhammer-40-000-dawn-of-war-4-review/",
    "ama2": "https://www.reddit.com/r/dawnofwar/comments/1pjfbqq/dawn_of_war_4_second_developer_ama/",
    "ama1": "https://www.reddit.com/r/dawnofwar/comments/1nvgm3z/dawn_of_war_iv_ama_the_developers_answer_your/",
    "crash": "https://www.reddit.com/r/dawnofwar/comments/1yas16q/actual_game_breaking_bug/",
    "saves": "https://www.reddit.com/r/dawnofwar/comments/1ye6dw5/manual_saves_not_working/",
    "saves_steam": "https://steamcommunity.com/app/2272360/discussions/0/573808570136613254/",
    "hotfix": "https://playersupport.plaion.com/en/support/solutions/articles/10000027194-hotfix-update-1-0-6",
    "patch1": "https://store.steampowered.com/news/app/2272360/view/1851729137115266",
    "hellrazer": "https://steamcommunity.com/app/2272360/discussions/0/574935109713605539/",
    "story": "https://www.deepsilver.com/games/dawn-of-war-iv/news/crafting-an-epic-dawn-of-war-iv-story-fit-for-the-warhammer-40-000-universe",
    "faces": "https://www.deepsilver.com/games/dawn-of-war-iv/news/meet-the-new-faces-from-our-epic-story-trailer",
    "building": "https://www.deepsilver.com/games/dawn-of-war-iv/news/what-we-re-building-with-warhammer-40-000-dawn-of-war-iv",
    "plaion": "https://presse.plaion.com/DAWN-OF-WAR-IV-THE-BATTLE-STARTS-NOW",
    "orks": "https://www.deepsilver.com/games/dawn-of-war-iv/news/faction-deep-dive-orks",
    "admech": "https://www.deepsilver.com/games/dawn-of-war-iv/news/introducing-warhammer-40-000-dawn-of-war-iv-s-adeptus-mechanicus",
    "necrons": "https://www.deepsilver.com/games/dawn-of-war-iv/news/faction-deep-dive-necrons",
    "sm": "https://www.deepsilver.com/games/dawn-of-war-iv/news/faction-deep-dive-space-marines",
    "ign": "https://www.ign.com/articles/the-big-dawn-of-war-4-interview-how-a-new-developer-took-on-warhammer-40000s-flagship-rts-why-it-returns-to-kronus-and-why-chaos-isnt-here-yet",
    "cgi_ad": "https://www.deepsilver.com/games/dawn-of-war-iv/news/adeptus-mechanicus-cgi-trailer",
    "cgi_nec": "https://www.deepsilver.com/games/dawn-of-war-iv/news/necron-cgi-trailer",
    "cgi_sm": "https://www.deepsilver.com/games/dawn-of-war-iv/news/brothers-in-arms-blood-ravens-and-dark-angels-unite-in-dawn-of-war-iv-space-marines-cgi",
    "wh": "https://www.warhammer-community.com/en-gb/articles/r9tlba19/warhammer-40000-dawn-of-war-iv-makes-planetfall/",
    "wiki1": "https://dow4.wiki/guides/campaign-guide/",
    "wiki2": "https://game.wiki/dawn-of-war-4/campaign",
    "wet": "https://x.com/_Wet_Dog_/status/2127852927813665084",
    "og": "https://www.reddit.com/r/dawnofwar/comments/1ybqzxr/the_og_voice_lines/",
    "kronus": "https://www.reddit.com/r/dawnofwar/comments/1yi9619/why_is_4_on_kronus/",
    "tau": "https://www.reddit.com/r/dawnofwar/comments/1ydc8uh/are_there_any_easter_egg_or_references_to_the/",
    "crater": "https://www.reddit.com/r/dawnofwar/comments/1ycjtzo/on_the_map_of_kronus_the_necron_strongholds_big/",
}

SRC_NAME = {
    "ds": "Deep Silver — Dawn of War IV",
    "overview": "Deep Silver — official game overview trailer",
    "beta": "Deep Silver — closed beta overview",
    "steam_launch": "Steam launch changelog",
    "pcgames": "PC Games (21 October 2026 preview)",
    "radar": "GamesRadar+ (30 November 2026 review)",
    "ama2": "Reddit — second developer AMA transcription",
    "ama1": "Reddit — first developer AMA transcription",
    "crash": "Reddit — campaign crash report",
    "saves": "Reddit — manual saves thread",
    "saves_steam": "Steam — Widar1988 autosave thread",
    "hotfix": "PLAION — Hotfix 1.0.6",
    "patch1": "Steam — Patch 1 notes",
    "hellrazer": "Steam — Hellrazer save-file thread",
    "story": "Deep Silver — crafting the story",
    "faces": "Deep Silver — new faces trailer",
    "building": "Deep Silver — what we're building",
    "plaion": "PLAION — The battle starts now",
    "orks": "Deep Silver — Ork deep dive",
    "admech": "Deep Silver — Adeptus Mechanicus introduction",
    "necrons": "Deep Silver — Necron deep dive",
    "sm": "Deep Silver — Space Marine deep dive",
    "ign": "IGN Gamescom interview",
    "cgi_ad": "Deep Silver — Adeptus Mechanicus CGI",
    "cgi_nec": "Deep Silver — Necron CGI",
    "cgi_sm": "Deep Silver — Space Marine CGI",
    "wh": "Warhammer Community — makes planetfall",
    "wiki1": "dow4.wiki campaign guide (not an official page)",
    "wiki2": "game.wiki campaign page (not an official page)",
    "wet": "X — @_Wet_Dog_",
    "og": "Reddit — The OG Voice Lines",
    "kronus": "Reddit — why is 4 on Kronus",
    "tau": "Reddit — older Kronus faction callbacks",
    "crater": "Reddit — Necron stronghold map mark",
}

BADGE = {
    "zh-Hant": {"official": "官方", "third": "第三方", "unconfirmed": "尚未確認"},
    "zh-Hans": {"official": "官方", "third": "第三方", "unconfirmed": "尚未确认"},
    "en": {"official": "Official", "third": "Third-party", "unconfirmed": "Unconfirmed"},
    "ja": {"official": "公式", "third": "第三者", "unconfirmed": "未確認"},
    "ko": {"official": "공식", "third": "제3자", "unconfirmed": "미확인"},
}

# kind tuples shared by every locale; prose is translated below.
_ORDER_KINDS = ("third",)
_TYPES_KINDS = ("third",)
_COUNT_KINDS = ("official", "third")
_PLAY_KINDS = ("official",)
_SAVE_KINDS = ("third", "unconfirmed")
_CRASH_KINDS = ("third", "unconfirmed")
_LORE_KINDS = ("official",)
_IGN_KINDS = ("third",)
_EGG_KINDS = ("third", "unconfirmed")


def _has_official_word(title: str) -> bool:
    if re.search(r"\bofficial", title, re.I):
        return True
    if re.search(r"(?<!第)官方", title):
        return True
    if re.search(r"(?<!非)公式", title):
        return True
    if re.search(r"(?<!비)공식", title):
        return True
    return False


def _has_third_word(title: str) -> bool:
    low = title.lower()
    if "third-party" in low or "third party" in low:
        return True
    return any(word in title for word in ("第三方", "第三者", "제3자"))


def _has_un_word(title: str) -> bool:
    low = title.lower()
    if "unconfirmed" in low or "not yet" in low:
        return True
    return any(word in title for word in ("尚未", "未確認", "미확인"))


def _is_official_multiplayer_blog(title: str) -> bool:
    if re.search(r"^Official multiplayer(?: AMA)?(?: blog)?$", title, re.I):
        return True
    if "公式サイトのマルチプレイ AMA" in title or "공식 멀티플레이 AMA" in title:
        return True
    return title.startswith("官方多人 AMA")


def _section_kind(title: str) -> str:
    if re.search(r"新手|初心|초보|beginner|for new players|入門|入门", title, re.I):
        return "beginner"
    if re.search(r"進階|进阶|advanced|hardcore|上級|深入|고급|하드코어", title, re.I):
        return "advanced"
    if not _is_official_multiplayer_blog(title) and "AMA" in title:
        return "ama"
    flags = (_has_official_word(title), _has_third_word(title), _has_un_word(title))
    if sum(flags) >= 2:
        return "mixed"
    if flags[2]:
        return "unconfirmed"
    if flags[1]:
        return "third"
    if flags[0]:
        return "official"
    return "plain"


def _slug_anchor(title: str, used: set[str]) -> str:
    raw = title.strip().lower()
    raw = re.sub(r"\s+", "-", raw)
    raw = re.sub(r"[^\w\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\-]+", "", raw, flags=re.UNICODE)
    raw = raw.strip("-")[:72] or "section"
    candidate = raw
    n = 2
    while candidate in used:
        candidate = f"{raw}-{n}"
        n += 1
    used.add(candidate)
    return candidate


def _section_ids(titles: list[str]) -> list[str]:
    used: set[str] = set()
    seen = {"beginner": False, "advanced": False}
    out: list[str] = []
    for title in titles:
        kind = _section_kind(title)
        hid = _slug_anchor(title, used)
        if kind in ("beginner", "advanced") and not seen[kind]:
            hid = kind
            seen[kind] = True
            used.add(kind)
        out.append(hid)
    return out


def _h2s(locale: str, filename: str) -> list[str]:
    text = (_PAGES / locale / filename).read_text(encoding="utf-8")
    body = text.split("---", 2)[-1]
    return _H2.findall(body)


_XREF_CACHE: dict[str, dict[str, str]] = {}


def xref(locale: str) -> dict[str, str]:
    """Heading ids on the cited pages. Raises if the parallel outline drifts."""
    cached = _XREF_CACHE.get(locale)
    if cached is not None:
        return cached
    camp_titles = _h2s(locale, "campaign.md")
    story_titles = _h2s(locale, "characters-story.md")
    egg_titles = _h2s(locale, "easter-eggs.md")
    diary_titles = _h2s(locale, "dev-diaries.md")
    if (len(camp_titles), len(story_titles), len(egg_titles)) != (7, 7, 7):
        raise RuntimeError(f"{locale} outline changed; chronicle links were not updated")
    last = diary_titles[-1].lower()
    if not any(word in last for word in ("interview", "專訪", "专访", "インタビュー", "인터뷰")):
        raise RuntimeError(f"{locale} dev-diaries interview heading moved")
    camp, story, eggs = (
        _section_ids(camp_titles),
        _section_ids(story_titles),
        _section_ids(egg_titles),
    )
    diary = _section_ids(diary_titles)
    keys_c = ("official", "preview", "wiki", "beginner", "ama", "crash", "saves")
    keys_s = ("clock", "join", "cgi", "names", "cast", "advanced", "ama")
    keys_e = ("prologue", "ork", "admech", "necron", "sm", "map", "voice")
    built = {f"campaign_{k}": v for k, v in zip(keys_c, camp)}
    built.update({f"story_{k}": v for k, v in zip(keys_s, story)})
    built.update({f"egg_{k}": v for k, v in zip(keys_e, eggs)})
    built["diary_interview"] = diary[-1]
    _XREF_CACHE[locale] = built
    return built


def _badge(locale: str, kind: str) -> str:
    text = BADGE[locale][kind]
    short = " badge-short" if len(text) <= 18 else ""
    return f'<span class="badge badge-{kind}{short}">{escape(text)}</span>'


def _badges(locale: str, kinds: tuple[str, ...]) -> str:
    return "".join(_badge(locale, kind) for kind in kinds)


def _site(locale: str, slug: str, anchor: str, label: str) -> str:
    href = f"/dow4-guides/{locale}/{slug}/"
    if anchor:
        href += "#" + anchor
    return f'<a href="{escape(href, quote=True)}">{escape(label)}</a>'


def _ext(key: str) -> str:
    return (
        f'<a href="{escape(URL[key], quote=True)}" rel="noopener noreferrer">'
        f"{escape(SRC_NAME[key])}</a>"
    )


def _sources(locale: str, keys: tuple[str, ...], text: dict[str, str]) -> str:
    items = "".join(f"<li>{_ext(key)}</li>" for key in keys)
    return f'<ul class="sources" aria-label="{escape(text["sources_label"])}">{items}</ul>'


def _page_links(locale: str, text: dict[str, str], ids: dict[str, str]) -> str:
    rows = (
        ("campaign", ids["campaign_beginner"], text["lab_campaign"]),
        ("characters-story", ids["story_clock"], text["lab_story"]),
        ("easter-eggs", ids["egg_prologue"], text["lab_eggs"]),
        ("developer-ama", "", text["lab_ama"]),
        ("dev-diaries", ids["diary_interview"], text["lab_diaries"]),
        ("factions", "", text["lab_factions"]),
        ("commanders-equipment", "", text["lab_commanders"]),
        ("not-yet-confirmed", "", text["lab_open"]),
        ("badge-legend", "", text["lab_badges"]),
        ("disclaimer", "", text["lab_disclaimer"]),
        ("archive", "", text["lab_archive"]),
    )
    items = "".join(f"<li>{_site(locale, slug, anchor, label)}</li>" for slug, anchor, label in rows)
    classic = (
        '<li><a href="/dow4-guides/zh-Hant/archive/dark-crusade/">'
        f'{escape(text["lab_dark_crusade"])}</a></li>'
    )
    return (
        f'<nav id="chronicle-nav" aria-label="{escape(text["nav_label"])}">'
        f"<ul>{items}{classic}</ul></nav>"
    )


def _advice_item(
    locale: str,
    anchor: str,
    title: str,
    kinds: tuple[str, ...],
    body: str,
    keys: tuple[str, ...],
    text: dict[str, str],
    extra: str = "",
) -> str:
    return (
        f'<section id="{anchor}" aria-labelledby="{anchor}-title">'
        f'<h3 id="{anchor}-title">{escape(title)}</h3>'
        f"<p>{_badges(locale, kinds)} {escape(body)}</p>"
        f"{extra}"
        f"{_sources(locale, keys, text)}"
        "</section>"
    )


def chronicle(locale: str) -> str:
    """Return spoiler-gated chronicle HTML for one of the five site locales."""
    if locale not in TEXT:
        raise ValueError(f"unsupported locale: {locale}")
    text = TEXT[locale]
    missing = set(TEXT["en"]) - set(text)
    extra = set(text) - set(TEXT["en"])
    if missing or extra:
        raise RuntimeError(f"{locale} chronicle strings drifted: missing={sorted(missing)} extra={sorted(extra)}")
    ids = xref(locale)
    advice = (
        f'<section id="chronicle-advice" aria-labelledby="chronicle-advice-title">'
        f'<h3 id="chronicle-advice-title">{escape(text["advice_title"])}</h3>'
        f'<p>{escape(text["advice_lead"])}</p>'
        + _advice_item(locale, "chronicle-order", text["order_title"], _ORDER_KINDS, text["order_body"], ("pcgames", "radar"), text,
                       extra=f'<p>{_site(locale, "campaign", ids["campaign_beginner"], text["lab_more_order"])}</p>')
        + _advice_item(locale, "chronicle-types", text["types_title"], _TYPES_KINDS, text["types_body"], ("radar",), text,
                       extra=f'<p>{_site(locale, "campaign", ids["campaign_preview"], text["lab_more_types"])}</p>')
        + _advice_item(locale, "chronicle-count", text["count_title"], _COUNT_KINDS, text["count_body"], ("ama2", "ama1", "ds", "overview", "beta"), text,
                       extra=f'<p>{_site(locale, "developer-ama", "", text["lab_ama"])}</p>')
        + _advice_item(locale, "chronicle-play", text["play_title"], _PLAY_KINDS, text["play_body"], ("steam_launch", "faces"), text,
                       extra=f'<p>{_site(locale, "campaign", ids["campaign_official"], text["lab_more_play"])}</p>')
        + _advice_item(locale, "chronicle-saves", text["saves_title"], _SAVE_KINDS, text["saves_body"], ("saves", "saves_steam", "hotfix", "patch1", "hellrazer"), text,
                       extra=f'<p>{_site(locale, "campaign", ids["campaign_saves"], text["lab_more_saves"])}</p>')
        + _advice_item(locale, "chronicle-crash", text["crash_title"], _CRASH_KINDS, text["crash_body"], ("crash",), text,
                       extra=f'<p>{_site(locale, "campaign", ids["campaign_crash"], text["lab_more_crash"])}</p>')
        + "</section>"
    )
    lore = (
        '<details class="spoiler-gate" id="chronicle-lore">'
        f'<summary>{escape(text["lore_summary"])}</summary>'
        '<div class="prose">'
        f'<section id="chronicle-clock" aria-labelledby="chronicle-clock-title">'
        f'<h3 id="chronicle-clock-title">{escape(text["clock_title"])}</h3>'
        f'<p>{_badges(locale, _LORE_KINDS)} {escape(text["clock_body"])}</p>'
        f'{_sources(locale, ("story", "building", "plaion"), text)}'
        f'<p>{_site(locale, "characters-story", ids["story_clock"], text["lab_story"])}</p>'
        "</section>"
        f'<section id="chronicle-join" aria-labelledby="chronicle-join-title">'
        f'<h3 id="chronicle-join-title">{escape(text["join_title"])}</h3>'
        f'<p>{_badges(locale, _LORE_KINDS)} {escape(text["join_body"])}</p>'
        f'{_sources(locale, ("faces", "story", "wh"), text)}'
        f'<p>{_site(locale, "characters-story", ids["story_join"], text["lab_join"])} '
        f'{_site(locale, "characters-story", ids["story_names"], text["lab_names"])}</p>'
        "</section>"
        f'<section id="chronicle-forks" aria-labelledby="chronicle-forks-title">'
        f'<h3 id="chronicle-forks-title">{escape(text["forks_title"])}</h3>'
        f'<p>{_badges(locale, _LORE_KINDS)} {escape(text["forks_body"])}</p>'
        f'{_sources(locale, ("orks", "admech", "necrons", "sm", "ds", "ama2"), text)}'
        f'<p>{_badges(locale, _IGN_KINDS)} {escape(text["ign_body"])}</p>'
        f'{_sources(locale, ("ign",), text)}'
        f'<p>{_site(locale, "dev-diaries", ids["diary_interview"], text["lab_diaries"])} '
        f'{_site(locale, "characters-story", ids["story_ama"], text["lab_lion"])}</p>'
        f'<p>{_badges(locale, _LORE_KINDS)} {escape(text["cgi_body"])}</p>'
        f'{_sources(locale, ("cgi_ad", "cgi_nec", "cgi_sm"), text)}'
        f'<p>{_site(locale, "characters-story", ids["story_cgi"], text["lab_cgi"])} '
        f'{_site(locale, "factions", "", text["lab_factions"])} '
        f'{_site(locale, "commanders-equipment", "", text["lab_commanders"])}</p>'
        "</section>"
        "</div></details>"
    )
    eggs = (
        '<details class="spoiler-gate" id="chronicle-eggs">'
        f'<summary>{escape(text["eggs_summary"])}</summary>'
        '<div class="prose">'
        f'<p><strong>{escape(text["eggs_banner"])}</strong></p>'
        "<ul>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_pro'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_ork'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_ad'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_nec'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_sm1'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_sm2'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_map1'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_map2'])}</li>"
        f"<li>{_badges(locale, _EGG_KINDS)} {escape(text['egg_voice'])}</li>"
        "</ul>"
        f'{_sources(locale, ("wet", "og", "kronus", "tau", "crater"), text)}'
        "<ul>"
        f'<li>{_site(locale, "easter-eggs", ids["egg_prologue"], text["lab_egg_pro"])}</li>'
        f'<li>{_site(locale, "easter-eggs", ids["egg_ork"], text["lab_egg_ork"])}</li>'
        f'<li>{_site(locale, "easter-eggs", ids["egg_admech"], text["lab_egg_ad"])}</li>'
        f'<li>{_site(locale, "easter-eggs", ids["egg_necron"], text["lab_egg_nec"])}</li>'
        f'<li>{_site(locale, "easter-eggs", ids["egg_sm"], text["lab_egg_sm"])}</li>'
        f'<li>{_site(locale, "easter-eggs", ids["egg_map"], text["lab_egg_map"])}</li>'
        f'<li>{_site(locale, "easter-eggs", ids["egg_voice"], text["lab_egg_voice"])}</li>'
        "</ul>"
        f'<section id="chronicle-index" aria-labelledby="chronicle-index-title">'
        f'<h3 id="chronicle-index-title">{escape(text["index_title"])}</h3>'
        f'<p>{_badges(locale, _EGG_KINDS)} {escape(text["index_body"])}</p>'
        f'{_sources(locale, ("wiki1", "wiki2"), text)}'
        f'<p>{_site(locale, "campaign", ids["campaign_wiki"], text["lab_wiki"])} '
        f'{_site(locale, "not-yet-confirmed", "", text["lab_open"])}</p>'
        "</section>"
        "</div></details>"
    )
    endings = (
        '<details class="ending-hold spoiler-gate" id="chronicle-endings">'
        f'<summary>{escape(text["endings_summary"])}</summary>'
        f'<div class="prose"><p>{escape(text["endings_body"])}</p></div>'
        "</details>"
    )
    return (
        f'<section class="chronicle" id="chronicle" lang="{escape(locale, quote=True)}" '
        f'aria-labelledby="chronicle-title">'
        f'<h2 id="chronicle-title">{escape(text["title"])}</h2>'
        f'<p>{escape(text["lede"])}</p>'
        f'<p>{_site(locale, "badge-legend", "", text["lab_badges"])} '
        f'{_site(locale, "disclaimer", "", text["lab_disclaimer"])}</p>'
        f'{_page_links(locale, text, ids)}'
        f"{advice}{lore}{eggs}{endings}"
        "</section>"
    )


TEXT: dict[str, dict[str, str]] = {}

TEXT["en"] = {
    "title": "Campaign chronicle",
    "lede": "Practical notes for the four Kronus campaigns, then collapsed opening lore and unverified fan leads. This is not a mission-by-mission walkthrough. It does not describe endings or name a winner.",
    "nav_label": "Chronicle and related pages",
    "advice_title": "Mission advice",
    "advice_lead": "These notes are play advice with the source next to the claim. Story beats below the fold stay collapsed.",
    "order_title": "Suggested order, not a required one",
    "order_body": "PC Games (21 October 2026, about 20 hours of preview) says the developers recommended Orks, then Adeptus Mechanicus, then Necrons, then Space Marines, and that any order is allowed. A two-mission Astra Militarum prologue teaches the game and sets the scene. GamesRadar+ (30 November 2026) says the game itself recommends starting with the Orks. Neither report is an official required order. An optimal route is not on an official page. If you follow the preview suggestion: play the two prologue missions, then Orks, Adeptus Mechanicus, Necrons, Space Marines.",
    "types_title": "Mission types you will actually meet",
    "types_body": "GamesRadar+ names Annihilation; Maelstrom, where objectives spawn on the map and have to be taken before the opponent; Domination; and Defense. It also describes narrative patrol and explore missions with no base building. Standard-difficulty AI was already aggressive, so do not treat standard as a slow opener. A check of that review on 15 December 2026 shows Skip Mission as a button on the pause menu, and says a mission can be skipped with no consequences. This site's campaign page summarizes the same control as being on the campaign menu. The no-consequences line is the review's claim, not an official patch note.",
    "count_title": "How many missions one run actually includes",
    "count_body": "AMA 2 (2025-12-11, Hong Kong time), a third-party transcription of an official conversation, says about 70 missions, not all in one playthrough. Some are optional and some are mutually exclusive, for example by which Commander you pick or which territory you save. Most people play around 50 in a full run. Some missions are story-heavy. Others are open and skirmish-like. The Ork campaign lets you choose which of two Waaagh! bosses to play. The Space Marine campaign often lets you pick a Blood Ravens or Dark Angels mission. AMA 1 says the overarching narrative is linear, but choices affect missions and story beats. Co-op is two players sharing one army, closer to StarCraft 2 Archon Mode, not two separate bases. Official pages say 70+ missions, solo or two-player co-op, and call them multiple non-linear campaigns. The October 2026 preview scope (Astra Militarum / Space Marine prologue, the full Ork and Adeptus Mechanicus campaigns, 30+ missions across branches, and 1v1 Skirmish) is the preview, not the launch mission list.",
    "play_title": "Where a mission unlocks",
    "play_body": "The Steam launch changelog says a campaign mission unlocks in Play Mission once it is available on the world map. World-map conversations explain what a choice changes. Use that to find a mission again. It is not a published list of mission names.",
    "saves_title": "Do not trust a mid-mission manual save yet",
    "saves_body": "Official notes through Hotfix 1.0.6 do not mention this. On Reddit, insaneruffles says a manual save made mid-mission reloads at the very start of the mission. flacman says a manual save near the end of an Ork campaign mission loaded as corrupted and had to be replayed. Efficient-Writer2014 says their last manual save also returned to the mission start, while F5 quick save worked for them. On Steam, Widar1988 says loading an autosave about 13 minutes old failed and restarted the mission, losing almost an hour. Commenter i-dot only wrote that loads are broken. LOTSL says saves seem to keep only the mission start. The F5 report is one player's claim. This site has not checked it in-game and does not list it as a fix. Patch 1 (2026-12-11 00:26:48, Hong Kong time) does not mention a corrupted campaign save. Its only save line is that matchmaking preferences are saved between matches. On 2026-12-13 14:16 (Hong Kong time), Steam player Hellrazer says they saved twice during a mission and both times the message said the save file was corrupted. Commenter maxz says the same thing happened today and yesterday, and does not restate the corrupted-file message. That is not the same sentence as a save that reloads at the mission start. It is not marked fixed. Until a save resumes at the point you made it on your own install, do not rely on a mid-mission manual save.",
    "crash_title": "Final Adeptus Mechanicus mission crash",
    "crash_body": "A Reddit player reports that crashing during the final Adeptus Mechanicus campaign mission and restarting can leave the main menu blank, blocking Campaign, Skirmish, and Profile, with index is out of range in Last Stand. A community workaround is disabling Steam Cloud Save and deleting the Documents/Dawn of War 4 folder. Back up that folder first. The deletion erases custom Army Painter schemes. This is not officially acknowledged. Do not try it before the backup.",
    "lore_summary": "Opening lore — collapsed, possible spoilers, no endings",
    "clock_title": "Two clocks, two reasons",
    "clock_body": "After the Great Rift, Kronus and part of the Blood Ravens are cut off. The Deep Silver crafting post says the story picks up some 200 years after Dawn of War: Dark Crusade, and that Cyrus and Jonah head to Kronus to begin rebuilding their Chapter. The Deep Silver post What we're building says years after Dark Crusade, and that they visit in the hopes of finding their old chapter. PLAION marketing copy, as cited on this site's characters-and-story page, says decades later. A checked GamesRadar+ review instead says 200 years after the original game, which is not the same sentence as 200 years after Dark Crusade. The cited pages do not agree on one clock or one reason.",
    "join_title": "Who meets whom at the start",
    "join_body": "In orbit, the Blood Ravens are ambushed by Warboss Gorgutz's Orks. Both sides end up planetside. Beastboss Guzcutta is already hunting human forces on the ground. The Adeptus Mechanicus dig in and find a Necron complex under the sand. Official copy calls it a tomb, then a prison. It does not say what is locked inside. That secret affects the Orks and the Mechanicus and draws the Necrons back. The Space Marines are trying to survive. When they and the Astra Militarum are beset, the Dark Angels answer. Official text calls this the first Dawn of War campaign in which you can play two Space Marine Chapters, and then choose between them. This is the opening join, not the ending. The Blood Ravens Story Prologue is described as the return of a legendary commander. The published text does not name him.",
    "forks_title": "What each line asks you to choose",
    "forks_body": "Ork deep dive: Gorgutz is there from the start, contesting Guzcutta over who is the biggest boss. Adeptus Mechanicus: stand with a Magos Dominus, or break ranks with Potentia. Necron: a mysterious signal and a dormant tomb world. Thothmek wants power for the dynasty. Ahmnok prefers a clawed solution. Space Marines: under-strength Blood Ravens lean toward smaller fights, reconnaissance, and precision strikes. The Dark Angels still have full firepower. Official text calls Lion El'Jonson the first playable Warhammer 40,000 Primarch in any video game. The role is small but pivotal, and he is not playable in every mission. AMA 2 (Jan Theysen and Elliott, third-party transcription): after the Great Rift, Kronus is in the Segmentum Nihilus, spelling as in the transcription, so the Lion was the better fit, and the Dark Angels had not shown up in games much. Elliott says the Lion appears only in a limited, rare way. Jan says they did not want Gabriel Angelos as a regular Commander, because he might be overpowered. The Lion is likewise not a Commander, is not playable in multiplayer, and is a campaign special guest. That comparison does not name the Prologue hero as Angelos.",
    "ign_body": "The IGN Gamescom interview says the Space Marine victory in Dark Crusade is canon. That sentence is from the interview, not from an official Deep Silver section. The rest of the interview is on the dev-diaries page. This chronicle does not retell that older campaign.",
    "cgi_body": "Adeptus Mechanicus CGI: Magos Dominus Nulpherus-1 leads an expedition into a dormant Necron tomb, after forbidden knowledge. The legions start to wake. Necron CGI: Chronomancer Thothmek leads the deathless legions out of a 60-million-year slumber to reclaim their empire. Space Marine CGI: Kronus is a recruitment world. After the Great Rift, Captain Cyrus, Jonah Orion, and their forces are cut off. The post says defeat is all but certain until the Dark Angels arrive, and it spells the world Kronos in that sentence. Other official pages use Kronus. These are opening scenes, not endings. The Necron CGI post still prints old September launch dates. Those dates are not current; see Release and editions.",
    "eggs_summary": "Unverified fan leads — collapsed, not checked in-game",
    "eggs_banner": "Explicitly unverified fan leads. Nothing in this list is a confirmed easter egg. This site has not checked the reports in-game, and it does not describe the missions they mention.",
    "egg_pro": "Prologue. X user @_Wet_Dog_ says Imperial Guardsmen (Cadians) in the prologue reuse some voice lines from the original Dawn of War. A comment on The OG Voice Lines says the Imperial Guard in the tutorial or prologue felt similar, and does not tie one full line to the prologue alone.",
    "egg_ork": "Ork campaign. No player report is tied to a single Ork mission yet. An empty chapter only means no report is tied to that chapter.",
    "egg_ad": "Adeptus Mechanicus campaign. No player report is tied to a single Adeptus Mechanicus mission yet.",
    "egg_nec": "Necron campaign. No callback is tied only to one Necron mission. Comments that mention Necron voices without a mission name are with the untied voice lines.",
    "egg_sm1": "Space Marine campaign. Reddit user Shoddy-Area342 says Space Marines in the mandatory Space Marine mission after the Necron campaign use classic original voice lines. A comment also says a large share of Space Marine and Guardsmen lines are taken from the original game. This site has not checked the lines and does not retell that mission.",
    "egg_sm2": "Reddit user CEnderDragon, after finishing the campaign, writes that in a stealth mission the Blood Ravens are angry about a fort being taken, and the snow reminded them of the Dark Crusade stronghold. The same post says this may be a stretch, and that they saw no Tau or Eldar ruins, only a vague line that the Blood Ravens took part in a war. That is one player's impression, not a located easter egg.",
    "egg_map1": "World map, not one mission. Reddit user Diamondeye12 writes that they believe there is a large crater near the former Tau capital. The wording is a belief, not a walkthrough. This site has not checked a screenshot.",
    "egg_map2": "Reddit user General_Reza_Zaydan says a large crater in the northwest stands out more than the Necron stronghold mark. The post first guessed the Battle of Tyrea, then Panrea Lowlands from the Dark Crusade intro because there is no snow, then edited that the spot is Tash'n/Asharis. Commenter TemporaryEditor9 writes that the Necron mark may look small because the stronghold was underground, and that the other crater might be the Tau city after an orbital bombardment. The two posts may be the same map mark. This site has not matched the spot and does not pick one place name.",
    "egg_voice": "Voice lines not tied to a chapter, from The OG Voice Lines. Additional_Crab_8241 writes that the game includes the line \"ITS EVERY SOLDIER FOR HIMSELF\". Rustywatermel0n quotes \"I am here to fulfill my responsibilities!\" and \"Reporting in and ready for action, sir!\". Wazzzup3232 quotes \"Here and ready, Sir!\". A later comment says every faction except the Adeptus Mechanicus kept some original voice lines. MarsMissionMan puts a Dreadnought line, \"At last, back to war\", next to the marketing slogan, and does not name a mission. A comment says garbled Necron sounds on contact brought Dark Crusade to mind, and names neither a mode nor a mission.",
    "index_title": "Wiki mission tables are not a route",
    "index_body": "dow4.wiki and game.wiki list campaign titles, branching rules, and a full mission table with counts. Those titles and counts come from the named wikis, not from an official page. The Manufactorum Complex / Hive City trade-off is a sentence those sites call an official example. The cited official prose does not contain it. Exact mission counts per campaign, total playtime, and an optimal route are unconfirmed. This chronicle does not reprint that table.",
    "endings_summary": "Endings and boss spoilers",
    "endings_body": "To avoid spoilers, this page does not cover campaign endings or boss reveals.",
    "sources_label": "Sources",
    "lab_campaign": "Campaign",
    "lab_story": "Characters and story — time and motive",
    "lab_join": "Characters and story — opening",
    "lab_names": "Names on official pages",
    "lab_cgi": "Official CGI trailers",
    "lab_lion": "Developer AMA — the Lion, Guilliman, and Angelos",
    "lab_eggs": "Easter eggs and callbacks",
    "lab_ama": "Developer AMAs",
    "lab_diaries": "Dev diaries and interviews",
    "lab_factions": "Factions",
    "lab_commanders": "Commanders and equipment",
    "lab_open": "Not yet confirmed",
    "lab_badges": "Source labels",
    "lab_disclaimer": "Unofficial fan-guide disclaimer",
    "lab_archive": "Series archive in this language",
    "lab_dark_crusade": "Dark Crusade archive (Traditional Chinese)",
    "lab_more_order": "On the campaign page: how the four lines meet",
    "lab_more_types": "On the campaign page: named previews and reviews",
    "lab_more_play": "On the campaign page: officially confirmed",
    "lab_more_saves": "On the campaign page: the full save reports",
    "lab_more_crash": "On the campaign page: the crash report",
    "lab_egg_pro": "Easter eggs — prologue",
    "lab_egg_ork": "Easter eggs — Ork campaign",
    "lab_egg_ad": "Easter eggs — Adeptus Mechanicus",
    "lab_egg_nec": "Easter eggs — Necron campaign",
    "lab_egg_sm": "Easter eggs — Space Marine campaign",
    "lab_egg_map": "Easter eggs — world map",
    "lab_egg_voice": "Easter eggs — voice lines not tied to a chapter",
    "lab_wiki": "On the campaign page: community and unconfirmed",
}

TEXT["zh-Hant"] = {
    "title": "戰役紀事",
    "lede": "先寫四條 Kronus 戰役用得上的打法，再開場劇情與尚未核實的粉絲線索預設摺起。這不是逐關攻略，不寫結局，也不指誰獲勝。",
    "nav_label": "紀事與相關頁",
    "advice_title": "任務建議",
    "advice_lead": "下面每則都把來源放在句子旁邊。會碰到劇情的段落在下方摺起。",
    "order_title": "建議順序，不是官方必走",
    "order_body": "PC Games（2026-10-21，約 20 小時預覽）寫，開發者建議先 Orks，再 Adeptus Mechanicus，再 Necrons，最後 Space Marines，而且任何順序都可以。另有兩關 Astra Militarum 序章，用來教學和引入。GamesRadar+（2026-11-30 評測）寫，遊戲本身建議由 Orks 開始。兩則都不是官方必選順序。最優路線官方沒有公布。若跟這則預覽走：先打兩關序章，然後 Orks、Adeptus Mechanicus、Necrons、Space Marines。",
    "types_title": "會遇到的任務類型",
    "types_body": "GamesRadar+ 點名 Annihilation；Maelstrom（目標在地圖上刷新，要比對手先佔）；Domination；Defense。另有不建基地、偏敘事的巡邏探索關。該評測寫標準難度 AI 已經相當積極，不要把標準難度當成慢熱開局。2026-12-15 核對該評測時，Skip Mission 寫在暫停選單上，並稱可以跳過任務、沒有後果。本站戰役頁把同一個操作概括成在戰役選單。這句是評測的說法，不是官方更新說明。",
    "count_title": "一次通關實際打得到多少",
    "count_body": "AMA 2（2025-12-11，香港時間）是官方談話的第三方轉寫。它說約 70 關，一次通關不會全部打到。有可選任務，也有互斥任務，例如選哪一位 Commander、救哪一塊領地。多數人一次完整通關約 50 關。有偏故事的關，也有開放、接近遭遇戰的關。Ork 戰役可選兩位 Waaagh! boss。Space Marine 戰役往往可選 Blood Ravens 關或 Dark Angels 關。AMA 1 說總體敘事是線性的，但選擇會影響關卡和敘事。合作是兩人操控同一支軍隊，比較接近 StarCraft 2 的 Archon Mode，不是兩座分開的基地。官方頁寫 70+ 任務、單人或兩人合作，並稱為 multiple non-linear campaigns。2026 年 10 月預覽範圍（Astra Militarum／Space Marine 序章、完整 Ork 與 Adeptus Mechanicus 戰役、分支合共 30+ 任務、Skirmish 1v1）是預覽，不是上市任務總表。",
    "play_title": "任務在哪裡解鎖",
    "play_body": "Steam 上市更新日誌寫：戰役任務一旦在世界地圖上可用，就會在 Play Mission 解鎖。世界地圖上的對話用來解釋選擇後果。用這個找回已出現的任務。它不是公布的任務名單。",
    "saves_title": "先不要依賴任務中途的手動存檔",
    "saves_body": "截至 Hotfix 1.0.6，官方更新說明沒有寫這項。Reddit 的 insaneruffles 稱任務中途手動存檔後重新載入，會回到該關最開始。flacman 稱 Ork 戰役接近完成時的手動存檔載入後損毀，只能重打。Efficient-Writer2014 稱自己最後一次手動存檔同樣回到關卡開頭，但 F5 快速存檔在自己這邊可以用。Steam 的 Widar1988 稱載入約 13 分鐘前的自動存檔沒有成功，關卡被重開，幾乎失去 1 小時。i-dot 只寫讀檔壞了。LOTSL 稱存檔似乎只停在關卡開頭。F5 是否可用只是一位玩家的說法，本站未實機覆核，也不把它寫成解法。Patch 1（香港時間 2026-12-11 00:26:48）沒有寫戰役存檔損毀；該則唯一的 save 一句是配對偏好會在對局之間保留。2026-12-13 14:16（香港時間），Hellrazer 稱任務中途存了兩次，兩次都收到存檔檔案損毀的訊息。maxz 稱今天和昨天也遇到同樣的事，沒有重寫損毀訊息。這與「讀檔回到關卡開頭」不是同一句。不標成已修復。在你自己的安裝上確認存檔能回到存檔點之前，不要指望任務中途的手動存檔。",
    "crash_title": "機械神教戰役最終關崩潰",
    "crash_body": "Reddit 玩家回報，Adeptus Mechanicus 戰役最終關崩潰後重開，主選單可能消失，無法進戰役、Skirmish 或讀取檔案，Last Stand 顯示 index is out of range。留言的應急做法是關閉 Steam 雲端存檔，再刪除 Documents/Dawn of War 4。這會清掉自訂塗裝。先備份該資料夾。官方尚未確認。沒有備份之前不要試。",
    "lore_summary": "開場劇情 — 預設摺起，可能涉及劇透，不含結局",
    "clock_title": "兩種紀年，兩個理由",
    "clock_body": "大裂隙之後，Kronus 和一部分 Blood Ravens 被切斷。Deep Silver 的 crafting 文寫，故事接在 Dawn of War: Dark Crusade 之後約 200 年，Cyrus 與 Jonah 前往 Kronus 是為了開始重建戰團。Deep Silver 的 What we're building 寫的是 Dark Crusade 之後的 years after（若干年後），他們是希望找到舊的戰團。PLAION 宣傳文，依本站人物與劇情頁的引用，寫 decades later（數十年後）。核對過的 GamesRadar+ 評測則寫成初代遊戲之後 200 年，這和 Dark Crusade 之後 200 年不是同一句。所引頁面沒有統一的紀年或出發理由。",
    "join_title": "開場誰和誰碰上",
    "join_body": "軌道上，Blood Ravens 遭 Warboss Gorgutz 的 Orks 伏擊，雙方都落到行星表面。Beastboss Guzcutta 已經在地面獵殺人類部隊。Adeptus Mechanicus 挖進沙下，發現 Necron 複合體。官方先稱它是墓，再稱它是監獄，沒有寫裡面鎖著什麼。這個秘密影響 Orks 與 Mechanicus，並把 Necrons 引回。Space Marines 在求生。他們和 Astra Militarum 被圍時，Dark Angels 應援。官方稱這是 Dawn of War 裡第一次可以玩兩個 Space Marine Chapter，然後在兩者之間選擇。這裡只寫開場怎麼接上，不寫結局。Blood Ravens 故事序章被描述為一位傳奇指揮官歸來。已公布的文字沒有寫出他的名字。",
    "forks_title": "每條線要你選什麼",
    "forks_body": "Ork 深訪：Gorgutz 一開始就在場，跟 Guzcutta 爭誰是最大的 Boss。Adeptus Mechanicus：站在 Magos Dominus 一邊，或跟 Potentia 決裂。Necron：神秘訊號、休眠的墓世界。Thothmek 想為王朝奪權。Ahmnok 傾向用利爪解決。Space Marines：人手不足的 Blood Ravens 偏小衝突、敵後偵察、精確打擊。Dark Angels 仍有完整火力。官方稱 Lion El'Jonson 是任何電子遊戲中首位可玩的 Warhammer 40,000 Primarch。角色小，但是關鍵，不是每關可玩。AMA 2（Jan Theysen 與 Elliott，第三方轉寫）：大裂隙之後 Kronus 位於 Segmentum Nihilus（拼寫依轉寫），所以 Lion 更合適，而且 Dark Angels 在遊戲裡很少作為主戰團出現。Elliott 說 Lion 只以有限、稀少的方式出場。Jan 說他們不想讓 Gabriel Angelos 當常規 Commander，因為可能過強。Lion 同樣不是 Commander，不能在多人遊戲使用，是戰役的 special guest。這個比較沒有把序章英雄說成 Angelos。",
    "ign_body": "IGN Gamescom 專訪稱，Dark Crusade 裡 Space Marine 的勝利是正史。這句來自專訪，不是 Deep Silver 的官方段落。專訪其餘句子在開發者日誌頁。本紀事不重述那部舊作。",
    "cgi_body": "Adeptus Mechanicus CGI：Magos Dominus Nulpherus-1 為了禁忌知識，帶隊進入 Kronus 上休眠的 Necron 墓，軍團開始甦醒。Necron CGI：Chronomancer Thothmek 帶領不死軍團結束六千萬年的沉睡，要奪回銀河帝國。Space Marine CGI：Kronus 是 Blood Ravens 的徵召世界。大裂隙之後，Captain Cyrus、Jonah Orion 和部隊被切斷。該文寫幾乎必敗，直到 Dark Angels 抵達，而且那一句把世界拼成 Kronos。其他官方頁用 Kronus。這些是開場，不是結局。Necron CGI 文仍印著舊的九月上市日期。那些日期已不是現況，見發行與版本頁。",
    "eggs_summary": "尚未核實的粉絲線索 — 預設摺起，本站未進遊戲核對",
    "eggs_banner": "以下全部是明確標成尚未核實的粉絲線索。沒有一則是已確認彩蛋。本站未進遊戲核對，也不重述它們提到的關卡。",
    "egg_pro": "序章。X 用戶 @_Wet_Dog_ 指，序章的帝國衛隊（Cadian）沿用了部分初代 Dawn of War 語音。The OG Voice Lines 有留言寫，教學或序章的帝國衛隊也有類似感覺，但沒有把一整句台詞只綁在序章。",
    "egg_ork": "獸人戰役。還沒有綁定單一 Ork 任務的玩家回報。某一章空白，只代表還沒有綁定該章的回報。",
    "egg_ad": "機械修會戰役。還沒有綁定單一 Adeptus Mechanicus 任務的玩家回報。",
    "egg_nec": "死靈戰役。還沒有只綁在某一關 Necron 任務的回帶。沒有寫關卡、只提到 Necron 語音的留言，放在未綁章節的語音。",
    "egg_sm1": "星際戰士戰役。Reddit 用戶 Shoddy-Area342 指，Necron 戰役之後的強制 Space Marine 任務用回初代經典語音。留言亦指 Space Marine 與 Guardsmen 有相當部分台詞取自初代。本站未核對台詞，也不重述該關。",
    "egg_sm2": "Reddit 用戶 CEnderDragon 打完戰役後寫，潛行關裡 Blood Ravens 因為要塞被佔而生氣，雪地讓他想起 Dark Crusade 的要塞。同一帖說這可能牽強，而且自己沒看到 Tau 或 Eldar 遺跡，只有一句含糊的、Blood Ravens 曾參與一場戰爭。這是一位玩家的印象，不是已定位的彩蛋。",
    "egg_map1": "世界地圖，不綁單一任務。Reddit 用戶 Diamondeye12 寫，自己相信舊 Tau 首都附近有一座巨大彈坑。用詞是相信，不是實地指引。本站未對過截圖。",
    "egg_map2": "Reddit 用戶 General_Reza_Zaydan 指，西北方一座大彈坑比 Necron 要塞標記更顯眼。原帖先猜 Tyrea 之戰，因沒有雪改猜 Dark Crusade 開場的 Panrea Lowlands，其後編輯稱那是 Tash'n/Asharis。留言者 TemporaryEditor9 寫，Necron 標記可能因為要塞在地下所以看起來小，另一處則可能是 Tau 城市遭軌道轟炸後的遺跡。兩帖可能在說同一個地圖標記。本站未在遊戲內對過位置，也不選定一個地名。",
    "egg_voice": "未綁章節的語音，來自 The OG Voice Lines。Additional_Crab_8241 寫遊戲裡有 “ITS EVERY SOLDIER FOR HIMSELF”。Rustywatermel0n 引用 “I am here to fulfill my responsibilities!” 與 “Reporting in and ready for action, sir!”。Wazzzup3232 引用 “Here and ready, Sir!”。其後有留言寫，除 Adeptus Mechanicus 外，各派系都留有一些初代語音。MarsMissionMan 把無畏的 “At last, back to war” 同宣傳口號放在一起，沒有寫關卡。有留言寫，一接觸 Necron、聽到含糊電子音，就想起 Dark Crusade，沒有寫模式或關卡。",
    "index_title": "Wiki 任務表不能當成路線",
    "index_body": "dow4.wiki 與 game.wiki 列出戰役標題、分支規則，甚至完整任務表與數量。這些標題和數量來自具名 wiki，不是官方頁。Manufactorum Complex／Hive City 的取捨，是該站稱為官方例子的句子。已引用的官方正文沒有這句。每條戰役的準確關數、總遊玩時數、最優路線都尚未確認。本紀事不轉載那張表。",
    "endings_summary": "結局與 Boss 劇透",
    "endings_body": "為避免劇透，本頁暫不收錄戰役結局與 Boss 劇透。",
    "sources_label": "來源",
    "lab_campaign": "戰役",
    "lab_story": "人物與劇情關係 — 時間與動機",
    "lab_join": "人物與劇情關係 — 開場",
    "lab_names": "官方已點名的人",
    "lab_cgi": "CGI 預告裡的開場",
    "lab_lion": "開發者 AMA — Lion、Guilliman、Angelos",
    "lab_eggs": "彩蛋與前作回帶",
    "lab_ama": "開發者 AMA",
    "lab_diaries": "開發者日誌與專訪",
    "lab_factions": "派系",
    "lab_commanders": "指揮官與裝備",
    "lab_open": "尚未確認",
    "lab_badges": "資料標籤",
    "lab_disclaimer": "非官方粉絲攻略聲明",
    "lab_archive": "本語言的系列檔案",
    "lab_dark_crusade": "Dark Crusade 檔案（繁體中文）",
    "lab_more_order": "戰役頁：四條線怎麼接上",
    "lab_more_types": "戰役頁：具名預覽與評測",
    "lab_more_play": "戰役頁：官方已確認",
    "lab_more_saves": "戰役頁：存檔回報全文",
    "lab_more_crash": "戰役頁：崩潰回報",
    "lab_egg_pro": "彩蛋 — 序章",
    "lab_egg_ork": "彩蛋 — 獸人戰役",
    "lab_egg_ad": "彩蛋 — 機械修會戰役",
    "lab_egg_nec": "彩蛋 — 死靈戰役",
    "lab_egg_sm": "彩蛋 — 星際戰士戰役",
    "lab_egg_map": "彩蛋 — 世界地圖",
    "lab_egg_voice": "彩蛋 — 未寫明章節的語音",
    "lab_wiki": "戰役頁：社區與尚未確認",
}

TEXT["zh-Hans"] = {
    "title": "战役纪事",
    "lede": "先写四条 Kronus 战役用得上的打法，再把开场剧情和尚未核实的粉丝线索默认折叠。这不是逐关攻略，不写结局，也不指谁获胜。",
    "nav_label": "纪事与相关页",
    "advice_title": "任务建议",
    "advice_lead": "下面每则都把来源放在句子旁边。会碰到剧情的段落在下方折叠。",
    "order_title": "建议顺序，不是官方必走",
    "order_body": "PC Games（2026-10-21，约 20 小时预览）写，开发者建议先 Orks，再 Adeptus Mechanicus，再 Necrons，最后 Space Marines，而且任何顺序都可以。另有两关 Astra Militarum 序章，用来教学和引入。GamesRadar+（2026-11-30 评测）写，游戏本身建议由 Orks 开始。两则都不是官方必选顺序。最优路线官方没有公布。若跟这则预览走：先打两关序章，然后 Orks、Adeptus Mechanicus、Necrons、Space Marines。",
    "types_title": "会遇到的任务类型",
    "types_body": "GamesRadar+ 点名 Annihilation；Maelstrom（目标在地图上刷新，要比对手先占）；Domination；Defense。另有不建基地、偏叙事的巡逻探索关。该评测写标准难度 AI 已经相当积极，不要把标准难度当成慢热开局。2026-12-15 核对该评测时，Skip Mission 写在暂停菜单上，并称可以跳过任务、没有后果。本站战役页把同一个操作概括成在战役菜单。这句是评测的说法，不是官方更新说明。",
    "count_title": "一次通关实际打得到多少",
    "count_body": "AMA 2（2025-12-11，香港时间）是官方谈话的第三方转写。它说约 70 关，一次通关不会全部打到。有可选任务，也有互斥任务，例如选哪一位 Commander、救哪一块领地。多数人一次完整通关约 50 关。有偏故事的关，也有开放、接近遭遇战的关。Ork 战役可选两位 Waaagh! boss。Space Marine 战役往往可选 Blood Ravens 关或 Dark Angels 关。AMA 1 说总体叙事是线性的，但选择会影响关卡和叙事。合作是两人操控同一支军队，比较接近 StarCraft 2 的 Archon Mode，不是两座分开的基地。官方页写 70+ 任务、单人或两人合作，并称为 multiple non-linear campaigns。2026 年 10 月预览范围（Astra Militarum／Space Marine 序章、完整 Ork 与 Adeptus Mechanicus 战役、分支合共 30+ 任务、Skirmish 1v1）是预览，不是上市任务总表。",
    "play_title": "任务在哪里解锁",
    "play_body": "Steam 上市更新日志写：战役任务一旦在世界地图上可用，就会在 Play Mission 解锁。世界地图上的对话用来解释选择后果。用这个找回已出现的任务。它不是公布的任务名单。",
    "saves_title": "先不要依赖任务中途的手动存档",
    "saves_body": "截至 Hotfix 1.0.6，官方更新说明没有写这项。Reddit 的 insaneruffles 称任务中途手动存档后重新载入，会回到该关最开始。flacman 称 Ork 战役接近完成时的手动存档载入后损毁，只能重打。Efficient-Writer2014 称自己最后一次手动存档同样回到关卡开头，但 F5 快速存档在自己这边可以用。Steam 的 Widar1988 称载入约 13 分钟前的自动存档没有成功，关卡被重开，几乎失去 1 小时。i-dot 只写读档坏了。LOTSL 称存档似乎只停在关卡开头。F5 是否可用只是一位玩家的说法，本站未实机复核，也不把它写成解法。Patch 1（香港时间 2026-12-11 00:26:48）没有写战役存档损毁；该则唯一的 save 一句是配对偏好会在对局之间保留。2026-12-13 14:16（香港时间），Hellrazer 称任务中途存了两次，两次都收到存档文件损毁的信息。maxz 称今天和昨天也遇到同样的事，没有重写损毁信息。这与「读档回到关卡开头」不是同一句。不标成已修复。在你自己的安装上确认存档能回到存档点之前，不要指望任务中途的手动存档。",
    "crash_title": "机械神教战役最终关崩溃",
    "crash_body": "Reddit 玩家回报，Adeptus Mechanicus 战役最终关崩溃后重开，主菜单可能消失，无法进战役、Skirmish 或读取档案，Last Stand 显示 index is out of range。留言的应急做法是关闭 Steam 云端存档，再删除 Documents/Dawn of War 4。这会清掉自定义涂装。先备份该文件夹。官方尚未确认。没有备份之前不要试。",
    "lore_summary": "开场剧情 — 默认折叠，可能涉及剧透，不含结局",
    "clock_title": "两种纪年，两个理由",
    "clock_body": "大裂隙之后，Kronus 和一部分 Blood Ravens 被切断。Deep Silver 的 crafting 文写，故事接在 Dawn of War: Dark Crusade 之后约 200 年，Cyrus 与 Jonah 前往 Kronus 是为了开始重建战团。Deep Silver 的 What we're building 写的是 Dark Crusade 之后的 years after（若干年后），他们是希望找到旧的战团。PLAION 宣传文，依本站人物与剧情页的引用，写 decades later（数十年后）。核对过的 GamesRadar+ 评测则写成初代游戏之后 200 年，这和 Dark Crusade 之后 200 年不是同一句。所引页面没有统一的纪年或出发理由。",
    "join_title": "开场谁和谁碰上",
    "join_body": "轨道上，Blood Ravens 遭 Warboss Gorgutz 的 Orks 伏击，双方都落到行星表面。Beastboss Guzcutta 已经在地面猎杀人类部队。Adeptus Mechanicus 挖进沙下，发现 Necron 复合体。官方先称它是墓，再称它是监狱，没有写里面锁着什么。这个秘密影响 Orks 与 Mechanicus，并把 Necrons 引回。Space Marines 在求生。他们和 Astra Militarum 被围时，Dark Angels 应援。官方称这是 Dawn of War 里第一次可以玩两个 Space Marine Chapter，然后在两者之间选择。这里只写开场怎么接上，不写结局。Blood Ravens 故事序章被描述为一位传奇指挥官归来。已公布的文字没有写出他的名字。",
    "forks_title": "每条线要你选什么",
    "forks_body": "Ork 深访：Gorgutz 一开始就在场，跟 Guzcutta 争谁是最大的 Boss。Adeptus Mechanicus：站在 Magos Dominus 一边，或跟 Potentia 决裂。Necron：神秘讯号、休眠的墓世界。Thothmek 想为王朝夺权。Ahmnok 倾向用利爪解决。Space Marines：人手不足的 Blood Ravens 偏小冲突、敌后侦察、精确打击。Dark Angels 仍有完整火力。官方称 Lion El'Jonson 是任何电子游戏中首位可玩的 Warhammer 40,000 Primarch。角色小，但是关键，不是每关可玩。AMA 2（Jan Theysen 与 Elliott，第三方转写）：大裂隙之后 Kronus 位于 Segmentum Nihilus（拼写依转写），所以 Lion 更合适，而且 Dark Angels 在游戏里很少作为主战团出现。Elliott 说 Lion 只以有限、稀少的方式出场。Jan 说他们不想让 Gabriel Angelos 当常规 Commander，因为可能过强。Lion 同样不是 Commander，不能在多人游戏使用，是战役的 special guest。这个比较没有把序章英雄说成 Angelos。",
    "ign_body": "IGN Gamescom 专访称，Dark Crusade 里 Space Marine 的胜利是正史。这句来自专访，不是 Deep Silver 的官方段落。专访其余句子在开发者日志页。本纪事不重述那部旧作。",
    "cgi_body": "Adeptus Mechanicus CGI：Magos Dominus Nulpherus-1 为了禁忌知识，带队进入 Kronus 上休眠的 Necron 墓，军团开始苏醒。Necron CGI：Chronomancer Thothmek 带领不死军团结束六千万年的沉睡，要夺回银河帝国。Space Marine CGI：Kronus 是 Blood Ravens 的征召世界。大裂隙之后，Captain Cyrus、Jonah Orion 和部队被切断。该文写几乎必败，直到 Dark Angels 抵达，而且那一句把世界拼成 Kronos。其他官方页用 Kronus。这些是开场，不是结局。Necron CGI 文仍印着旧的九月上市日期。那些日期已不是现况，见发行与版本页。",
    "eggs_summary": "尚未核实的粉丝线索 — 默认折叠，本站未在游戏内确认",
    "eggs_banner": "以下全部是明确标成尚未核实的粉丝线索。没有一则是已确认彩蛋。本站未在游戏内确认，也不重述它们提到的关卡。",
    "egg_pro": "序章。X 用户 @_Wet_Dog_ 指，序章的帝国卫队（Cadian）沿用了部分初代 Dawn of War 语音。The OG Voice Lines 有留言写，教学或序章的帝国卫队也有类似感觉，但没有把一整句台词只绑在序章。",
    "egg_ork": "兽人战役。还没有绑定单一 Ork 任务的玩家回报。某一章空白，只代表还没有绑定该章的回报。",
    "egg_ad": "机械修会战役。还没有绑定单一 Adeptus Mechanicus 任务的玩家回报。",
    "egg_nec": "死灵战役。还没有只绑在某一关 Necron 任务的回带。没有写关卡、只提到 Necron 语音的留言，放在未绑章节的语音。",
    "egg_sm1": "星际战士战役。Reddit 用户 Shoddy-Area342 指，Necron 战役之后的强制 Space Marine 任务用回初代经典语音。留言亦指 Space Marine 与 Guardsmen 有相当部分台词取自初代。本站未核对台词，也不重述该关。",
    "egg_sm2": "Reddit 用户 CEnderDragon 打完战役后写，潜行关里 Blood Ravens 因为要塞被占而生气，雪地让他想起 Dark Crusade 的要塞。同一帖说这可能牵强，而且自己没看到 Tau 或 Eldar 遗迹，只有一句含糊的、Blood Ravens 曾参与一场战争。这是一位玩家的印象，不是已定位的彩蛋。",
    "egg_map1": "世界地图，不绑单一任务。Reddit 用户 Diamondeye12 写，自己相信旧 Tau 首都附近有一座巨大弹坑。用词是相信，不是实地指引。本站未对过截图。",
    "egg_map2": "Reddit 用户 General_Reza_Zaydan 指，西北方一座大弹坑比 Necron 要塞标记更显眼。原帖先猜 Tyrea 之战，因没有雪改猜 Dark Crusade 开场的 Panrea Lowlands，其后编辑称那是 Tash'n/Asharis。留言者 TemporaryEditor9 写，Necron 标记可能因为要塞在地下所以看起来小，另一处则可能是 Tau 城市遭轨道轰炸后的遗迹。两帖可能在说同一个地图标记。本站未在游戏内对过位置，也不选定一个地名。",
    "egg_voice": "未绑章节的语音，来自 The OG Voice Lines。Additional_Crab_8241 写游戏里有 “ITS EVERY SOLDIER FOR HIMSELF”。Rustywatermel0n 引用 “I am here to fulfill my responsibilities!” 与 “Reporting in and ready for action, sir!”。Wazzzup3232 引用 “Here and ready, Sir!”。其后有留言写，除 Adeptus Mechanicus 外，各阵营都留有一些初代语音。MarsMissionMan 把无畏的 “At last, back to war” 同宣传口号放在一起，没有写关卡。有留言写，一接触 Necron、听到含糊电子音，就想起 Dark Crusade，没有写模式或关卡。",
    "index_title": "Wiki 任务表不能当成路线",
    "index_body": "dow4.wiki 与 game.wiki 列出战役标题、分支规则，甚至完整任务表与数量。这些标题和数量来自具名 wiki，不是官方页。Manufactorum Complex／Hive City 的取舍，是该站称为官方例子的句子。已引用的官方正文没有这句。每条战役的准确关数、总游玩时数、最优路线都尚未确认。本纪事不转载那张表。",
    "endings_summary": "结局与 Boss 剧透",
    "endings_body": "为避免剧透，本页暂不收录战役结局与 Boss 剧透。",
    "sources_label": "来源",
    "lab_campaign": "战役",
    "lab_story": "人物与剧情关系 — 时间和动机",
    "lab_join": "人物与剧情关系 — 开场",
    "lab_names": "官方已点名的人",
    "lab_cgi": "CGI 预告里的开场",
    "lab_lion": "开发者 AMA — Lion、Guilliman、Angelos",
    "lab_eggs": "彩蛋与前作回带",
    "lab_ama": "开发者 AMA",
    "lab_diaries": "开发者日志与专访",
    "lab_factions": "阵营",
    "lab_commanders": "指挥官与装备",
    "lab_open": "尚未确认",
    "lab_badges": "资料标签",
    "lab_disclaimer": "非官方粉丝攻略声明",
    "lab_archive": "本语言的系列档案",
    "lab_dark_crusade": "Dark Crusade 档案（繁体中文）",
    "lab_more_order": "战役页：四条线怎么接上",
    "lab_more_types": "战役页：具名预览与评测",
    "lab_more_play": "战役页：官方已确认",
    "lab_more_saves": "战役页：存档回报全文",
    "lab_more_crash": "战役页：崩溃回报",
    "lab_egg_pro": "彩蛋 — 序章",
    "lab_egg_ork": "彩蛋 — 兽人战役",
    "lab_egg_ad": "彩蛋 — 机械修会战役",
    "lab_egg_nec": "彩蛋 — 死灵战役",
    "lab_egg_sm": "彩蛋 — 星际战士战役",
    "lab_egg_map": "彩蛋 — 世界地图",
    "lab_egg_voice": "彩蛋 — 未写明章节的语音",
    "lab_wiki": "战役页：社区与尚未确认",
}

TEXT["ja"] = {
    "title": "キャンペーン紀事",
    "lede": "四つの Kronus キャンペーンで使う手順を先に書き、開幕の物語と未確認のファン情報は折りたたみます。ミッションごとの攻略ではなく、結末も、勝者の名前も書きません。",
    "nav_label": "紀事と関連ページ",
    "advice_title": "ミッションの助言",
    "advice_lead": "各項目のそばに出典を置きます。物語に触れる節は下で折りたたんであります。",
    "order_title": "推奨順であり、必須順ではない",
    "order_body": "PC Games（2026-10-21、約20時間のプレビュー）は、開発者が Orks、次に Adeptus Mechanicus、次に Necrons、最後に Space Marines を勧め、どの順でも遊べると書いています。Astra Militarum のプロローグが2ミッションあり、操作の導入を兼ねます。GamesRadar+（2026-11-30 のレビュー）は、ゲーム自体が Orks から始めるよう勧めると書いています。どちらも公式の必須順ではありません。最適ルートは公式ページにありません。プレビューの勧めに従うなら、プロローグ2本のあと Orks、Adeptus Mechanicus、Necrons、Space Marines です。",
    "types_title": "実際に出会う任務の型",
    "types_body": "GamesRadar+ が挙げるのは Annihilation、Maelstrom（マップ上に目標が現れ、相手より先に確保する）、Domination、Defense です。基地を建てない、物語寄りのパトロールと探索もあります。標準難度の AI はすでに積極的だったので、標準をゆっくりした序盤とは扱わないでください。2026-12-15 にそのレビューを照合すると、Skip Mission は一時停止メニューのボタンで、任務を飛ばしても結果がない、と書いてあります。本サイトのキャンペーン頁は、同じ操作をキャンペーンメニューにあるとまとめています。結果がない、という文はレビューの主張であり、公式パッチノートではありません。",
    "count_title": "一周で実際に入る任務数",
    "count_body": "AMA 2（2025-12-11、香港時間）は公式の会話を第三者が書き起こしたものです。約70ミッションで、一度のクリアでは全部は遊べない、とあります。任意の任務と、互いに排他的な任務があります。例は、どの Commander を選ぶか、どの領土を救うかです。多くの人は完全なプレイスルーで約50です。物語比重の高いものと、開放的でスカーミッシュに近いものがあります。Ork キャンペーンでは二人の Waaagh! ボスから選べます。Space Marine キャンペーンでは、しばしば Blood Ravens か Dark Angels のミッションを選べます。AMA 1 では、大きな物語は直線的だが、選択はミッションと物語に影響します。協力は二人で同じ軍を操作し、StarCraft 2 の Archon Mode に近く、二つの別基地ではありません。公式ページは 70+ ミッション、ソロまたは二人協力、multiple non-linear campaigns と書いています。2026年10月のプレビュー範囲（Astra Militarum／Space Marine のプロローグ、Ork と Adeptus Mechanicus の全編、分岐を合わせて 30+、Skirmish の 1v1）はプレビューであり、発売時の全任務表ではありません。",
    "play_title": "任務が解除される場所",
    "play_body": "Steam の発売時更新ログは、キャンペーンミッションがワールドマップで使えるようになると Play Mission でも解除される、と書いています。ワールドマップの会話が選択の影響を説明します。すでに出た任務を戻すための記述であり、任務名の一覧ではありません。",
    "saves_title": "任務途中の手動セーブは、まだ頼りにしない",
    "saves_body": "Hotfix 1.0.6 までの公式更新説明には、この件がありません。Reddit の insaneruffles は、任務の途中で手動セーブしたあと読み込むと、その任務の最初に戻ると書いています。flacman は Ork キャンペーンの終盤近くの手動セーブが破損して読み込めず、やり直したと書いています。Efficient-Writer2014 は、最後の手動セーブも任務の最初に戻った一方、自分の環境では F5 のクイックセーブが使えたと書いています。Steam の Widar1988 は、約13分前のオートセーブを読み込んでも成功せず、任務が最初からやり直しになり、ほぼ1時間分を失ったと書いています。i-dot はロードが壊れているとだけ書き、LOTSL はセーブが任務の最初しか残さないように見えると書いています。F5 が使えるという話は一人のプレイヤーの主張です。本サイトは実機で確認しておらず、対処法としては書きません。Patch 1（香港時間 2026-12-11 00:26:48）はキャンペーンのセーブ破損を書いていません。save という語が出るのは、マッチング設定が試合のあいだ保存される、という一文だけです。2026-12-13 14:16（香港時間）、Hellrazer は任務の途中で2回セーブし、どちらもセーブファイルが破損したというメッセージが出たと書いています。maxz は今日と昨日も同じことが起きたと書きますが、破損メッセージは書き直していません。任務の最初に戻る、という文と同じではありません。修正済みにはしません。自分の環境で、作った地点に戻ることを確認するまで、任務途中の手動セーブは頼りにしないでください。",
    "crash_title": "アデプトゥス・メカニクス最終任務のクラッシュ",
    "crash_body": "Reddit で、Adeptus Mechanicus キャンペーン最終任務のクラッシュ後に再起動するとメインメニューが消え、Campaign、Skirmish、Profile に入れず、Last Stand で index is out of range が出る、と報告されています。コメント上の暫定対処は Steam クラウドセーブを無効にして Documents/Dawn of War 4 フォルダを削除する方法です。カスタムのアーミーペインター配色が消えます。先にそのフォルダをバックアップしてください。公式は未確認です。バックアップの前に試さないでください。",
    "lore_summary": "開幕の物語 — 折りたたみ、ネタバレの可能性、結末は含まない",
    "clock_title": "二つの時計、二つの理由",
    "clock_body": "大いなる裂け目のあと、Kronus と Blood Ravens の一部は切り離されます。Deep Silver の crafting 記事は、物語が Dawn of War: Dark Crusade の約200年後から始まり、Cyrus と Jonah は戦団を再建し始めるために Kronus へ向かう、と書きます。Deep Silver の What we're building は、Dark Crusade の years after（数年後）とし、古い戦団を見つける望みで訪れる、と書きます。PLAION の宣伝文は、本サイトの登場人物頁が引くとおり、decades later（数十年後）です。照合した GamesRadar+ のレビューは、初代ゲームの200年後と書いており、Dark Crusade の200年後とは別の文です。引用した頁は、一つの時計にも一つの理由にも揃っていません。",
    "join_title": "開幕に誰が誰とぶつかるか",
    "join_body": "軌道上で Blood Ravens は Warboss Gorgutz の Orks に襲われ、双方とも惑星表面に落ちます。Beastboss Guzcutta はすでに地上で人類の部隊を狩っています。Adeptus Mechanicus は砂の下を掘り、Necron の複合体を見つけます。公式は最初に墓、次に監獄と呼び、中に何がロックされているかは書きません。この秘密は Orks と Mechanicus に影響し、Necrons を呼び戻します。Space Marines は生存を図ります。彼らと Astra Militarum が包囲されたとき、Dark Angels が応じます。公式は、二つの Space Marine Chapter を操作でき、そのあと両者から選べる、Dawn of War で最初のキャンペーンだとしています。ここにあるのは開幕のつながりであり、結末ではありません。Blood Ravens のストーリープロローグは、伝説の指揮官の帰還と説明されています。公開された文は彼の名を書きません。",
    "forks_title": "各編が選ばせるもの",
    "forks_body": "Ork の深掘り：Gorgutz は開始直後から登場し、Guzcutta と誰が最大のボスかを争います。Adeptus Mechanicus：Magos Dominus に付くか、Potentia と決裂するかを選びます。Necron：謎の信号と、休眠する墓世界。Thothmek は王朝のために権力を求め、Ahmnok は鉤爪で解決したがります。Space Marines：戦力不足の Blood Ravens は小さめの衝突、偵察、精密打撃に寄ります。Dark Angels はなお十分な火力を持ちます。公式は Lion El'Jonson を、あらゆるビデオゲームで初めて操作できる Warhammer 40,000 の Primarch としています。役割は小さいが重要で、すべてのミッションで操作できるわけではありません。AMA 2（Jan Theysen と Elliott、第三者の書き起こし）：大いなる裂け目のあと Kronus は Segmentum Nihilus にあり（綴りは書き起こしのとおり）、そのため Lion の方が適し、Dark Angels はゲームであまり主戦団として出ていなかった、とあります。Elliott は、Lion は限定的で稀にしか現れない、と述べます。Jan は、Gabriel Angelos を通常の Commander にしたくなかった、強すぎるかもしれないからです。Lion も Commander ではなく、マルチプレイでは操作できず、キャンペーンの special guest です。この比較は、プロローグの英雄を Angelos だとは名指ししません。",
    "ign_body": "IGN の Gamescom インタビューは、Dark Crusade における Space Marine の勝利を正史としています。この文は取材のもので、Deep Silver の公式の節ではありません。取材の残りは開発者日誌にあります。この紀事は旧作の筋を書き直しません。",
    "cgi_body": "Adeptus Mechanicus の CGI：Magos Dominus Nulpherus-1 が禁忌の知識を求め、Kronus の休眠した Necron の墓へ遠征し、軍団が目覚め始めます。Necron の CGI：Chronomancer Thothmek が、6,000万年の眠りから死なない軍団を率い、帝国を取り戻そうとします。Space Marine の CGI：Kronus は Blood Ravens の徴募世界です。大いなる裂け目のあと、Captain Cyrus、Jonah Orion とその部隊は切り離されます。記事は、Dark Angels が来るまで敗北はほぼ確実だとし、その文では世界を Kronos と綴ります。ほかの公式ページは Kronus です。これらは開幕であり、結末ではありません。Necron の CGI 記事は、古い9月の発売日をまだ印刷しています。その日付は現在のものではありません。発売とエディションの頁を見てください。",
    "eggs_summary": "未確認のファン情報 — 折りたたみ、ゲーム内未照合",
    "eggs_banner": "以下は、未確認だと明示したファンの手掛かりです。確認済みのイースターエッグは一つもありません。本サイトはゲーム内で照合しておらず、言及された任務の筋も書きません。",
    "egg_pro": "序章。X の @_Wet_Dog_ は、序章の帝国防衛軍（Cadian）が初代 Dawn of War の音声を一部使っていると書いています。The OG Voice Lines のコメントは、チュートリアルか序章の帝国防衛軍も同じ印象だったと書きますが、一つの台詞を序章だけに結び付けていません。",
    "egg_ork": "オークのキャンペーン。一つの Ork 任務に結び付いたプレイヤー報告はまだありません。空の章は、その章に結び付いた報告がまだないという意味です。",
    "egg_ad": "アデプトゥス・メカニクスのキャンペーン。一つの Adeptus Mechanicus 任務に結び付いたプレイヤー報告はまだありません。",
    "egg_nec": "ネクロンのキャンペーン。一つの Necron 任務だけに結び付いた小ネタはまだありません。任務名のない Necron の音声は、章が書かれていない音声に置きます。",
    "egg_sm1": "スペースマリーンのキャンペーン。Reddit の Shoddy-Area342 は、Necron キャンペーンのあとの強制 Space Marine 任務で、初代の定番ボイスが使われたと書いています。コメントも、Space Marine と Guardsmen の台詞のかなりの部分が初代からだ、と述べています。本サイトは台詞を照合しておらず、その任務の筋も書きません。",
    "egg_sm2": "Reddit の CEnderDragon は、クリア後、ステルス任務で Blood Ravens が砦を奪われたことに怒っており、雪が Dark Crusade の要塞を思わせたと書いています。同じ投稿は、これはこじつけかもしれず、Tau や Eldar の遺跡は見ず、Blood Ravens が戦争に加わったという曖昧な一文だけだった、と書きます。一人の印象であり、場所の分かった彩蛋ではありません。",
    "egg_map1": "ワールドマップ。一つの任務には結び付けません。Reddit の Diamondeye12 は、旧 Tau の首都の近くに巨大なクレーターがあると思う、と書いています。信じている、という書き方で、現地の案内ではありません。本サイトはスクリーンショットを照合していません。",
    "egg_map2": "Reddit の General_Reza_Zaydan は、北西の大きなクレーターが Necron 要塞の跡より目立つと書いています。投稿は最初に Tyrea の戦いと推測し、雪がないことから Dark Crusade 導入の Panrea Lowlands に変え、その後 Tash'n/Asharis だと編集しています。TemporaryEditor9 は、Necron の跡が小さく見えるのは要塞が地下だったからかもしれず、もう一方は軌道爆撃のあとの Tau の都市かもしれない、と書いています。二つの投稿は同じ地図上の印かもしれません。本サイトは位置を合わせておらず、一つの地名も選びません。",
    "egg_voice": "章が書かれていない音声。The OG Voice Lines より。Additional_Crab_8241 は “ITS EVERY SOLDIER FOR HIMSELF” があると書いています。Rustywatermel0n は “I am here to fulfill my responsibilities!” と “Reporting in and ready for action, sir!” を引用します。Wazzzup3232 は “Here and ready, Sir!” を引用します。あとのコメントは、Adeptus Mechanicus 以外の各勢力に初代の音声が一部残っていると書いています。MarsMissionMan はドレッドノートの “At last, back to war” を宣伝の文句と並べ、任務名は書いていません。あるコメントは、Necron に触れたときの不明瞭な電子音が Dark Crusade を思い出させたと書き、モードも任務名もありません。",
    "index_title": "Wiki の任務表はルートではない",
    "index_body": "dow4.wiki と game.wiki はキャンペーン名、分岐、任務の全表と数まで掲載しています。これらの名前と数は、名前のある wiki の記載であり、公式ページのものではありません。Manufactorum Complex／Hive City の取捨は、そのサイトが公式の例と呼ぶ文です。引用した公式本文にはその文がありません。キャンペーンごとの正確なミッション数、総プレイ時間、最適ルートは未確認です。この紀事はその表を転載しません。",
    "endings_summary": "結末とボスのネタバレ",
    "endings_body": "ネタバレを避けるため、このページではキャンペーンの結末とボスの情報を載せていません。",
    "sources_label": "出典",
    "lab_campaign": "キャンペーン",
    "lab_story": "登場人物と物語 — 時代と動機",
    "lab_join": "登場人物と物語 — 開幕",
    "lab_names": "公式が名を出した人物",
    "lab_cgi": "公式 CGI が足している開幕",
    "lab_lion": "開発者 AMA — Lion、Guilliman、Angelos",
    "lab_eggs": "イースターエッグと前作の小ネタ",
    "lab_ama": "開発者 AMA",
    "lab_diaries": "開発者日誌・インタビュー",
    "lab_factions": "勢力",
    "lab_commanders": "指揮官と装備",
    "lab_open": "未確認事項",
    "lab_badges": "資料ラベル",
    "lab_disclaimer": "非公式ファンガイドに関する免責",
    "lab_archive": "この言語のシリーズ資料",
    "lab_dark_crusade": "Dark Crusade 資料（繁体字中国語）",
    "lab_more_order": "キャンペーン頁：4本の線がどうつながるか",
    "lab_more_types": "キャンペーン頁：記名プレビューとレビュー",
    "lab_more_play": "キャンペーン頁：公式に確認できたこと",
    "lab_more_saves": "キャンペーン頁：セーブ報告の全文",
    "lab_more_crash": "キャンペーン頁：クラッシュ報告",
    "lab_egg_pro": "小ネタ — 序章",
    "lab_egg_ork": "小ネタ — オーク",
    "lab_egg_ad": "小ネタ — アデプトゥス・メカニクス",
    "lab_egg_nec": "小ネタ — ネクロン",
    "lab_egg_sm": "小ネタ — スペースマリーン",
    "lab_egg_map": "小ネタ — ワールドマップ",
    "lab_egg_voice": "小ネタ — 章が書かれていない音声",
    "lab_wiki": "キャンペーン頁：コミュニティと未確認",
}

TEXT["ko"] = {
    "title": "캠페인 연대기",
    "lede": "네 Kronus 캠페인에서 바로 쓸 조언을 먼저 적고, 개막 이야기와 미확인 팬 단서는 접어 둡니다. 임무별 공략이 아니며, 결말도, 승자가 누구인지도 쓰지 않습니다.",
    "nav_label": "연대기와 관련 문서",
    "advice_title": "임무 조언",
    "advice_lead": "각 문장 옆에 출처를 붙입니다. 이야기에 닿는 부분은 아래에서 접혀 있습니다.",
    "order_title": "권장 순서이며, 필수 순서는 아님",
    "order_body": "PC Games（2026-10-21, 약 20시간 프리뷰）는 개발자가 Orks, 다음 Adeptus Mechanicus, 다음 Necrons, 마지막 Space Marines 를 권하고, 순서는 바꿔도 된다고 적습니다. Astra Militarum 프롤로그가 두 임무 있으며, 조작을 가르치고 이야기를 엽니다. GamesRadar+（2026-11-30 리뷰）는 게임 자체가 Orks부터 시작하라고 권한다고 적습니다. 둘 다 공식 필수 순서가 아닙니다. 최적 경로는 공식 페이지에 없습니다. 프리뷰의 권고를 따르면, 프롤로그 두 임무 다음 Orks, Adeptus Mechanicus, Necrons, Space Marines 입니다.",
    "types_title": "실제로 만나는 임무 유형",
    "types_body": "GamesRadar+ 가 적은 유형은 Annihilation, Maelstrom（맵에 목표가 나타나며 상대보다 먼저 차지）, Domination, Defense 입니다. 기지 없이 진행하는 이야기 위주의 순찰과 탐색도 있습니다. 표준 난이도 AI는 이미 적극적이었으므로, 표준을 느린 오프닝으로 두지 마십시오. 2026-12-15에 그 리뷰를 대조하면, Skip Mission은 일시정지 메뉴의 버튼이고, 임무를 건너뛰어도 결과가 없다고 적습니다. 이 사이트의 캠페인 문서는 같은 조작을 캠페인 메뉴에 있다고 요약합니다. 결과가 없다는 문장은 리뷰의 주장이지, 공식 패치 노트가 아닙니다.",
    "count_title": "한 번에 실제로 들어가는 임무 수",
    "count_body": "AMA 2（2025-12-11, 홍콩 시간）는 공식 대화를 제3자가 옮긴 것입니다. 약 70개 임무이며, 한 번의 클리어에서는 전부 하지 않는다고 합니다. 선택 임무와 서로 배타적인 임무가 있습니다. 예는 어떤 Commander를 고르는지, 어느 영토를 구하는지입니다. 많은 사람은 완전한 플레이스루에서 약 50개입니다. 이야기 비중이 큰 임무와, 개방형이며 소규모 전투에 가까운 임무가 있습니다. Ork 캠페인에서는 Waaagh! 보스 둘 중 하나를 고를 수 있습니다. Space Marine 캠페인에서는 종종 Blood Ravens 또는 Dark Angels 임무를 고를 수 있습니다. AMA 1은 큰 서사는 선형이지만 선택은 임무와 이야기에 영향을 준다고 합니다. 협동은 두 사람이 같은 군대를 조작하며, StarCraft 2 Archon Mode에 가깝고, 기지 둘이 아닙니다. 공식 페이지는 70+ 임무, 솔로 또는 2인 협동, multiple non-linear campaigns라고 합니다. 2026년 10월 프리뷰 범위（Astra Militarum／Space Marine 프롤로그, Ork와 Adeptus Mechanicus 캠페인 전체, 분기를 합쳐 30+ 임무, Skirmish 1v1）는 프리뷰이며, 출시 임무 총표가 아닙니다.",
    "play_title": "임무가 풀리는 곳",
    "play_body": "Steam 출시 변경 로그는, 캠페인 임무가 월드맵에서 쓸 수 있게 되면 Play Mission에서도 잠금이 풀린다고 적습니다. 월드맵 대화가 선택의 결과를 설명합니다. 이미 나온 임무를 다시 찾는 설명이며, 공개된 임무 이름 목록이 아닙니다.",
    "saves_title": "임무 중 수동 저장은 아직 믿지 말 것",
    "saves_body": "Hotfix 1.0.6까지의 공식 업데이트 설명에는 이 항목이 없습니다. Reddit의 insaneruffles는 임무 중간에 수동 저장한 뒤 불러오면 그 임무의 맨 처음으로 돌아간다고 했습니다. flacman은 Ork 캠페인에서 거의 끝날 때 만든 수동 저장이 손상되어 다시 해야 했다고 했습니다. Efficient-Writer2014는 자신의 마지막 수동 저장도 임무 처음으로 돌아갔지만, 자신의 환경에서는 F5 빠른 저장이 됐다고 했습니다. Steam의 Widar1988은 약 13분 전 자동 저장을 불러와도 되지 않고 임무가 처음부터 다시 시작되어 거의 1시간을 잃었다고 했습니다. i-dot은 불러오기가 고장 났다고만 적었고, LOTSL은 저장이 임무 시작만 남기는 것처럼 보인다고 했습니다. F5가 된다는 말은 한 플레이어의 주장입니다. 이 사이트는 실기에서 확인하지 않았고 해결책으로 쓰지 않습니다. Patch 1（홍콩 시간 2026-12-11 00:26:48）은 캠페인 세이브 손상을 적지 않았습니다. save라는 말이 나오는 문장은, 매치메이킹 설정이 경기 사이에 저장된다는 한 줄뿐입니다. 2026-12-13 14:16（홍콩 시간）, Hellrazer는 임무 도중에 두 번 저장했는데 두 번 모두 세이브 파일이 손상됐다는 메시지가 나왔다고 했습니다. maxz는 오늘과 어제도 같은 일이 있었다고 했지만, 손상 메시지는 다시 적지 않았습니다. 불러오면 임무 처음으로 돌아간다는 문장과는 같지 않습니다. 수정됐다고 표시하지 않습니다. 자신의 설치에서 저장한 지점으로 돌아가는 것을 확인하기 전에는, 임무 중 수동 저장에 기대지 마십시오.",
    "crash_title": "아뎁투스 메카니쿠스 마지막 임무 크래시",
    "crash_body": "Reddit에서 Adeptus Mechanicus 캠페인 마지막 임무 중 크래시 후 재시작하면 메인 메뉴가 사라지고, Campaign, Skirmish, Profile에 들어갈 수 없으며, Last Stand에서 index is out of range 가 뜬다는 제보가 있습니다. 댓글의 임시 해결책은 Steam 클라우드 저장을 끄고 Documents/Dawn of War 4 폴더를 삭제하는 것입니다. 커스텀 도색이 지워집니다. 먼저 그 폴더를 백업하십시오. 공식 미확인입니다. 백업 전에 시도하지 마십시오.",
    "lore_summary": "개막 이야기 — 접힘, 스포일러 가능, 결말 없음",
    "clock_title": "두 가지 시계, 두 가지 이유",
    "clock_body": "대균열 이후 Kronus와 Blood Ravens의 일부가 끊깁니다. Deep Silver의 crafting 글은 이야기가 Dawn of War: Dark Crusade 이후 약 200년에서 시작되고, Cyrus와 Jonah가 전단을 다시 세우려고 Kronus로 향한다고 적습니다. Deep Silver의 What we're building 은 Dark Crusade 이후 years after（몇 년 뒤）라고 하고, 옛 전단을 찾으려 방문한다고 적습니다. PLAION 홍보 문구는, 이 사이트의 인물 문서가 인용한 대로, decades later（수십 년 뒤）입니다. 대조한 GamesRadar+ 리뷰는 원작 게임 이후 200년이라고 적으며, Dark Crusade 이후 200년과는 다른 문장입니다. 인용한 페이지는 시계 하나도, 이유 하나도 서로 같지 않습니다.",
    "join_title": "개막에 누가 누구와 맞붙나",
    "join_body": "궤도에서 Blood Ravens는 Warboss Gorgutz의 Orks에게 습격당하고, 양쪽 다 행성 표면에 내립니다. Beastboss Guzcutta는 이미 지상에서 인류 부대를 사냥하고 있습니다. Adeptus Mechanicus는 모래 아래를 파고 Necron 복합 시설을 찾습니다. 공식은 먼저 무덤, 다음으로 감옥이라 부르며, 안에 무엇이 잠겨 있는지는 쓰지 않습니다. 이 비밀은 Orks와 Mechanicus에 영향을 주고 Necrons를 다시 끌어들입니다. Space Marines는 생존을 꾀합니다. 그들과 Astra Militarum이 포위되자 Dark Angels가 응답합니다. 공식은 이것을, 두 Space Marine Chapter를 조작하고 그다음 둘 중 하나를 고를 수 있는 Dawn of War의 첫 캠페인이라고 합니다. 여기 있는 것은 개막의 연결이며, 결말이 아닙니다. Blood Ravens 이야기 프롤로그는 전설적인 지휘관의 귀환으로 설명됩니다. 공개된 글은 그의 이름을 쓰지 않습니다.",
    "forks_title": "각 줄이 고르게 하는 것",
    "forks_body": "Ork 심층: Gorgutz는 시작부터 등장하고, Guzcutta와 누가 가장 큰 보스인지를 다툽니다. Adeptus Mechanicus: Magos Dominus 편에 설지, Potentia와 결렬할지를 고릅니다. Necron: 수수께끼의 신호, 휴면 무덤 세계. Thothmek는 왕조를 위해 권력을 노리고, Ahmnok는 발톱으로 해결하려 합니다. Space Marines: 병력이 부족한 Blood Ravens는 작은 교전, 정찰, 정밀 타격에 기울고, Dark Angels는 여전히 충분한 화력을 갖습니다. 공식은 Lion El'Jonson을 어떤 비디오 게임에서든 처음으로 조작할 수 있는 Warhammer 40,000 Primarch라고 합니다. 역할은 작지만 중요하며, 모든 임무에서 조작할 수 있는 것은 아닙니다. AMA 2（Jan Theysen과 Elliott, 제3자 전사）: 대균열 이후 Kronus는 Segmentum Nihilus에 있고（철자는 전사 그대로）, 그래서 Lion이 더 맞았으며 Dark Angels는 게임에서 주 전단으로 많이 나오지 않았다고 합니다. Elliott는 Lion이 제한적이고 드물게만 나타난다고 합니다. Jan은 Gabriel Angelos를 일반 Commander로 두고 싶지 않았다고 합니다. 너무 강할 수 있기 때문입니다. Lion도 Commander가 아니고, 멀티플레이에서 조작할 수 없으며, 캠페인의 special guest입니다. 이 비교는 프롤로그의 영웅을 Angelos라고 지목하지 않습니다.",
    "ign_body": "IGN Gamescom 인터뷰는 Dark Crusade에서 Space Marine의 승리를 정사라고 합니다. 이 문장은 인터뷰의 것이며, Deep Silver 공식 절이 아닙니다. 나머지의 문장은 개발자 일지에 있습니다. 이 연대기는 그 구작을 다시 쓰지 않습니다.",
    "cgi_body": "Adeptus Mechanicus CGI: Magos Dominus Nulpherus-1이 금기된 지식을 찾아 Kronus의 휴면 Necron 무덤으로 원정하고, 군단이 깨어나기 시작합니다. Necron CGI: Chronomancer Thothmek가 6천만 년의 잠에서 죽지 않는 군단을 이끌고 제국을 되찾으려 합니다. Space Marine CGI: Kronus는 Blood Ravens의 모병 세계입니다. 대균열 이후 Captain Cyrus, Jonah Orion과 부대는 끊깁니다. 글은 Dark Angels가 올 때까지 패배가 거의 확실하다고 하고, 그 문장에서는 세계를 Kronos로 적습니다. 다른 공식 페이지는 Kronus입니다. 이것은 개막이며 결말이 아닙니다. Necron CGI 글은 아직 옛 9월 출시일을 인쇄하고 있습니다. 그 날짜는 현재가 아닙니다. 출시와 에디션 페이지를 보십시오.",
    "eggs_summary": "미확인 팬 단서 — 접힘, 게임에서 확인하지 않음",
    "eggs_banner": "아래는 미확인이라고 분명히 적은 팬 단서입니다. 확인된 이스터에그는 하나도 없습니다. 이 사이트는 게임에서 확인하지 않았고, 그 단서가 적은 임무의 줄거리도 다시 쓰지 않습니다.",
    "egg_pro": "프롤로그. X의 @_Wet_Dog_ 는 프롤로그의 제국 방위군（Cadian）이 초대 Dawn of War 대사 일부를 다시 쓴다고 적었습니다. The OG Voice Lines 댓글은 튜토리얼이나 프롤로그의 제국 방위군도 비슷했다고 적지만, 한 문장을 프롤로그에만 묶지 않습니다.",
    "egg_ork": "오크 캠페인. 한 Ork 임무에 묶인 플레이어 제보는 아직 없습니다. 빈 장은 그 장에 묶인 제보가 아직 없다는 뜻입니다.",
    "egg_ad": "아뎁투스 메카니쿠스 캠페인. 한 Adeptus Mechanicus 임무에 묶인 플레이어 제보는 아직 없습니다.",
    "egg_nec": "네크론 캠페인. 한 Necron 임무에만 묶인 오마주는 아직 없습니다. 임무 이름 없이 Necron 음성을 적은 댓글은, 장이 적히지 않은 음성에 둡니다.",
    "egg_sm1": "스페이스 마린 캠페인. Reddit의 Shoddy-Area342 는 Necron 캠페인 뒤 강제 Space Marine 임무에서 초대 클래식 대사가 들린다고 적었습니다. 댓글은 Space Marine과 Guardsmen 대사의 상당 부분이 초대에서 쓰였다고 적습니다. 이 사이트는 대사를 맞추지 않았고, 그 임무를 다시 쓰지 않습니다.",
    "egg_sm2": "Reddit의 CEnderDragon 은 캠페인을 끝낸 뒤, 잠입 임무에서 Blood Ravens가 요새를 빼앗긴 것에 화내고, 눈이 Dark Crusade 의 요새를 떠올리게 했다고 적었습니다. 같은 글은 이것이 억지일 수 있고, Tau나 Eldar 유적은 보지 못했으며, Blood Ravens가 전쟁에 참여했다는 모호한 문장만 있었다고 적습니다. 한 사람의 인상이며, 위치가 정해진 이스터에그가 아닙니다.",
    "egg_map1": "월드맵. 한 임무에 묶지 않습니다. Reddit의 Diamondeye12 는 옛 Tau 수도 근처에 거대한 분화구가 있다고 믿는다고 적었습니다. 믿는다는 표현이지, 현장 안내가 아닙니다. 이 사이트는 스크린샷을 맞추지 않았습니다.",
    "egg_map2": "Reddit의 General_Reza_Zaydan 은 북서쪽 큰 분화구가 Necron 요새 자국보다 더 눈에 띈다고 적었습니다. 글은 먼저 Tyrea 전투로 추측했다가, 눈이 없어서 Dark Crusade 도입부의 Panrea Lowlands 로 바꿨고, 이후 Tash'n/Asharis 라고 고쳤습니다. TemporaryEditor9 는 Necron 자국이 작아 보이는 이유는 요새가 지하였기 때문일 수 있고, 다른 쪽은 궤도 폭격 뒤의 Tau 도시일 수 있다고 적었습니다. 두 글은 같은 지도 표시일 수 있습니다. 이 사이트는 위치를 맞추지 않았고, 지명 하나도 고르지 않습니다.",
    "egg_voice": "장이 적히지 않은 음성. The OG Voice Lines. Additional_Crab_8241 은 “ITS EVERY SOLDIER FOR HIMSELF” 가 있다고 적었습니다. Rustywatermel0n 은 “I am here to fulfill my responsibilities!” 와 “Reporting in and ready for action, sir!” 를 인용했습니다. Wazzzup3232 는 “Here and ready, Sir!” 를 인용했습니다. 나중 댓글은 Adeptus Mechanicus 를 뺀 각 진영에 초대 음성이 일부 남았다고 적습니다. MarsMissionMan 은 드레드노트 대사 “At last, back to war” 를 홍보 문구와 나란히 적었고, 임무 이름은 쓰지 않았습니다. 한 댓글은 Necron 과 맞닥뜨릴 때의 전자음이 Dark Crusade 를 떠올리게 했다고 적었고, 모드도 임무 이름도 없습니다.",
    "index_title": "위키 임무표는 경로가 아님",
    "index_body": "dow4.wiki와 game.wiki는 캠페인 제목, 분기, 전체 임무표와 개수까지 적습니다. 이 제목과 개수는 이름이 있는 위키의 기록이며, 공식 페이지의 것이 아닙니다. Manufactorum Complex／Hive City의 선택은 그 사이트가 공식 예라고 부른 문장입니다. 인용한 공식 본문에는 그 문장이 없습니다. 캠페인별 정확한 임무 수, 총 플레이 시간, 최적 경로는 미확인입니다. 이 연대기는 그 표를 옮기지 않습니다.",
    "endings_summary": "결말과 보스 스포일러",
    "endings_body": "스포일러를 피하기 위해, 이 페이지는 캠페인 결말과 보스 정보를 싣지 않습니다.",
    "sources_label": "출처",
    "lab_campaign": "캠페인",
    "lab_story": "인물과 이야기 — 시기와 동기",
    "lab_join": "인물과 이야기 — 개막",
    "lab_names": "공식이 이름을 적은 인물",
    "lab_cgi": "공식 CGI 예고",
    "lab_lion": "개발자 AMA — Lion, Guilliman, Angelos",
    "lab_eggs": "이스터에그와 전작 오마주",
    "lab_ama": "개발자 AMA",
    "lab_diaries": "개발자 일지 및 인터뷰",
    "lab_factions": "진영",
    "lab_commanders": "커맨더와 장비",
    "lab_open": "아직 확인되지 않은 항목",
    "lab_badges": "자료 라벨",
    "lab_disclaimer": "비공식 팬 가이드 고지",
    "lab_archive": "이 언어의 시리즈 자료",
    "lab_dark_crusade": "Dark Crusade 자료（번체 중국어）",
    "lab_more_order": "캠페인 문서: 네 줄이 어떻게 이어지나",
    "lab_more_types": "캠페인 문서: 기자 명의 프리뷰와 리뷰",
    "lab_more_play": "캠페인 문서: 공식으로 확인된 내용",
    "lab_more_saves": "캠페인 문서: 저장 제보 전문",
    "lab_more_crash": "캠페인 문서: 크래시 제보",
    "lab_egg_pro": "오마주 — 프롤로그",
    "lab_egg_ork": "오마주 — 오크",
    "lab_egg_ad": "오마주 — 아뎁투스 메카니쿠스",
    "lab_egg_nec": "오마주 — 네크론",
    "lab_egg_sm": "오마주 — 스페이스 마린",
    "lab_egg_map": "오마주 — 월드맵",
    "lab_egg_voice": "오마주 — 장이 적히지 않은 음성",
    "lab_wiki": "캠페인 문서: 커뮤니티와 미확인",
}


def _smoke_one(locale: str) -> None:
    from html.parser import HTMLParser

    html = chronicle(locale)
    if f'lang="{locale}"' not in html:
        raise SystemExit(f"{locale}: lang missing")
    if "<script" in html.lower() or "<style" in html.lower():
        raise SystemExit(f"{locale}: script or style leaked")
    if re.search(r"<details\b[^>]*\bopen\b", html):
        raise SystemExit(f"{locale}: a spoiler gate is open by default")
    if html.count('<details class="spoiler-gate"') < 2:
        raise SystemExit(f"{locale}: expected collapsed spoiler gates")
    if 'class="ending-hold spoiler-gate"' not in html:
        raise SystemExit(f"{locale}: endings gate missing")
    for anchor in ANCHORS:
        if html.count(f'id="{anchor}"') != 1:
            raise SystemExit(f"{locale}: anchor {anchor} count {html.count(f'id={anchor!r}')}")
    ids = [m.group(1) for m in re.finditer(r'\bid="([^"]+)"', html)]
    if len(ids) != len(set(ids)):
        raise SystemExit(f"{locale}: duplicate ids")

    class Checker(HTMLParser):
        void = {"br", "img", "meta", "link", "input", "hr", "wbr"}

        def __init__(self) -> None:
            super().__init__(convert_charrefs=True)
            self.stack: list[str] = []
            self.bad: list[str] = []

        def handle_starttag(self, tag: str, attrs) -> None:
            if tag not in self.void:
                self.stack.append(tag)

        def handle_endtag(self, tag: str) -> None:
            if not self.stack or self.stack[-1] != tag:
                self.bad.append(f"end {tag} stack={self.stack[-4:]}")
            else:
                self.stack.pop()

    parser = Checker()
    parser.feed(html)
    parser.close()
    if parser.bad or parser.stack:
        raise SystemExit(f"{locale}: html imbalance {parser.bad} leftover={parser.stack}")

    head, _, rest = html.partition("<details")
    for needle in ("Play Mission", "Maelstrom", "Orks", "Adeptus Mechanicus", "Necrons", "Space Marines", "Skip Mission", "Archon", "F5", "Documents/Dawn of War 4"):
        if needle not in head:
            raise SystemExit(f"{locale}: advice {needle!r} not outside the spoiler gate")
    lore, _, tail = rest.partition('id="chronicle-eggs"')
    for needle in ("Angelos", "Kronos", "Nihilus", "Gorgutz", "Guzcutta"):
        if needle not in lore:
            raise SystemExit(f"{locale}: lore {needle!r} not inside the lore gate")
    if any(needle not in tail for needle in ("Manufactorum", "_Wet_Dog_", "Shoddy-Area342")) or (
        "Tash'n" not in tail and "Tash&#x27;n" not in tail
    ):
        raise SystemExit(f"{locale}: fan leads incomplete")
    banner = TEXT[locale]["eggs_banner"]
    if banner not in tail:
        raise SystemExit(f"{locale}: unverified banner not inside the fan gate")
    if TEXT[locale]["endings_body"] not in html:
        raise SystemExit(f"{locale}: empty endings body missing")
    for key, url in URL.items():
        if url not in html:
            raise SystemExit(f"{locale}: missing source {key}")
    if f"/dow4-guides/{locale}/campaign/" not in html:
        raise SystemExit(f"{locale}: campaign link missing")
    if f"/dow4-guides/{locale}/characters-story/" not in html:
        raise SystemExit(f"{locale}: story link missing")
    if f"/dow4-guides/{locale}/easter-eggs/" not in html:
        raise SystemExit(f"{locale}: easter egg link missing")
    if 'rel="noopener noreferrer"' not in html:
        raise SystemExit(f"{locale}: external rel missing")
    for other in LOCALES:
        if other == locale:
            continue
        leaked = f"/dow4-guides/{other}/"
        if other == "zh-Hant":
            allowed = "/dow4-guides/zh-Hant/archive/dark-crusade/"
            if leaked in html.replace(allowed, ""):
                raise SystemExit(f"{locale}: unexpected zh-Hant link")
        elif leaked in html:
            raise SystemExit(f"{locale}: leaked path {leaked}")
    dist = _ROOT / "dist" / locale
    for slug, id_key in (
        ("campaign", "campaign_saves"),
        ("characters-story", "story_clock"),
        ("easter-eggs", "egg_map"),
        ("dev-diaries", "diary_interview"),
    ):
        page = (dist / slug / "index.html").read_text(encoding="utf-8")
        frag = xref(locale)[id_key]
        if f'id="{frag}"' not in page:
            raise SystemExit(f"{locale}: {slug}#{frag} not in dist")
        if f"/dow4-guides/{locale}/{slug}/#{frag}" not in html:
            raise SystemExit(f"{locale}: chronicle did not link {slug}#{frag}")
    print(f"ok {locale} bytes={len(html)} anchors={len(ANCHORS)}")


def _smoke() -> None:
    for bad in ("", "EN", "zh-hant", "fr"):
        try:
            chronicle(bad)
        except ValueError:
            pass
        else:
            raise SystemExit(f"accepted bad locale {bad!r}")
    # Independent calls: each locale is rendered from a fresh entry, not from a shared HTML buffer.
    for locale in LOCALES:
        _smoke_one(locale)


if __name__ == "__main__":
    try:
        _smoke()
    except Exception as exc:
        print(exc, file=sys.stderr)
        raise
