#!/usr/bin/env python3
"""Build the War Ledger static guide from content/ markdown.

Edit content/dow4/pages/{locale}/*.md (keep the five locales on the same slugs),
then run: python scripts/build.py
Output: dist/  (GitHub Pages project site, base /dow4-guides/)
"""

from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

import markdown

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
DIST = ROOT / "dist"
SRC = ROOT / "src"
from atlas import board, label, metrics

BASE = "/dow4-guides"
ORIGIN = "https://kinfxhk.github.io/dow4-guides"
LOCALES = ["zh-Hant", "zh-Hans", "en", "ja", "ko"]
DEFAULT = "zh-Hant"

FONTS = (
    "https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700"
    "&family=Barlow:wght@400;600;700"
    "&family=Libre+Baskerville:wght@400;700"
    "&family=Noto+Sans+JP:wght@400;700&family=Noto+Sans+KR:wght@400;700"
    "&family=Noto+Sans+SC:wght@400;700&family=Noto+Sans+TC:wght@400;700"
    "&family=Noto+Serif+JP:wght@600;700&family=Noto+Serif+KR:wght@600;700"
    "&family=Noto+Serif+SC:wght@600;700&family=Noto+Serif+TC:wght@600;700"
    "&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap"
)
YOUTUBE = "https://www.youtube.com/@sc2nohope"

LANG_SHORT = {
    "zh-Hant": "繁",
    "zh-Hans": "简",
    "en": "EN",
    "ja": "日本語",
    "ko": "한국어",
}
LANG_NAME = {
    "zh-Hant": "繁體中文",
    "zh-Hans": "简体中文",
    "en": "English",
    "ja": "日本語",
    "ko": "한국어",
}

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pvp_faction_pages import PVP_FACTION_SLUGS, pvp_portal_html, render_pvp_faction
from tech_pages import (
    HOST_LABELS,
    TECH_FACTION_SLUGS,
    TECH_OVERVIEW_SLUG,
    render_tech_faction,
    render_tech_overview,
    tech_updated,
)

PLAY = ["gameplay-basics", "controls", "competitive", *PVP_FACTION_SLUGS, "skirmish-multiplayer"]
STORY = ["characters-story", "campaign", "easter-eggs"]
FACTIONS = ["factions", "commanders-equipment", "units-codex", TECH_OVERVIEW_SLUG, *TECH_FACTION_SLUGS]
MODES = ["last-stand", "army-painter"]
REF = ["achievements-database", "official-updates", "dev-diaries", "developer-ama", "reviews", "not-yet-confirmed", "badge-legend", "disclaimer"]
GROUP_SLUGS = {
    "play": PLAY,
    "story": STORY,
    "factions": FACTIONS,
    "modes": MODES,
    "reference": REF,
}
SUBLINKS = {
    "gameplay-basics",
    "controls",
    "factions",
    "campaign",
    "easter-eggs",
    "dev-diaries",
    "characters-story",
    "last-stand",
    "skirmish-multiplayer",
    "developer-ama",
    "units-codex",
    "competitive",
    "pvp-space-marines",
    "pvp-orks",
    "pvp-necrons",
    "pvp-adeptus-mechanicus",
    TECH_OVERVIEW_SLUG,
    *TECH_FACTION_SLUGS,
    "achievements-database",
}
LEARNING_PATH = [
    "overview",
    "release-editions",
    "system-reqs",
    "gameplay-basics",
    "controls",
    "competitive",
    "pvp-space-marines",
    "pvp-orks",
    "pvp-necrons",
    "pvp-adeptus-mechanicus",
    "skirmish-multiplayer",
    "characters-story",
    "campaign",
    "factions",
    "commanders-equipment",
    "units-codex",
    TECH_OVERVIEW_SLUG,
    *TECH_FACTION_SLUGS,
    "last-stand",
    "army-painter",
]
STORY_SLUGS = {"characters-story", "campaign"}
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]

# (slug, filename, collapse plot)
ARCHIVE = [
    ("dow1", "dow1.md", True),
    ("winter-assault", "winter-assault.md", True),
    ("dark-crusade", "dark-crusade.md", True),
    ("soulstorm", "soulstorm.md", True),
    ("definitive-edition", "definitive-edition.md", False),
    ("dow2", "dow2.md", True),
    ("chaos-rising", "chaos-rising.md", True),
    ("retribution", "retribution.md", True),
    ("last-stand-classic", "last-stand-classic.md", False),
    ("dow3", "dow3.md", False),
    ("series-modes", "series-modes.md", False),
    ("series-characters", "series-characters.md", True),
    ("series-reviews", "series-reviews.md", False),
    ("controls-hotkeys", "controls-hotkeys.md", False),
    ("equipment", "equipment.md", False),
]

AMA_LABEL = {
    "zh-Hant": "官方陳述，第三方 Reddit 轉寫官方 Discord AMA",
    "zh-Hans": "官方陈述，第三方 Reddit 转写官方 Discord AMA",
    "en": "Official statement, third-party Reddit transcription of official Discord AMA",
    "ja": "公式発言、第三者による公式 Discord AMA の Reddit 書き起こし",
    "ko": "공식 발언, 제3자의 공식 Discord AMA Reddit 전사",
}

KICK = {
    "beginner": {
        "zh-Hant": "新手入門",
        "zh-Hans": "新手入门",
        "en": "For new players",
        "ja": "初心者向け",
        "ko": "초보자",
    },
    "advanced": {
        "zh-Hant": "進階／深度遊玩",
        "zh-Hans": "进阶／深度游玩",
        "en": "Advanced / hardcore",
        "ja": "上級／深入り",
        "ko": "고급／하드코어",
    },
    "official": {
        "zh-Hant": "官方",
        "zh-Hans": "官方",
        "en": "Official",
        "ja": "公式",
        "ko": "공식",
    },
    "third": {
        "zh-Hant": "第三方",
        "zh-Hans": "第三方",
        "en": "Third-party",
        "ja": "第三者",
        "ko": "제3자",
    },
    "unconfirmed": {
        "zh-Hant": "尚未確認",
        "zh-Hans": "尚未确认",
        "en": "Unconfirmed",
        "ja": "未確認",
        "ko": "미확인",
    },
}

EXACT = {
    "Official": "official",
    "Third-party": "third",
    "Unconfirmed": "unconfirmed",
    "官方": "official",
    "第三方": "third",
    "第三者": "third",
    "尚未確認": "unconfirmed",
    "尚未确认": "unconfirmed",
    "公式": "official",
    "未確認": "unconfirmed",
    "공식": "official",
    "제3자": "third",
    "미확인": "unconfirmed",
    "待研究": "inbox-research",
    "待核實": "inbox-verify",
    "待核实": "inbox-verify",
    "待整理": "inbox-organize",
    "To research": "inbox-research",
    "To verify": "inbox-verify",
    "To file": "inbox-organize",
    "調査待ち": "inbox-research",
    "照合待ち": "inbox-verify",
    "整理待ち": "inbox-organize",
    "조사 대기": "inbox-research",
    "확인 대기": "inbox-verify",
    "정리 대기": "inbox-organize",
}

UI = {
    "zh-Hant": {
        "wordmark": "破曉之戰 IV 攻略網站",
        "brand_sub": "Dawn of War IV",
        "skip": "跳至內容",
        "search": "搜尋攻略",
        "search_empty": "沒有符合的頁面",
        "lang": "語言",
        "menu": "目錄",
        "close": "關閉目錄",
        "toc": "本頁目錄",
        "updated": "資料日期",
        "more": "聲明全文",
        "sources_label": "來源表",
        "site_notes_label": "建站說明",
        "chip": "非官方",
        "credit": "本站由 KinGor RTS 製作。YouTube 頻道：",
        "updates_title": "最近更新",
        "where": "位置",
        "whole_page": "全頁",
        "first_publish": "首次公開",
        "hk_time": "香港時間",
        "groups": {
            "start": "從這裡開始",
            "play": "PVP 與競技",
            "story": "戰役與劇情",
            "factions": "派系與圖鑑",
            "modes": "背水一戰與塗裝",
            "archive": "系列檔案",
            "reference": "參考與標籤",
            "site": "網站",
        },
        "all_pages": "全部頁面（原清單）",
        "archive_note": "經典系列目前只有繁體中文。",
        "archive_banner": "此區為《Dawn of War》經典舊作資料存檔，並非《Dawn of War IV》內容。",
        "research_banner": "這份索引屬於舊作研究庫。Dawn of War IV 以本站主欄為準；索引裡若寫當時未核對 DoW IV，不要蓋過主欄。",
        "spoiler_summary": "舊作情節（含可能的結局）— 預設摺起",
        "ending_summary": "結局與 Boss 劇透",
        "ending_body": "為避免劇透，本頁暫不收錄戰役結局與 Boss 劇透。",
        "sources_stub": "來源表目前只有繁體中文，連結到研究時打開的 URL，沒有另譯。",
        "notes_stub": "建站說明（資訊架構）目前只有繁體中文。",
        "open_zh": "打開繁中原文",
        "zh_tag": "繁中",
        "footer_note": "非官方粉絲攻略網站，僅供查閱與交流。",
        "not_found": "找不到這個頁面。",
    },
    "zh-Hans": {
        "wordmark": "战争黎明 IV 攻略网站",
        "brand_sub": "Dawn of War IV",
        "skip": "跳到内容",
        "search": "搜索攻略",
        "search_empty": "没有符合的页面",
        "lang": "语言",
        "menu": "目录",
        "close": "关闭目录",
        "toc": "本页目录",
        "updated": "资料日期",
        "more": "声明全文",
        "sources_label": "来源表",
        "site_notes_label": "建站说明",
        "chip": "非官方",
        "credit": "本站由 KinGor RTS 制作。YouTube 频道：",
        "updates_title": "最近更新",
        "where": "位置",
        "whole_page": "全页",
        "first_publish": "首次公开",
        "hk_time": "香港时间",
        "groups": {
            "start": "从这里开始",
            "play": "玩法",
            "story": "战役与剧情",
            "factions": "派系",
            "modes": "模式",
            "archive": "系列档案",
            "reference": "参考与标签",
            "site": "网站",
        },
        "all_pages": "全部页面（原清单）",
        "archive_note": "经典系列目前只有繁体中文。",
        "archive_banner": "此区为《Dawn of War》经典旧作资料存档，并非《Dawn of War IV》内容。",
        "research_banner": "这份索引属于旧作研究库。Dawn of War IV 以本站主栏为准。",
        "spoiler_summary": "旧作情节（含可能的结局）— 默认折叠",
        "ending_summary": "结局与 Boss 剧透",
        "ending_body": "为避免剧透，本页暂不收录战役结局与 Boss 剧透。",
        "sources_stub": "来源表目前只有繁体中文，链到研究时打开的 URL，没有另译。",
        "notes_stub": "建站说明（信息架构）目前只有繁体中文。",
        "open_zh": "打开繁中原文",
        "zh_tag": "繁中",
        "footer_note": "非官方粉丝攻略网站，仅供查阅与交流。",
        "not_found": "找不到这个页面。",
    },
    "en": {
        "wordmark": "Dawn of War IV Guide",
        "brand_sub": "Warhammer 40,000",
        "skip": "Skip to content",
        "search": "Search the guide",
        "search_empty": "No matching pages",
        "lang": "Language",
        "menu": "Contents",
        "close": "Close menu",
        "toc": "On this page",
        "updated": "Dated",
        "more": "Full disclaimer",
        "sources_label": "Source table",
        "site_notes_label": "Site notes",
        "chip": "Unofficial",
        "credit": "Made by KinGor RTS. YouTube:",
        "updates_title": "Recent updates",
        "where": "Where",
        "whole_page": "Whole page",
        "first_publish": "First publication",
        "hk_time": "Hong Kong time",
        "groups": {
            "start": "Start here",
            "play": "PVP & Competitive",
            "story": "Campaign and story",
            "factions": "Factions & Codex",
            "modes": "Last Stand & Painter",
            "archive": "Series archive",
            "reference": "Reference and labels",
            "site": "Site",
        },
        "all_pages": "All pages (source list)",
        "archive_note": "The classic series is currently in Traditional Chinese only.",
        "archive_banner": "This section archives the classic Dawn of War games, not Dawn of War IV.",
        "research_banner": "This index belongs to the classic-series research set. Dawn of War IV lives in the main guide.",
        "spoiler_summary": "Classic-series plot (may include endings) — collapsed",
        "ending_summary": "Endings and boss spoilers",
        "ending_body": "To avoid spoilers, this page does not cover campaign endings or boss reveals.",
        "sources_stub": "The source table is currently Traditional Chinese. It links the URLs opened while researching and is not translated here.",
        "notes_stub": "The site-structure notes are currently Traditional Chinese.",
        "open_zh": "Open the Traditional Chinese original",
        "zh_tag": "繁中",
        "footer_note": "An unofficial fan guide, for reference and discussion.",
        "not_found": "That page is not in this guide.",
    },
    "ja": {
        "wordmark": "Dawn of War IV 攻略ガイド",
        "brand_sub": "Warhammer 40,000",
        "skip": "本文へ",
        "search": "攻略を検索",
        "search_empty": "一致するページがありません",
        "lang": "言語",
        "menu": "目次",
        "close": "目次を閉じる",
        "toc": "このページ",
        "updated": "日付",
        "more": "免責全文",
        "sources_label": "出典表",
        "site_notes_label": "サイト構成",
        "chip": "非公式",
        "credit": "制作：KinGor RTS。YouTube：",
        "updates_title": "最近の更新",
        "where": "位置",
        "whole_page": "ページ全体",
        "first_publish": "初公開",
        "hk_time": "香港時間",
        "groups": {
            "start": "ここから始める",
            "play": "PVP・対戦",
            "story": "キャンペーンと物語",
            "factions": "勢力・図鑑",
            "modes": "ラストスタンド・塗装",
            "archive": "シリーズ資料庫",
            "reference": "参照とラベル",
            "site": "サイト",
        },
        "all_pages": "全ページ（元の一覧）",
        "archive_note": "旧作シリーズは現在、繁体字中国語のみです。",
        "archive_banner": "この欄は『Dawn of War』旧作の資料庫であり、『Dawn of War IV』の内容ではありません。",
        "research_banner": "この索引は旧作の調査庫です。Dawn of War IV は主ガイドを見てください。",
        "spoiler_summary": "旧作の筋（結末を含む場合あり）— 折りたたみ",
        "ending_summary": "結末とボスのネタバレ",
        "ending_body": "ネタバレを避けるため、このページではキャンペーンの結末とボスの情報を載せていません。",
        "sources_stub": "出典表は現在、繁体字中国語のみです。調査時に開いた URL へのリンクで、ここでは翻訳していません。",
        "notes_stub": "サイト構成メモは現在、繁体字中国語のみです。",
        "open_zh": "繁体字の原文を開く",
        "zh_tag": "繁中",
        "footer_note": "非公式のファン攻略サイトです。調べものと情報交換のために。",
        "not_found": "このページは見つかりません。",
    },
    "ko": {
        "wordmark": "던 오브 워 IV 공략 가이드",
        "brand_sub": "Dawn of War IV",
        "skip": "본문으로",
        "search": "공략 검색",
        "search_empty": "맞는 페이지가 없습니다",
        "lang": "언어",
        "menu": "목차",
        "close": "목차 닫기",
        "toc": "이 페이지",
        "updated": "날짜",
        "more": "고지 전문",
        "sources_label": "출처표",
        "site_notes_label": "사이트 구성",
        "chip": "비공식",
        "credit": "제작: KinGor RTS. YouTube:",
        "updates_title": "최근 업데이트",
        "where": "위치",
        "whole_page": "페이지 전체",
        "first_publish": "첫 공개",
        "hk_time": "홍콩 시간",
        "groups": {
            "start": "여기서 시작",
            "play": "플레이",
            "story": "캠페인과 이야기",
            "factions": "진영",
            "modes": "모드",
            "archive": "시리즈 자료",
            "reference": "참고와 라벨",
            "site": "사이트",
        },
        "all_pages": "전체 페이지（원 목록）",
        "archive_note": "구작 시리즈는 현재 번체 중국어만 있습니다.",
        "archive_banner": "이 구역은 《Dawn of War》 구작 자료 보관이며, 《Dawn of War IV》 내용이 아닙니다.",
        "research_banner": "이 색인은 구작 연구 목록입니다. Dawn of War IV 는 본 가이드를 보세요.",
        "spoiler_summary": "구작 줄거리（결말이 있을 수 있음）— 접힘",
        "ending_summary": "결말과 보스 스포일러",
        "ending_body": "스포일러를 피하기 위해, 이 페이지는 캠페인 결말과 보스 정보를 싣지 않습니다.",
        "sources_stub": "출처표는 현재 번체 중국어만 있습니다. 조사할 때 연 URL 로 이어지며, 여기서 번역하지 않았습니다.",
        "notes_stub": "사이트 구성 메모는 현재 번체 중국어만 있습니다.",
        "open_zh": "번체 원문 열기",
        "zh_tag": "繁中",
        "footer_note": "비공식 팬 공략 사이트입니다. 찾아보고 의견을 나누는 용도입니다.",
        "not_found": "이 페이지를 찾을 수 없습니다.",
    },
}

MD = markdown.Markdown(extensions=["extra", "sane_lists"], output_format="html5")
TOKEN_RE = re.compile(
    r"\[[^\]]*(?:Official|Third-party|Unconfirmed)[^\]]*\]"
    r"|【[^】]*(?:官方|第三方|尚未確認|尚未确认|公式|第三者|未確認|공식|제3자|미확인)[^】]*】"
    r"(?:\s*(?:對|对|対|대)\s*【[^】]+】[^。\n*]{0,24}[：:]?)?"
)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def md_html(text: str) -> str:
    MD.reset()
    return MD.convert(text)


def classify(plain: str) -> str:
    if any(s in plain for s in ("轉寫", "转写", "書き起こし", "전사", "transcription")):
        if any(s in plain for s in ("陳述", "陈述", "発言", "발언", "statement", "Statement", "官方", "公式", "공식", "Official")):
            return "ama"
    if re.search(
        r"\bvs\.?\b|(?<!核)(?:對|对|対|대)\s*(?:この|这场|這場|이\s*)?\s*(?:【|\[|官方|第三方|第三者|Third|AMA|公式|제3자)",
        plain,
        re.I,
    ):
        return "conflict"
    has_off = bool(re.search(r"Official|官方|公式|공식", plain))
    has_third = bool(re.search(r"Third-party|第三方|第三者|제3자", plain))
    has_un = bool(re.search(r"Unconfirmed|尚未確認|尚未确认|未確認|미확인|未獨立|未独立|独自照合|단독", plain))
    if (has_third and has_un) or (has_un and has_off):
        return "mixed"
    if has_un:
        return "unconfirmed"
    if has_third:
        return "third"
    if has_off:
        return "official"
    return "note"


def badge_span(text: str, kind: str) -> str:
    short = " badge-short" if len(text) <= 18 else ""
    return f'<span class="badge badge-{kind}{short}">{esc(text)}</span>'


def badge_from_plain(plain: str) -> str:
    kind = classify(plain)
    if kind == "conflict":
        parts = re.split(r"\s*(?:vs\.?|(?<!核)(?:對|对|対|대))\s*", plain, maxsplit=1, flags=re.I)
        if len(parts) == 2:
            left, right = parts[0].strip(" ：:"), parts[1].strip()
            if any(w in left for w in ("Official", "官方", "公式", "공식")):
                left_kind = "official"
            else:
                left_kind = "note"
            if any(w in right for w in ("Third-party", "第三方", "第三者", "제3자")):
                right_kind = "third"
            elif re.search(r"AMA", right, re.I):
                right_kind = "ama"
            elif any(w in right for w in ("Unconfirmed", "尚未", "未確認", "미확인")):
                right_kind = "unconfirmed"
            else:
                right_kind = "note"
            return (
                '<span class="badge-pair">'
                + badge_span(left, left_kind)
                + '<span class="badge-vs" aria-hidden="true">|</span>'
                + badge_span(right, right_kind)
                + "</span>"
            )
    return badge_span(plain, "conflict" if kind == "conflict" else kind)


def badge_from_token(token: str) -> str:
    plain = token.replace("【", "").replace("】", "").replace("[", "").replace("]", "")
    plain = re.sub(r"\s+", " ", plain).strip()
    return badge_from_plain(plain)


def replace_bold(text: str) -> str:
    def repl(match: re.Match[str]) -> str:
        inner = match.group(1)
        stripped = inner.strip()
        if stripped in EXACT:
            return badge_span(stripped, EXACT[stripped])
        if "[" in inner or "【" in inner:
            new = TOKEN_RE.sub(lambda tm: badge_from_token(tm.group(0)), inner)
            if new != inner:
                leftover = re.sub(r"<span\b.*?</span>", "", new, flags=re.S)
                leftover = re.sub(r"[\s:：*]+", "", leftover)
                if leftover:
                    return f"**{new}**"
                return new
        if (
            len(stripped) <= 70
            and stripped.endswith((":", "："))
            and re.match(r"^(Official|Third-party|Unconfirmed|官方|第三方|公式|第三者|공식|제3자)", stripped)
        ):
            return badge_from_plain(stripped)
        return match.group(0)

    return re.sub(r"\*\*([^*\n]+)\*\*", repl, text)


def linkify(text: str) -> str:
    def repl(match: re.Match[str]) -> str:
        raw = match.group(0)
        url = clean_url(raw)
        tail = raw[len(url):] if raw.startswith(url) else ""
        return f"[{url}]({url}){tail}"

    return re.sub(r"(?<![\(\"\[])" + URL_FIND.pattern, repl, text)


def page_url(locale: str, slug: str) -> str:
    if slug in ("", "index"):
        return f"{BASE}/{locale}/"
    return f"{BASE}/{locale}/{slug}/"


def archive_url(slug: str) -> str:
    if slug in ("", "index"):
        return f"{BASE}/zh-Hant/archive/"
    return f"{BASE}/zh-Hant/archive/{slug}/"


def abs_url(path: str) -> str:
    """Absolute URL for a path that already includes BASE.

    ORIGIN is the project-Pages root and already ends with /dow4-guides.
    page_url() also starts with /dow4-guides, so the two must not be concatenated.
    """
    if path in ("", "/"):
        return ORIGIN + "/"
    if not path.startswith("/"):
        path = "/" + path
    if path == BASE or path.startswith(BASE + "/"):
        host = ORIGIN[: -len(BASE)] if ORIGIN.endswith(BASE) else ORIGIN
        return host + path
    return ORIGIN + path


def resolve(href: str, locale: str) -> str:
    if href.startswith(("http://", "https://", "mailto:", "#", BASE + "/")):
        return href
    path, _, frag = href.partition("#")
    suffix = f"#{frag}" if frag else ""
    name = path.split("/")[-1]
    if name in ("SOURCES.md", "SITE-IA.md", "research-index.md"):
        return ""
    if path.endswith(".md"):
        slug = path.split("/")[-1][:-3]
        if slug in {item[0] for item in ARCHIVE}:
            return archive_url(slug) + suffix
        return page_url(locale, slug) + suffix
    return href


PAGE_TITLES: dict[str, dict[str, str]] = {}


def load_page_titles() -> dict[str, dict[str, str]]:
    """Titles taken from each page's front matter, else that file's own H1."""
    found: dict[str, dict[str, str]] = {loc: {} for loc in LOCALES}
    for locale in LOCALES:
        folder = CONTENT / "dow4" / "pages" / locale
        for path in folder.glob("*.md"):
            meta, body = parse_front(path.read_text(encoding="utf-8"))
            title = meta.get("title") or first_h1(body)
            if title:
                found[locale][path.stem] = title
    return found


def label_for_filename(text: str, locale: str) -> str | None:
    name = text.strip().split("/")[-1]
    key = name.lower()
    if key == "sources.md":
        return UI[locale]["sources_label"]
    if key == "site-ia.md":
        return UI[locale]["site_notes_label"]
    if not key.endswith(".md"):
        return None
    return PAGE_TITLES.get(locale, {}).get(name[:-3])


def retitle_filename_links(doc: str, locale: str) -> str:
    def repl(match: re.Match[str]) -> str:
        visible = html.unescape(match.group(2))
        label = label_for_filename(visible, locale)
        if not label:
            return match.group(0)
        return match.group(1) + esc(label) + match.group(3)

    return re.sub(r"(<a\b[^>]*>)([^<]+)(</a>)", repl, doc)


def rewrite_hrefs(doc: str, locale: str) -> str:
    def repl(match: re.Match[str]) -> str:
        raw = html.unescape(match.group(1))
        name = raw.split("#", 1)[0].split("?")[0].split("/")[-1]
        if name in ("SOURCES.md", "SITE-IA.md", "research-index.md"):
            return 'data-private-link="1"'
        target = resolve(raw, locale)
        if not target:
            return 'data-private-link="1"'
        return f'href="{esc(target)}"'

    doc = re.sub(r'href="([^"]+)"', repl, doc)
    return re.sub(r'<a data-private-link="1">([^<]*)</a>', r"\1", doc)


def externalize(doc: str) -> str:
    def repl(match: re.Match[str]) -> str:
        tag, href = match.group(0), match.group(1)
        if href.startswith("http") and "target=" not in tag:
            return tag[:-1] + ' target="_blank" rel="noopener noreferrer">'
        return tag

    return re.sub(r'<a href="([^"]*)"[^>]*>', repl, doc)


def wrap_tables(doc: str) -> str:
    def mark(table_match: re.Match[str]) -> str:
        table = table_match.group(0)

        def cell(match: re.Match[str]) -> str:
            tag, inner = match.group(1), match.group(2)
            text = re.sub(r"<[^>]+>", "", inner)
            text = html.unescape(text).strip()
            numeric = bool(
                re.search(r"USD|HKD|港幣|港币|香港ドル|홍콩 달러", text)
                or (len(text) <= 48 and re.search(r"(?:HK)?\$\s*\d|\d+(?:\.\d+)?\s*GB\b", text))
            )
            if not numeric or "class=" in match.group(0):
                return match.group(0)
            return f'<{tag} class="num">{inner}</{tag}>'

        table = re.sub(r"<(th|td)>(.*?)</\1>", cell, table, flags=re.S)
        return f'<div class="table-wrap">{table}</div>'

    return re.sub(r"<table\b.*?</table>", mark, doc, flags=re.S)


SRC_UI = {
    "zh-Hant": {
        "heading": "來源",
        "method": "核實方法",
        "standing": "已打開來源；官方／第三方／尚未確認。",
        "legend": "資料標籤",
    },
    "zh-Hans": {
        "heading": "来源",
        "method": "核实方法",
        "standing": "已打开来源；官方／第三方／尚未确认。",
        "legend": "资料标签",
    },
    "en": {
        "heading": "Sources",
        "method": "How it was checked",
        "standing": "Opened source; Official / Third-party / Unconfirmed.",
        "legend": "Source labels",
    },
    "ja": {
        "heading": "出典",
        "method": "確認の仕方",
        "standing": "開いた出典。公式／第三者／未確認。",
        "legend": "資料ラベル",
    },
    "ko": {
        "heading": "출처",
        "method": "확인 방법",
        "standing": "연 출처. 공식／제3자／미확인.",
        "legend": "자료 라벨",
    },
}
SRC_LABEL = re.compile(
    r"^(?:社區|社区|コミュニティ|커뮤니티)?\s*"
    r"(?P<label>來源|来源|Sources?|出典|출처)"
    r"\s*(?:（[^）\n]{0,16}）|\([^)\n]{0,16}\))?\s*[:：]\s*(?P<rest>.*)$",
    re.I,
)
# ASCII URL characters, plus the en dash and em dash used in Wikipedia titles.
# Stop before whitespace, quotes, brackets, CJK, and fullwidth punctuation.
URL_FIND = re.compile(r"https?://(?:[A-Za-z0-9\-._~:/?#@!$&*+,;=%()]|\u2013|\u2014)+")
MD_LINK = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")
_URL_TAIL = re.compile(
    r"(?:[\u3000-\u303F\uFF00-\uFFEF\u4E00-\u9FFF\u3400-\u4DBF\u3040-\u30FF\uAC00-\uD7AF"
    r"（）「」『』【】。，、；：！？])+$"
)


def clean_url(url: str) -> str:
    url = _URL_TAIL.sub("", url)
    url = url.rstrip(".,;:!?\"'")
    while url.endswith(")") and url.count("(") < url.count(")"):
        url = url[:-1]
    return url


def url_key(url: str) -> str:
    url = clean_url(url)
    if url.endswith("/"):
        url = url[:-1]
    return url


def host_label(url: str) -> str:
    host = urlparse(clean_url(url)).netloc.lower()
    if host in HOST_LABELS:
        return HOST_LABELS[host]
    if host.startswith("www."):
        host = host[4:]
    return host or url


def line_urls(text: str) -> list[str]:
    return [clean_url(item) for item in URL_FIND.findall(text)]


_PROCESS_OPENED = re.compile(
    r"(?:打開|打开)\s*20\d\d-\d\d-\d\d(?:\s+\d{1,2}:\d{2})?(?:\s*上午|\s*下午)?"
    r"(?:\s*[（(]香港時間[）)]|\s*香港時間)?"
)
_PROCESS_REV = re.compile(
    r"[—–\-]*\s*修[訂订]\s*20\d\d-\d\d-\d\d(?:\s*上午|\s*下午)?(?:\s*[（(]香港時間[）)]|\s*香港時間)?"
)
_RELIC_STAFF = re.compile(r"[—–\-]*\s*Relic Staff[，,]\s*更新\s*20\d\d-\d\d-\d\d")
_LABEL_ONLY = re.compile(
    r"^(?:任務例|補充手冊|Feral 手冊|上述 PDF|上述|Steam DE 商店頁|同上 Campaign 頁|"
    r"同上官方 PDF|StrategyWiki Controls|香港時間|HKT|各關\s*等)[：:。．]?$"
)


def drop_source_annotations(text: str) -> str:
    """Remove verification notes from a source remainder. Leave reader punctuation."""
    text = re.sub(
        r"\s*[（(][^）)\n]*(?:pdftotext|指南正文|Firecrawl)[^）)\n]*[）)]\s*。?",
        "",
        text,
        flags=re.I,
    )
    text = re.sub(r"\s*[（(][^）)\n]*(?:頁末|页末)[^）)\n]*[）)]", "", text)
    text = re.sub(r"\s*[（(][^）)\n]*頁首\s*HOT KEYS[^）)\n]*[）)]", "", text, flags=re.I)
    text = re.sub(r"\s*[（(][^）)\n]*用來警示[^）)\n]*[）)]", "", text)
    text = re.sub(r"\s*[（(][^）)\n]*目錄列出同樣關卡順序[^）)\n]*[）)]", "", text)
    text = re.sub(r"\s*[（(]與[^）)\n]*各條[）)]", "", text)
    text = re.sub(r"pdftotext|指南正文|Firecrawl", "", text, flags=re.I)
    text = _PROCESS_OPENED.sub("", text)
    text = _PROCESS_REV.sub("", text)
    text = _RELIC_STAFF.sub("", text)
    return re.sub(r"[（(]\s*[）)]", "", text)


def reader_remainder(text: str) -> str:
    """Reader words left on a source line. Empty when only a label or note was left."""
    text = URL_FIND.sub(" ", text)
    text = drop_source_annotations(text)
    text = re.sub(
        r"(?m)^(?:社區|社区|コミュニティ|커뮤니티)?\s*(?:來源|来源|Sources?|出典|출처)"
        r"\s*(?:（[^）\n]{0,16}）|\([^)\n]{0,16}\))?\s*[:：]\s*",
        " ",
        text,
        flags=re.I,
    )
    text = re.sub(r"(?m)^\s*[-*]\s*", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    kept: list[str] = []
    for part in re.split(r"[\n；]+", text):
        part = part.strip()
        core = part.strip(" -—–、，,。．")
        if not core or _LABEL_ONLY.match(core):
            continue
        if not re.search(r"[A-Za-z0-9\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", part):
            continue
        kept.append(part.strip(" -—–"))
    return "；".join(kept)


def has_reader_prose(text: str) -> bool:
    return bool(reader_remainder(text))


def is_bare_url_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.startswith(("|", "#", ">", "```")):
        return False
    body = stripped[2:].strip() if stripped.startswith(("- ", "* ")) else stripped
    if not body.startswith(("http://", "https://")):
        return False
    if not URL_FIND.search(body):
        return False
    return not has_reader_prose(URL_FIND.sub(" ", body))


def is_label_only_url_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.startswith(("|", "#", ">", "```")) or source_line_match(line):
        return False
    body = stripped[2:].strip() if stripped.startswith(("- ", "* ")) else stripped
    if not URL_FIND.search(body):
        return False
    return reader_remainder(body) == ""


def continues_source_block(line: str) -> bool:
    return is_bare_url_line(line) or is_label_only_url_line(line)


def append_marks(line: str, pieces: list[str]) -> str:
    marks = " " + " ".join(pieces)
    stripped = line.rstrip()
    if stripped.lstrip().startswith("|") and stripped.endswith("|"):
        return stripped[:-1].rstrip() + marks + " |"
    return stripped + marks


def is_reader_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.startswith(("#", ">", "```")):
        return False
    if re.fullmatch(r"[-—–]{3,}", stripped):
        return False
    if stripped.startswith("|"):
        return re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?", stripped) is None
    plain = re.sub(r'<a class="cite"[^>]*>\(\d+\)</a>', "", stripped)
    plain = re.sub(r"^[-*]\s+", "", plain)
    return re.search(r"[A-Za-z0-9\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]", plain) is not None


def opened_time(text: str) -> str:
    match = re.search(
        r"(?:打開|打开|opened|開いた|연)\s*(20\d\d-\d\d-\d\d(?:\s+\d{1,2}:\d{2})?(?:\s*上午|\s*下午)?)",
        text,
        re.I,
    )
    if not match:
        return ""
    when = match.group(1).strip()
    if "香港" in text or "HKT" in text or "홍콩" in text:
        if "香港" not in when and "HKT" not in when and "홍콩" not in when:
            when += " 香港時間" if re.search(r"[\u4e00-\u9fff]", text) else " HKT"
    return when


def cite_html(number: int, label: str, cite_id: str) -> str:
    return (
        f'<a class="cite" href="#src-{number}" id="{cite_id}" '
        f'aria-label="{esc(label)}">({number})</a>'
    )


def source_line_match(line: str) -> re.Match[str] | None:
    stripped = line.strip()
    if stripped.startswith(("- ", "* ")):
        stripped = stripped[2:].strip()
    if stripped.startswith(("|", "#", ">", "```")):
        return None
    return SRC_LABEL.match(stripped)


def clean_source_note(block_text: str) -> str:
    rest = URL_FIND.sub(" ", block_text)
    rest = re.sub(
        r"(?m)^.{0,24}?(?:來源|来源|Sources?|出典|출처)\s*(?:（[^）\n]{0,16}）|\([^)\n]{0,16}\))?\s*[:：]\s*",
        " ",
        rest,
        count=1,
        flags=re.I,
    )
    rest = re.sub(r"(?m)^\s*-\s*", " ", rest)
    return re.sub(r"\s+", " ", rest).strip(" -—–:：,，。;；")


def next_cite_id(number: int, cite_counts: dict[int, int]) -> str:
    count = cite_counts.get(number, 0)
    cite_counts[number] = count + 1
    return f"cite-{number}" if count == 0 else f"cite-{number}-{count + 1}"


def new_source_ledger(start: int = 0) -> dict:
    """URLs collected for one page. start is the highest src-N already on the page."""
    return {"sources": [], "by_key": {}, "cite_counts": {}, "next": start}


def ledger_cite(ledger: dict, url: str) -> str:
    cleaned = clean_url(str(url or "").strip())
    if not cleaned.startswith(("http://", "https://")):
        return ""
    key = url_key(cleaned)
    if key not in ledger["by_key"]:
        ledger["next"] += 1
        number = ledger["next"]
        ledger["by_key"][key] = number
        ledger["sources"].append(
            {
                "n": number,
                "url": cleaned,
                "label": host_label(cleaned),
                "when": "",
                "note": "",
            }
        )
        ledger["cite_counts"][number] = 0
    number = ledger["by_key"][key]
    return cite_html(number, host_label(cleaned), next_cite_id(number, ledger["cite_counts"]))


def cite_inline(text: str, ledger: dict) -> str:
    """Escape prose and replace each URL with a cite. Keep punctuation clean_url strips."""
    if not text:
        return ""
    parts: list[str] = []
    last = 0
    for match in URL_FIND.finditer(text):
        raw = match.group(0)
        cleaned = clean_url(raw)
        if cleaned and raw.startswith(cleaned):
            tail = raw[len(cleaned):]
        else:
            cleaned = raw
            tail = ""
        parts.append(esc(text[last:match.start()]))
        cited = ledger_cite(ledger, cleaned)
        parts.append(cited if cited else esc(raw))
        parts.append(esc(tail))
        last = match.end()
    parts.append(esc(text[last:]))
    return "".join(parts)


def source_item_html(source: dict) -> str:
    return (
        f'<li id="src-{source["n"]}">'
        f'<a class="src-back" href="#cite-{source["n"]}" aria-label="{esc(source["label"])}">({source["n"]})</a> '
        f'<span class="src-label">{esc(source["label"])}</span> '
        f'<a class="src-url" href="{esc(source["url"])}" target="_blank" rel="noopener noreferrer">{esc(source["url"])}</a>'
        f"</li>"
    )


def sources_note_html(sources: list[dict], locale: str) -> str:
    ui = SRC_UI[locale]
    items = [source_item_html(source) for source in sources if source.get("url")]
    listing = f'<ol class="src-list">{"".join(items)}</ol>' if items else ""
    return (
        f'<section class="sources-note" aria-labelledby="page-sources">'
        f'<h2 id="page-sources">{esc(ui["heading"])}</h2>'
        f"{listing}"
        f"</section>"
    )


def max_src_number(note: str) -> int:
    nums = [int(item) for item in re.findall(r'id="src-(\d+)"', note or "")]
    return max(nums) if nums else 0


def extend_sources_note(note: str, sources: list[dict], locale: str) -> str:
    fresh = [source for source in sources if source.get("url")]
    if not fresh:
        return note
    if not note:
        return sources_note_html(fresh, locale)
    extra = "".join(source_item_html(source) for source in fresh)
    if "</ol>" in note:
        return note.replace("</ol>", extra + "</ol>", 1)
    listing = f'<ol class="src-list">{extra}</ol>'
    if "</section>" in note:
        return note.replace("</section>", listing + "</section>", 1)
    return note + sources_note_html(fresh, locale)


def article_has_bare_url(text: str) -> bool:
    if "<article" not in text:
        return False
    article = text.split("<article", 1)[-1].split("</article>", 1)[0]
    article = re.sub(r'<section class="sources-note"[\s\S]*?</section>', "", article)
    return re.search(r"https?://", article) is not None


def lift_sources(body: str, locale: str) -> tuple[str, str]:
    """Move source lines out of the prose and into a bottom note."""
    lines = body.splitlines()
    kept: list[str] = []
    sources: list[dict] = []
    by_key: dict[str, int] = {}
    cite_counts: dict[int, int] = {}
    last_numbers: list[int] = []
    pending: list[str] = []
    page_methods: list[str] = []

    def take_pending(line: str) -> str:
        if pending and is_reader_line(line):
            line = append_marks(line, pending)
            pending.clear()
        return line

    def keep_line(line: str) -> None:
        kept.append(take_pending(line))

    def hold_or_attach(pieces: list[str]) -> None:
        if not pieces:
            return
        cursor = len(kept) - 1
        fence = False
        while cursor >= 0:
            raw = kept[cursor]
            stripped = raw.strip()
            if stripped.startswith("```"):
                fence = not fence
                cursor -= 1
                continue
            if fence or stripped == "":
                cursor -= 1
                continue
            if stripped.startswith("#"):
                pending.extend(pieces)
                return
            if is_reader_line(raw):
                kept[cursor] = append_marks(raw, pieces)
                return
            cursor -= 1
        pending.extend(pieces)
    inline_source = re.compile(
        r"^(?P<before>.+?)(?<![A-Za-z])(?P<label>來源|来源|Sources?|出典|출처)"
        r"\s*(?:（[^）\n]{0,16}）|\([^)\n]{0,16}\))?\s*[:：]\s*(?P<rest>\S.*)$",
        re.I,
    )
    index = 0
    while index < len(lines):
        line = lines[index]
        inline = inline_source.match(line.strip()) if not source_line_match(line) else None
        raw_line = line
        verification = re.search(r"(?:核實|核实)\s*(?:來源|来源)\s*[:：]", raw_line) is not None
        if inline and inline.group("before").strip():
            before = inline.group("before").rstrip()
            if not re.fullmatch(r"(?:[-*]\s*)?(?:核實|核实)", before.strip()):
                keep_line(before)
            line = f'{inline.group("label")}：{inline.group("rest")}'
        if not (source_line_match(line) or continues_source_block(line)):
            keep_line(line)
            index += 1
            continue
        block = [line]
        index += 1
        while index < len(lines):
            nxt = lines[index]
            if source_line_match(nxt):
                break
            if nxt.strip() == "":
                look = index + 1
                while look < len(lines) and lines[look].strip() == "":
                    look += 1
                if look < len(lines) and continues_source_block(lines[look]):
                    block.append(nxt)
                    index += 1
                    continue
                break
            if continues_source_block(nxt):
                block.append(nxt)
                index += 1
                continue
            break
        block_text = "\n".join(block)
        urls = line_urls(block_text)
        note = clean_source_note(block_text)
        if not urls and re.search(r"同上|上述", note) and last_numbers:
            hold_or_attach(
                [
                    cite_html(number, sources[number - 1]["label"], next_cite_id(number, cite_counts))
                    for number in last_numbers
                ]
            )
            continue
        if not urls:
            if verification:
                continue
            for item in block:
                label = source_line_match(item)
                if label and not URL_FIND.search(item):
                    rest = reader_remainder(label.group("rest") or "")
                    if rest:
                        keep_line(rest)
                    continue
                keep_line(item)
            continue
        numbers: list[int] = []
        pieces: list[str] = []
        if re.search(r"同上|上述", note):
            for number in last_numbers:
                if number not in numbers:
                    numbers.append(number)
                    pieces.append(cite_html(number, sources[number - 1]["label"], next_cite_id(number, cite_counts)))
        for url in urls:
            key = url_key(url)
            if key in by_key:
                number = by_key[key]
                if note and not sources[number - 1]["note"]:
                    sources[number - 1]["note"] = note
                if not sources[number - 1]["when"]:
                    sources[number - 1]["when"] = opened_time(block_text)
            else:
                number = len(sources) + 1
                by_key[key] = number
                sources.append(
                    {
                        "n": number,
                        "url": url,
                        "label": host_label(url),
                        "when": opened_time(block_text),
                        "note": note,
                    }
                )
                cite_counts[number] = 0
            if number not in numbers:
                numbers.append(number)
                pieces.append(cite_html(number, host_label(url), next_cite_id(number, cite_counts)))
        visible = "" if verification else reader_remainder(block_text)
        if visible:
            keep_line(visible + " " + " ".join(pieces))
        else:
            hold_or_attach(pieces)
        last_numbers = numbers

    def remember(url: str) -> int:
        key = url_key(url)
        if key in by_key:
            return by_key[key]
        number = len(sources) + 1
        by_key[key] = number
        sources.append(
            {
                "n": number,
                "url": clean_url(url),
                "label": host_label(url),
                "when": "",
                "note": "",
            }
        )
        cite_counts[number] = 0
        return number

    def cite_for(url: str) -> str:
        number = remember(url)
        return cite_html(number, host_label(url), next_cite_id(number, cite_counts))

    def sweep(text: str) -> str:
        if not URL_FIND.search(text) and not MD_LINK.search(text):
            return text
        original = text
        text = MD_LINK.sub(lambda match: cite_for(match.group(1)), text)
        text = URL_FIND.sub(lambda match: cite_for(match.group(0)), text)
        if re.search(r"pdftotext|指南正文|Firecrawl|(?:打開|打开)\s*20|修[訂订]\s*20|頁末|页末|頁首\s*HOT KEYS|用來警示|目錄列出同樣關卡順序|Relic Staff", original, re.I):
            text = drop_source_annotations(text)
            text = re.sub(
                r"([：:])\s*(<a class=\"cite\"[^>]*>\(\d+\)</a>)\s*。",
                r" \2。",
                text,
            )
        return text.replace('</a><a class="cite"', '</a> <a class="cite"')

    kept = [sweep(line) for line in kept]
    return "\n".join(kept).strip() + "\n", sources_note_html(sources, locale)


def _attach_cites(kept: list[str], marks: str) -> None:
    cursor = len(kept) - 1
    while cursor >= 0 and kept[cursor].strip() == "":
        cursor -= 1
    if cursor >= 0 and not kept[cursor].lstrip().startswith(("|", "#")):
        kept[cursor] = kept[cursor].rstrip() + marks
        return
    kept.append(marks.strip())


def render_md(text: str, locale: str) -> str:
    prepared = replace_bold(linkify(text.strip()))
    if not prepared:
        return ""
    doc = md_html(prepared)
    doc = doc.replace("<blockquote>", '<blockquote class="callout">')
    doc = rewrite_hrefs(doc, locale)
    doc = externalize(doc)
    doc = retitle_filename_links(doc, locale)
    return wrap_tables(doc)


def strip_h1(body: str) -> str:
    return re.sub(r"^# .+\n+", "", body, count=1)


def split_h2(body: str) -> tuple[str, list[tuple[str, str]]]:
    parts = re.split(r"(?m)^## ", strip_h1(body))
    intro = parts[0]
    sections: list[tuple[str, str]] = []
    for chunk in parts[1:]:
        title, _, rest = chunk.partition("\n")
        sections.append((title.strip(), rest))
    return intro, sections


def has_official_word(title: str) -> bool:
    if re.search(r"\bofficial", title, re.I):
        return True
    if re.search(r"(?<!第)官方", title):
        return True
    if re.search(r"(?<!非)公式", title):
        return True
    if re.search(r"(?<!비)공식", title):
        return True
    return False


def has_third_word(title: str) -> bool:
    low = title.lower()
    if "third-party" in low or "third party" in low:
        return True
    return any(word in title for word in ("第三方", "第三者", "제3자"))


def has_un_word(title: str) -> bool:
    low = title.lower()
    if "unconfirmed" in low or "not yet" in low:
        return True
    return any(word in title for word in ("尚未", "未確認", "미확인"))


def is_official_multiplayer_blog(title: str) -> bool:
    """Deep Silver's multiplayer blog is not the Reddit Discord AMA transcription."""
    if re.search(r"^Official multiplayer(?: AMA)?(?: blog)?$", title, re.I):
        return True
    if "公式サイトのマルチプレイ AMA" in title or "공식 멀티플레이 AMA" in title:
        return True
    return title.startswith("官方多人 AMA")


def section_kind(title: str) -> str:
    if re.search(r"新手|初心|초보|beginner|for new players|入門|入门", title, re.I):
        return "beginner"
    if re.search(r"進階|进阶|advanced|hardcore|上級|深入|고급|하드코어", title, re.I):
        return "advanced"
    # The Discord-transcription badge is only for a heading that says AMA.
    # 開發者專訪 / 開発者インタビュー / 개발자 인터뷰 are media interviews, not that transcription.
    # Official multiplayer blog headings that contain AMA stay official.
    if not is_official_multiplayer_blog(title) and "AMA" in title:
        return "ama"
    has_un = has_un_word(title)
    has_third = has_third_word(title)
    has_off = has_official_word(title)
    if sum((has_off, has_third, has_un)) >= 2:
        return "mixed"
    if has_un:
        return "unconfirmed"
    if has_third:
        return "third"
    if has_off:
        return "official"
    return "plain"


def slug_anchor(title: str, used: set[str]) -> str:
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


def render_article(body: str, locale: str) -> tuple[str, list[tuple[str, str]]]:
    intro, sections = split_h2(body)
    used: set[str] = set()
    seen = {"beginner": False, "advanced": False}
    h2s: list[tuple[str, str]] = []
    chunks: list[str] = []
    if intro.strip():
        chunks.append(render_md(intro, locale))
    for title, rest in sections:
        kind = section_kind(title)
        hid = slug_anchor(title, used)
        if kind in ("beginner", "advanced") and not seen[kind]:
            hid = kind
            seen[kind] = True
            used.add(kind)
        h2s.append((hid, title))
        if kind == "ama":
            kicker = f'<p class="kicker">{badge_span(AMA_LABEL[locale], "ama")}</p>'
        elif kind == "mixed":
            chips = []
            if has_official_word(title):
                chips.append(badge_span(KICK["official"][locale], "official"))
            if has_third_word(title):
                chips.append(badge_span(KICK["third"][locale], "third"))
            if has_un_word(title):
                chips.append(badge_span(KICK["unconfirmed"][locale], "unconfirmed"))
            kicker = f'<p class="kicker">{"".join(chips)}</p>' if chips else ""
        elif kind in KICK:
            kicker = f'<p class="kicker">{esc(KICK[kind][locale])}</p>'
        else:
            kicker = ""
        inner = render_md(rest, locale) if rest.strip() else ""
        chunks.append(
            f'<section class="block block-{kind}" id="{hid}">'
            f"{kicker}<h2 id=\"{hid}-title\">{esc(title)}</h2>{inner}</section>"
        )
    return "".join(chunks), h2s


def plain_text(doc: str) -> str:
    text = re.sub(r"<[^>]+>", " ", doc)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def first_h1(text: str) -> str:
    match = re.search(r"^# (.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def parse_front(text: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            raw = text[3:end]
            body = text[end + 4 :]
            for line in raw.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip()
    return meta, body.lstrip("\n")


def chart_row(steps: list[str], arrows: bool = True) -> str:
    items = []
    for index, step in enumerate(steps):
        arrow = '<span class="chart-arrow" aria-hidden="true"></span>' if arrows and index < len(steps) - 1 else ""
        items.append(f'<li><span class="chart-box">{step}</span>{arrow}</li>')
    kind = "chart" if arrows else "chart chart-choices"
    return f'<ol class="{kind}">{"".join(items)}</ol>'


def flow_block(title: str, steps: list[str], caption: str) -> str:
    note = f'<p class="flow-note">{caption}</p>' if caption else ""
    return f'<div class="flow-wrap"><p class="flow-title">{esc(title)}</p>{chart_row(steps)}{note}</div>'


def reading_flow(rendered: str, locale: str) -> str:
    match = re.search(r"<ol>(.*?)</ol>", rendered, re.S)
    if not match:
        return ""
    steps = []
    for item in re.findall(r"<li>(.*?)</li>", match.group(1), re.S):
        label = html.unescape(re.sub(r"<[^>]+>", "", item))
        label = re.split(r"\s+[—–]\s+", label, maxsplit=1)[0].strip()
        if label:
            steps.append(esc(label))
    titles = {
        "zh-Hant": "閱讀順序",
        "zh-Hans": "阅读顺序",
        "en": "Reading order",
        "ja": "読む順",
        "ko": "읽는 순서",
    }
    return flow_block(titles[locale], steps, "")


def claim_flow(locale: str) -> str:
    labels = {
        "zh-Hant": ("如何讀一條主張", "官方", "第三方", "尚未確認", "待研究", "待核實", "待整理", "待研究、待核實、待整理標出這條主張還差哪一步。"),
        "zh-Hans": ("如何读一条主张", "官方", "第三方", "尚未确认", "待研究", "待核实", "待整理", "待研究、待核实、待整理标出这条主张还差哪一步。"),
        "en": ("How to read a claim", "Official", "Third-party", "Unconfirmed", "To research", "To verify", "To file", "To research, to verify, and to file show which step a claim still needs."),
        "ja": ("主張の読み方", "公式", "第三者", "未確認", "調査待ち", "照合待ち", "整理待ち", "調査待ち、照合待ち、整理待ちは、その主張がまだどの段階かを示します。"),
        "ko": ("주장을 읽는 법", "공식", "제3자", "미확인", "조사 대기", "확인 대기", "정리 대기", "조사 대기, 확인 대기, 정리 대기는 그 주장이 아직 어느 단계인지를 나타냅니다."),
    }
    title, official, third, unconfirmed, research, verify, organize, note = labels[locale]
    roots = {
        "zh-Hant": "一條主張",
        "zh-Hans": "一条主张",
        "en": "A claim",
        "ja": "一つの主張",
        "ko": "하나의 주장",
    }[locale]
    arrow = '<span class="chart-arrow" aria-hidden="true"></span>'

    def branch_row(name: str) -> str:
        return f'<div class="class-row">{arrow}<span class="chart-box">{esc(name)}</span></div>'

    statuses = "".join(branch_row(name) for name in (research, verify, organize))
    branches = (
        f'<div class="class-branch">{branch_row(official)}</div>'
        f'<div class="class-branch">{branch_row(third)}</div>'
        f'<div class="class-branch">{branch_row(unconfirmed)}<div class="class-split">{statuses}</div></div>'
    )
    return (
        f'<div class="flow-wrap class-flow"><p class="flow-title">{esc(title)}</p>'
        f'<div class="class-tree"><div class="class-row"><span class="chart-box">{esc(roots)}</span></div>'
        f'<div class="class-branches">{branches}</div></div>'
        f'<p class="flow-note">{esc(note)}</p></div>'
    )


def resource_flow(locale: str) -> str:
    steps = {
        "zh-Hant": ("佔領", "控制", "升級資源點"),
        "zh-Hans": ("占领", "控制", "升级资源点"),
        "en": ("Capture", "Control", "Upgrade resource points"),
        "ja": ("確保", "支配", "強化"),
        "ko": ("점령", "장악", "강화"),
    }
    notes = {
        "zh-Hant": "官方核心資源循環：佔領 → 控制 → 升級資源點（非固定開局順序）。",
        "zh-Hans": "官方核心资源循环：占领 → 控制 → 升级资源点（非固定开局顺序）。",
        "en": "Official resource loop: capture, control, then upgrade resource points. Not a fixed opening order.",
        "ja": "公式の資源循環：確保 → 支配 → 強化（決まった序盤順ではありません）。",
        "ko": "공식 자원 순환: 점령 → 장악 → 강화. 고정된 오프닝 순서가 아닙니다.",
    }
    titles = {
        "zh-Hant": "資源點",
        "zh-Hans": "资源点",
        "en": "Resource points",
        "ja": "資源ポイント",
        "ko": "자원 지점",
    }
    return flow_block(titles[locale], [esc(step) for step in steps[locale]], esc(notes[locale]))


def campaign_flow(locale: str) -> str:
    steps = ["Astra Militarum", "Orks", "Adeptus Mechanicus", "Necrons", "Space Marines"]
    notes = {
        "zh-Hant": "PC Games 報道的開發者推薦戰役順序（可自由選擇路線，序章為 2 關教學）。",
        "zh-Hans": "PC Games 报道的开发者推荐战役顺序（可自由选择路线，序章为 2 关教学）。",
        "en": "The developer-suggested campaign order reported by PC Games. Any route is fine; the prologue is a two-mission tutorial.",
        "ja": "PC Games が伝えた開発者推奨のキャンペーン順（ルートは自由。序章は2関のチュートリアル）。",
        "ko": "PC Games가 전한 개발자 권장 캠페인 순서（루트는 자유, 프롤로그는 2개 튜토리얼 임무）.",
    }
    titles = {
        "zh-Hant": "第三方建議順序",
        "zh-Hans": "第三方建议顺序",
        "en": "Third-party suggested order",
        "ja": "第三者の推奨順",
        "ko": "제3자 권장 순서",
    }
    return flow_block(titles[locale], [esc(step) for step in steps], esc(notes[locale]))


def series_flow() -> str:
    rows = [
        ["Dawn of War（2004）", "Winter Assault", "Dark Crusade", "Soulstorm"],
        ["Dawn of War II", "Chaos Rising", "Retribution"],
        ["Dawn of War III"],
    ]
    blocks = "".join(chart_row([esc(name) for name in row]) for row in rows)
    return (
        '<div class="flow-wrap"><p class="flow-title">系列順序</p>'
        f"{blocks}"
        f'<p class="flow-note">{esc("系列主要作品發售順序（不含決定版與 Dawn of War IV）。")}</p></div>'
    )


def load_dow4() -> tuple[dict, dict]:
    pages: dict[str, dict] = {loc: {} for loc in LOCALES}
    index_bits: dict[str, dict] = {}
    for locale in LOCALES:
        folder = CONTENT / "dow4" / "pages" / locale
        slugs = sorted(p.stem for p in folder.glob("*.md"))
        for slug in slugs:
            meta, body = parse_front((folder / f"{slug}.md").read_text(encoding="utf-8"))
            body, sources_note = lift_sources(body, locale)
            title = meta.get("title") or first_h1(body) or slug
            if slug == "index":
                intro, sections = split_h2(body)
                index_bits[locale] = {
                    "title": title,
                    "updated": meta.get("updated", ""),
                    "intro": render_md(intro, locale),
                    "start_title": sections[0][0] if sections else "",
                    "start_html": render_md(sections[0][1], locale) if sections else "",
                    "list_html": render_md(sections[1][1], locale) if len(sections) > 1 else "",
                    "sources_html": render_md(sections[2][1], locale) if len(sections) > 2 else "",
                    "sources_note": sources_note,
                }
                pages[locale][slug] = {
                    "title": title,
                    "updated": meta.get("updated", ""),
                    "html": "",
                    "h2s": [],
                    "plain": plain_text(index_bits[locale]["intro"] + index_bits[locale]["start_html"]),
                }
                continue
            article, h2s = render_article(body, locale)
            if slug == "badge-legend":
                article = claim_flow(locale) + article
            elif slug == "gameplay-basics":
                article = resource_flow(locale) + article
            elif slug == "campaign":
                article = campaign_flow(locale) + article
            if slug in STORY_SLUGS:
                ui = UI[locale]
                article = (
                    f'<details class="ending-hold"><summary>{esc(ui["ending_summary"])}</summary>'
                    f'<p>{esc(ui["ending_body"])}</p></details>'
                    + article
                )
            pages[locale][slug] = {
                "title": title,
                "updated": meta.get("updated", ""),
                "html": article,
                "h2s": h2s,
                "plain": plain_text(article),
                "sources_note": sources_note,
            }
    return pages, index_bits


def load_archive() -> dict[str, dict]:
    found: dict[str, dict] = {}
    for slug, filename, spoil in ARCHIVE:
        text = (CONTENT / "archive" / filename).read_text(encoding="utf-8")
        text, sources_note = lift_sources(text, "zh-Hant")
        title = first_h1(text) or slug
        article, h2s = render_article(text, "zh-Hant")
        ui = UI["zh-Hant"]
        banners = f'<p class="callout">{esc(ui["archive_banner"])}</p>'
        if slug == "series-modes":
            banners += series_flow()
        if spoil:
            article = (
                f'<details class="spoiler-gate"><summary>{esc(ui["spoiler_summary"])}</summary>'
                f'<div class="prose">{article}</div>{sources_note}</details>'
            )
            sources_note = ""
        article = banners + article
        found[slug] = {
            "title": title,
            "html": article,
            "h2s": h2s,
            "plain": plain_text(article),
            "spoil": spoil,
            "sources_note": sources_note,
        }
    return found


def group_for(slug: str) -> str:
    for gid, slugs in GROUP_SLUGS.items():
        if slug in slugs:
            return gid
    if slug in ("overview", "release-editions", "system-reqs", "index"):
        return "start"
    return "reference"


def is_open(gid: str, current: str, kind: str) -> bool:
    if gid == "start":
        return kind == "home" or current in ("index", "overview", "release-editions", "system-reqs")
    if kind == "home":
        return False
    if kind == "archive" and gid == "archive":
        return True
    if kind == "archive-index" and gid == "archive":
        return True
    if gid == "reference" and current in REF:
        return True
    if current in GROUP_SLUGS.get(gid, []):
        return True
    return False


def sublink_block(locale: str, slug: str, pages: dict) -> str:
    if slug not in SUBLINKS:
        return ""
    h2s = pages[locale][slug]["h2s"]
    if not h2s:
        return ""
    url = page_url(locale, slug)
    items = "".join(f'<li><a href="{url}#{hid}">{esc(text)}</a></li>' for hid, text in h2s)
    return f'<ul class="sublinks">{items}</ul>'


def page_anchor(locale: str, slug: str, current: str, pages: dict) -> str:
    title = pages[locale][slug]["title"]
    url = page_url(locale, slug)
    current_attr = ' aria-current="page"' if slug == current else ""
    klass = ' class="is-here"' if slug == current else ""
    subs = sublink_block(locale, slug, pages) if slug == current else ""
    return f'<a href="{url}"{current_attr}{klass}>{esc(title)}</a>' + subs


def archive_items(locale: str, current: str, archive: dict, ui: dict) -> str:
    rows = []
    hub = archive_url("")
    here = ' aria-current="page"' if current == "archive" else ""
    rows.append(f'<li><a href="{hub}"{here}>{esc(ui["groups"]["archive"])}</a></li>')
    for slug, _filename, _spoil in ARCHIVE:
        url = archive_url(slug)
        cur = ' aria-current="page"' if current == slug else ""
        tag = ""
        if locale != "zh-Hant":
            tag = f' <span class="lang-tag">{esc(ui["zh_tag"])}</span>'
        rows.append(f'<li><a href="{url}"{cur}>{esc(archive[slug]["title"])}</a>{tag}</li>')
    return f'<ul class="menu-list">{"".join(rows)}</ul>'


ICON_PATHS = {
    "start": '<circle cx="8" cy="8" r="5.2"/>',
    "play": '<path d="M3 13 L8 3 L13 13"/><path d="M8 6 V13"/>',
    "story": '<path d="M4 3 V13"/><path d="M12 3 V13"/>',
    "factions": '<path d="M4 13 V7"/><path d="M8 13 V3"/><path d="M12 13 V8"/>',
    "modes": '<path d="M4 13 V3"/><path d="M4 4 H11 L9 6.5 L11 9 H4"/>',
    "archive": '<path d="M3 5 H13 V13 H3 Z"/><path d="M3 8 H13"/>',
    "reference": '<path d="M5 2.5 H11 V13.5 L8 11 L5 13.5 Z"/>',
    "site": '<path d="M3 3 H13 V13 H3 Z"/><path d="M3 6 H13"/>',
}
UPDATE_ORDER = ["play", "story", "factions", "modes", "archive", "reference", "site"]


def icon(name: str) -> str:
    path = ICON_PATHS.get(name, ICON_PATHS["site"])
    return (
        f'<svg class="ico" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
        f"{path}</svg>"
    )


def load_updates() -> list[dict]:
    path = CONTENT / "updates.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise SystemExit("content/updates.json must be an object with an entries list")
    return data["entries"]


def format_hk(at: str, locale: str, precision: str = "minute") -> str:
    date, _, rest = at.partition("T")
    if precision == "date":
        return f"{date} {UI[locale]['hk_time']}"
    clock = rest[:5]
    return f"{date} {clock} {UI[locale]['hk_time']}"


def source_host_label(url: str) -> str:
    host = url.lower()
    if "deepsilver.com" in host:
        return "Deep Silver"
    if "steampowered.com" in host or "steamcommunity.com" in host:
        return "Steam"
    if "plaion.com" in host:
        return "PLAION"
    return "Source"


def update_target(entry: dict, locale: str, pages: dict, archive: dict, ui: dict) -> tuple[str, str]:
    """Return (href, title). href may be empty for a site-chrome note."""
    kind = entry.get("kind") or "dow4"
    slug = entry.get("slug") or ""
    if kind == "archive" and slug:
        title = archive[slug]["title"]
        return archive_url(slug), title
    if slug:
        return page_url(locale, slug), pages[locale][slug]["title"]
    return "", ""


def render_updates(locale: str, pages: dict, archive: dict) -> str:
    ui = UI[locale]
    entries = load_updates()
    grouped: dict[str, list[dict]] = {key: [] for key in UPDATE_ORDER}
    for entry in entries:
        category = entry.get("category")
        if category not in grouped:
            raise SystemExit(f"Unknown update category: {category}")
        grouped[category].append(entry)
    for key in grouped:
        grouped[key].sort(key=lambda item: item.get("at", ""), reverse=True)
    blocks = []
    for key in UPDATE_ORDER:
        rows = grouped[key]
        if not rows:
            continue
        buckets: list[tuple[str, list[dict]]] = []
        for entry in rows:
            if not buckets or buckets[-1][0] != entry.get("at", ""):
                buckets.append((entry.get("at", ""), []))
            buckets[-1][1].append(entry)
        chunks = []
        for at, group in buckets:
            all_first = bool(group) and all(
                item.get("note_key") == "first" and not item.get("note") for item in group
            )
            items = []
            for entry in group:
                href, title = update_target(entry, locale, pages, archive, ui)
                tag = ""
                if entry.get("kind") == "archive" and locale != "zh-Hant":
                    tag = f' <span class="lang-tag">{esc(ui["zh_tag"])}</span>'
                if href and title:
                    page_html = f'<a href="{href}">{esc(title)}</a>{tag}'
                else:
                    page_html = ""
                where_html = ""
                scope = entry.get("scope") or "page"
                if scope == "section" and entry.get("section_id") and page_html:
                    section = entry.get("section") or {}
                    if isinstance(section, dict):
                        section_label = section.get(locale) or section.get(DEFAULT) or ""
                    else:
                        section_label = str(section)
                    where = esc(section_label)
                    if href:
                        where = f'<a href="{href}#{esc(entry["section_id"])}">{where}</a>'
                    where_html = f'<span class="update-where">{esc(ui["where"])}: {where}</span>'
                note = ""
                if isinstance(entry.get("note"), dict):
                    note = esc(entry["note"].get(locale) or entry["note"].get(DEFAULT) or "")
                elif isinstance(entry.get("note"), str):
                    note = esc(entry["note"])
                elif entry.get("note_key") == "first" and not all_first:
                    note = esc(ui["first_publish"])
                note_html = f'<span class="update-note">{note}</span>' if note else ""
                page_bit = f'<span class="update-page">{page_html}</span>' if page_html else ""
                items.append(
                    "<li>"
                    f'<span class="update-body">{page_bit}'
                    f"{where_html}"
                    f"{note_html}</span>"
                    "</li>"
                )
            when_note = f' <span class="update-note">{esc(ui["first_publish"])}</span>' if all_first else ""
            chunks.append(
                f'<h4 class="update-when"><time datetime="{esc(at)}">{esc(format_hk(at, locale))}</time>{when_note}</h4>'
                f'<ul class="update-list">{"".join(items)}</ul>'
            )
        blocks.append(
            f'<section class="update-group">'
            f'<h3>{icon(key)}<span>{esc(ui["groups"][key])}</span></h3>'
            + "".join(chunks)
            + "</section>"
        )
    return (
        f'<details class="updates-fold">'
        f'<summary id="recent-updates">{esc(ui["updates_title"])}</summary>'
        f'<div class="updates-body">{"".join(blocks)}</div>'
        f"</details>"
    )


INBOX_UI = {
    "zh-Hant": {
        "title": "待研究、待核實與待整理",
        "lead": "尚未確認的主張先列在這裡，方便之後核對。",
        "empty": "還沒有項目。",
        "buckets": {
            "research": ("待研究", "inbox-research", "有線索，還沒開始查。"),
            "verify": ("待核實", "inbox-verify", "已有來源，還待官方或另一個獨立來源確認。"),
            "organize": ("待整理", "inbox-organize", "材料用得上，還沒寫進對應章節。"),
        },
    },
    "zh-Hans": {
        "title": "待研究、待核实与待整理",
        "lead": "尚未确认的主张先列在这里，方便之后核对。",
        "empty": "还没有项目。",
        "buckets": {
            "research": ("待研究", "inbox-research", "有线索，还没开始查。"),
            "verify": ("待核实", "inbox-verify", "已有来源，还待官方或另一个独立来源确认。"),
            "organize": ("待整理", "inbox-organize", "材料用得上，还没写进对应章节。"),
        },
    },
    "en": {
        "title": "To research, to verify, and to file",
        "lead": "Unconfirmed claims, listed here until they can be checked.",
        "empty": "Nothing here yet.",
        "buckets": {
            "research": ("To research", "inbox-research", "A lead exists; not looked into yet."),
            "verify": ("To verify", "inbox-verify", "Has a source, and still needs an official source or a second independent one."),
            "organize": ("To file", "inbox-organize", "Useful material, not yet written into the right section."),
        },
    },
    "ja": {
        "title": "調査待ち、照合待ち、整理待ち",
        "lead": "未確認の主張を、あとで照合できるようまとめています。",
        "empty": "まだ項目はありません。",
        "buckets": {
            "research": ("調査待ち", "inbox-research", "手がかりはあるが、まだ調べていない。"),
            "verify": ("照合待ち", "inbox-verify", "出典はあるが、公式か別の独立出典がまだない。"),
            "organize": ("整理待ち", "inbox-organize", "役立つ材料だが、対応する節にまだ書いていない。"),
        },
    },
    "ko": {
        "title": "조사 대기, 확인 대기, 정리 대기",
        "lead": "아직 확인되지 않은 주장을, 나중에 대조할 수 있게 모아 둡니다.",
        "empty": "아직 항목이 없습니다.",
        "buckets": {
            "research": ("조사 대기", "inbox-research", "단서는 있으나 아직 조사하지 않았습니다."),
            "verify": ("확인 대기", "inbox-verify", "출처는 있으나, 공식이나 다른 독립 출처가 아직 없습니다."),
            "organize": ("정리 대기", "inbox-organize", "쓸모 있는 자료지만, 해당 절에 아직 쓰지 않았습니다."),
        },
    },
}


def render_inbox(locale: str, sources_note: str = "", data: dict | None = None) -> tuple[str, str]:
    """Inbox HTML plus the page sources note, with pending URLs lifted into that note.

    data overrides content/pending.json so self_check can pass an in-memory list.
    """
    ui = INBOX_UI[locale]
    payload = data if data is not None else json.loads((CONTENT / "pending.json").read_text(encoding="utf-8"))
    items = payload.get("items") or []
    if not isinstance(items, list):
        raise SystemExit("content/pending.json items must be a list")
    def field(value: object) -> tuple[str, bool]:
        if isinstance(value, dict):
            own = value.get(locale)
            if own:
                return str(own), False
            fallback = value.get(DEFAULT) or value.get("zh-Hant") or ""
            return str(fallback), bool(fallback) and locale != "zh-Hant"
        return str(value or ""), False

    ledger = new_source_ledger(max_src_number(sources_note))

    def shown(value: object) -> str:
        text, borrowed = field(value)
        if not text:
            return ""
        mark = f' <span class="lang-tag">{esc(UI[locale]["zh_tag"])}</span>' if borrowed else ""
        return cite_inline(text, ledger) + mark

    grouped = {key: [] for key in ("research", "verify", "organize")}
    for item in items:
        bucket = item.get("bucket")
        if bucket not in grouped:
            raise SystemExit(f"Unknown pending bucket: {bucket}")
        if not item.get("urls") or not item.get("claim") or not item.get("at"):
            raise SystemExit("Each pending item needs at, claim, and urls")
        grouped[bucket].append(item)
    blocks = []
    for key, (label, kind, blurb) in ui["buckets"].items():
        rows = sorted(grouped[key], key=lambda row: row.get("at", ""), reverse=True)
        if rows:
            lis = []
            for row in rows:
                claim_html = shown(row.get("claim"))
                author = f'<span>{shown(row.get("author"))}</span> ' if row.get("author") else ""
                cites = " ".join(filter(None, (ledger_cite(ledger, str(url)) for url in row["urls"])))
                if cites:
                    cites += " "
                why_html = shown(row.get("why"))
                lis.append(
                    "<li>"
                    f'<time datetime="{esc(row["at"])}">{esc(format_hk(row["at"], locale))}</time> '
                    f"<span>{claim_html}</span> "
                    f"{author}{cites}"
                    f"<span>{why_html}</span>"
                    "</li>"
                )
            body = f'<ul class="inbox-list">{"".join(lis)}</ul>'
        else:
            body = f'<p class="inbox-empty">{esc(ui["empty"])}</p>'
        blocks.append(
            f'<section id="inbox-{key}">'
            f'<h3>{badge_span(label, kind)}<span>{esc(label)}</span></h3>'
            f'<p>{esc(blurb)}</p>{body}</section>'
        )
    html_body = (
        f'<section class="inbox" id="inbox" aria-labelledby="inbox-title">'
        f'<h2 id="inbox-title">{esc(ui["title"])}</h2>'
        f'<p>{esc(ui["lead"])}</p>'
        + "".join(blocks)
        + "</section>"
    )
    return html_body, extend_sources_note(sources_note, ledger["sources"], locale)


PAINTER_UI = {
    "zh-Hant": {
        "featured_id": "featured-schemes",
        "featured_h2": "實測配色方案與部位對照（非官方範例）",
        "featured_note": (
            "以下 3 套太空死靈配色為玩家於免費塗裝展示版實測整理（非官方設定）。"
            "注意：基本塗裝面板會隨母方案而異，例如薩雷赫提供 10 個色格（不含護甲 2），"
            "諾沃赫則提供 11 個色格（含護甲 2）。基本面板提供 50 格預設色盤，而調色盤／進階介面亦支援色輪、HSB 及 Hex 色碼參考。"
        ),
        "community_id": "community-codes",
        "community_h2": "社群分享代碼庫（非官方第三方整理）",
        "community_note": (
            "於免費塗裝展示版或正式版選擇派系後，點擊右下角輸入分享代碼（Share Code）即可直接套用以下社群配色。"
            "下列代碼均整理自公開社群網站與論壇，非官方內建預設。"
        ),
        "badge_test": "玩家實測（非官方）",
        "badge_third": "第三方",
        "parent": "母方案",
        "code": "分享代碼",
        "no_code": "尚未產生分享代碼（依下方色票手動選色）",
        "copy": "複製",
        "copied": "已複製",
        "metallic": "金屬感",
        "smoothness": "平滑度",
        "emission": "自發光",
        "slots_btn": "展開部位色票與 Hex 參考（點擊複製色碼）",
        "alt_label": "備選",
        "all": "全部",
        "search": "搜尋戰團、配色名稱或代碼（例如 x-iIN8、Orks）",
        "count": "顯示 {shown} / {total} 組",
        "empty": "沒有符合篩選條件的分享代碼。",
        "close": "關閉",
        "cats": {"canon": "正統戰團／王朝", "heresy": "30K／叛變風格", "custom": "原創設計", "parody": "趣味惡搞"},
    },
    "zh-Hans": {
        "featured_id": "featured-schemes",
        "featured_h2": "实测配色方案与部位对照（非官方示例）",
        "featured_note": (
            "以下 3 套太空死灵配色为玩家在免费涂装展示版实测整理（非官方设定）。"
            "注意：基本涂装面板会随母方案而变化，例如萨雷赫提供 10 个色格（不含护甲 2），"
            "诺沃赫则提供 11 个色格（含护甲 2）。基本面板提供 50 格预设色盘，调色盘／进阶界面也支持色轮、HSB 及 Hex 色码参考。"
        ),
        "community_id": "community-codes",
        "community_h2": "社区分享代码库（非官方第三方整理）",
        "community_note": (
            "在免费涂装展示版或正式版选择阵营后，点击右下角输入分享代码（Share Code）即可直接套用以下社区配色。"
            "下列代码均整理自公开社区网站与论坛，非官方内置预设。"
        ),
        "badge_test": "玩家实测（非官方）",
        "badge_third": "第三方",
        "parent": "母方案",
        "code": "分享代码",
        "no_code": "尚未生成分享代码（可依下方色票手动选色）",
        "copy": "复制",
        "copied": "已复制",
        "metallic": "金属感",
        "smoothness": "平滑度",
        "emission": "自发光",
        "slots_btn": "展开部位色票与 Hex 参考（点击复制色码）",
        "alt_label": "备选",
        "all": "全部",
        "search": "搜索战团、配色名称或代码（例如 x-iIN8、Orks）",
        "count": "显示 {shown} / {total} 组",
        "empty": "没有符合筛选条件的分享代码。",
        "close": "关闭",
        "cats": {"canon": "正统战团／王朝", "heresy": "30K／叛变风格", "custom": "原创设计", "parody": "趣味恶搞"},
    },
    "en": {
        "featured_id": "featured-schemes",
        "featured_h2": "Test colour schemes and zone breakdown (unofficial)",
        "featured_note": (
            "These three Necron test schemes were built in the free Painter Demo (unofficial examples). "
            "Note that Basic Painter slot counts depend on the parent scheme: Szarekhan exposes 10 slots "
            "(without Armour 2), while Novokh exposes 11 slots (including Armour 2). Basic mode starts from "
            "a 50-swatch grid, and the colour picker also accepts HSB and Hex values."
        ),
        "community_id": "community-codes",
        "community_h2": "Community share code directory (third-party)",
        "community_note": (
            "Pick a faction in the Painter Demo or full game and redeem any code below to load the scheme. "
            "All codes here are player-shared examples from community databases and forums, not official presets."
        ),
        "badge_test": "Player test (unofficial)",
        "badge_third": "Third-party",
        "parent": "Parent",
        "code": "Share code",
        "no_code": "No code generated yet (apply colours from the swatch list below)",
        "copy": "Copy",
        "copied": "Copied",
        "metallic": "Metallic",
        "smoothness": "Smoothness",
        "emission": "Emission",
        "slots_btn": "Show zone swatches & Hex targets (click to copy)",
        "alt_label": "Alt",
        "all": "All",
        "search": "Filter by chapter, scheme name, or code (e.g. x-iIN8, Orks)",
        "count": "Showing {shown} / {total} schemes",
        "empty": "No share codes match the current filter.",
        "close": "Close",
        "cats": {"canon": "Canon", "heresy": "30K / Fallen", "custom": "Custom", "parody": "Parody"},
    },
    "ja": {
        "featured_id": "featured-schemes",
        "featured_h2": "実機テスト配色と部位ガイド（非公式サンプル）",
        "featured_note": (
            "以下のネクロン配色 3 例は無料体験版で作成した非公式テスト例です。"
            "基本ペインターの色枠数は母案により異なり、Szarekhan は 10 枠（装甲 2 なし）、"
            "Novokh は 11 枠（装甲 2 あり）を表示します。50 色の標準パレットに加え、カラーピッカーで HSB・Hex 指定も参考になります。"
        ),
        "community_id": "community-codes",
        "community_h2": "コミュニティ共有コード集（第三者まとめ）",
        "community_note": (
            "体験版または製品版で勢力を選んだ後、右下のコード入力からそのまま読み込めます。"
            "各コードは海外コミュニティサイトやフォーラムで共有された非公式プリセットです。"
        ),
        "badge_test": "実機テスト（非公式）",
        "badge_third": "第三者",
        "parent": "母案",
        "code": "共有コード",
        "no_code": "共有コード未発行（下のカラー目標を参照）",
        "copy": "コピー",
        "copied": "コピー済",
        "metallic": "金属感",
        "smoothness": "滑らかさ",
        "emission": "発光",
        "slots_btn": "部位スウォッチと Hex 目標を表示（クリックでコピー）",
        "alt_label": "別案",
        "all": "すべて",
        "search": "戦団・配色名・コードで検索（例：x-iIN8、Orks）",
        "count": "{shown} / {total} 件を表示",
        "empty": "条件に一致する共有コードはありません。",
        "close": "閉じる",
        "cats": {"canon": "正統・王朝", "heresy": "30K・反逆系", "custom": "オリジナル", "parody": "ネタ配色"},
    },
    "ko": {
        "featured_id": "featured-schemes",
        "featured_h2": "실기 테스트 배색 및 부위 가이드 (비공식 예시)",
        "featured_note": (
            "아래 네크론 배색 3종은 무료 체험판에서 테스트한 비공식 예시입니다. "
            "기본 페인터 슬롯 수는 기준 프리셋에 따라 다르며, Szarekhan은 10칸(장갑 2 없음), "
            "Novokh는 11칸(장갑 2 포함)을 표시합니다. 50색 기본 팔레트 외에 색상 선택기에서 HSB 및 Hex 참고값을 활용할 수 있습니다."
        ),
        "community_id": "community-codes",
        "community_h2": "커뮤니티 공유 코드 모음 (제3자 정리)",
        "community_note": (
            "무료 페인터 체험판이나 정식판에서 진영을 고른 뒤 공유 코드를 입력하면 바로 불러올 수 있습니다. "
            "아래 코드는 공개 커뮤니티와 포럼에서 공유된 비공식 프리셋입니다."
        ),
        "badge_test": "유저 실측(비공식)",
        "badge_third": "제3자",
        "parent": "기준 프리셋",
        "code": "공유 코드",
        "no_code": "공유 코드 미발급(아래 색상 표 참조)",
        "copy": "복사",
        "copied": "복사됨",
        "metallic": "금속성",
        "smoothness": "매끄러움",
        "emission": "자체 발광",
        "slots_btn": "부위별 색상 표 및 Hex 보기(클릭하여 복사)",
        "alt_label": "대안",
        "all": "전체",
        "search": "챕터, 배색 이름 또는 코드 검색(예: x-iIN8, Orks)",
        "count": "{shown} / {total}개 표시",
        "empty": "조건에 맞는 공유 코드가 없습니다.",
        "close": "닫기",
        "cats": {"canon": "정통 챕터/왕조", "heresy": "30K/반역풍", "custom": "자작", "parody": "패러디"},
    },
}


def load_painter_schemes() -> dict:
    path = CONTENT / "painter-schemes.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("featured"), list) or not isinstance(data.get("community"), list):
        raise SystemExit("content/painter-schemes.json must contain featured and community lists")
    return data


def render_painter_gallery(locale: str, sources_note: str = "") -> tuple[str, str, list[tuple[str, str]], str]:
    ui = PAINTER_UI[locale]
    data = load_painter_schemes()
    ledger = new_source_ledger(max_src_number(sources_note))

    def loc(val: object) -> str:
        if isinstance(val, dict):
            return str(val.get(locale) or val.get(DEFAULT) or val.get("en") or "")
        return str(val or "")

    featured_cards = []
    plain_parts = [ui["featured_h2"], ui["featured_note"], ui["community_h2"], ui["community_note"]]
    for item in data["featured"]:
        title = loc(item.get("title"))
        summary = loc(item.get("summary"))
        mat_note = loc(item.get("material_note"))
        parent = loc(item.get("parent_scheme"))
        code = str(item.get("code") or "").strip()
        plain_parts.extend([title, summary, mat_note, parent, code])

        if code:
            code_html = (
                f'<button type="button" class="code-copy-btn" '
                f'data-copy-text="{esc(code)}" data-copied-label="{esc(ui["copied"])}">'
                f'<span>{esc(ui["code"])}: <strong>{esc(code)}</strong></span> '
                f'<span data-copy-label>{esc(ui["copy"])}</span></button>'
            )
        else:
            code_html = f'<span class="codex-pill">{esc(ui["no_code"])}</span>'

        shots_html = []
        for img in item.get("images") or []:
            fname = str(img.get("file") or "")
            cap = loc(img.get("caption"))
            src = f"{BASE}/assets/painter/{esc(fname)}"
            shots_html.append(
                f'<figure class="scheme-shot">'
                f'<button type="button" class="scheme-shot-btn" data-painter-shot="{src}" data-painter-cap="{esc(cap)}">'
                f'<img src="{src}" alt="{esc(cap)}" width="1280" height="720"></button>'
                f'<figcaption>{esc(cap)}</figcaption></figure>'
            )

        sliders_html = []
        for mat in item.get("materials") or []:
            mlabel = loc(mat.get("label"))
            m_val = int(mat.get("metallic", 0))
            s_val = int(mat.get("smoothness", 0))
            e_val = int(mat.get("emission", 0))
            sliders_html.append(
                f'<div class="slider-card"><strong>{esc(mlabel)}</strong>'
                f'<div class="slider-row"><span>{esc(ui["metallic"])}</span><span class="slider-bar"><i style="width:{m_val}%"></i></span><span class="slider-val">{m_val}%</span></div>'
                f'<div class="slider-row"><span>{esc(ui["smoothness"])}</span><span class="slider-bar"><i style="width:{s_val}%"></i></span><span class="slider-val">{s_val}%</span></div>'
                f'<div class="slider-row"><span>{esc(ui["emission"])}</span><span class="slider-bar"><i style="width:{e_val}%"></i></span><span class="slider-val">{e_val}%</span></div>'
                f'</div>'
            )

        slots_html = []
        for sl in item.get("slots") or []:
            sname = loc(sl.get("slot"))
            hx = str(sl.get("hex") or "#111111")
            alt = str(sl.get("alt_hex") or "")
            snote = loc(sl.get("note"))
            plain_parts.extend([sname, hx, snote])
            alt_btn = (
                f'<button type="button" class="code-copy-btn" data-copy-text="{esc(alt)}" data-copied-label="{esc(ui["copied"])}">'
                f'<span data-copy-label>{esc(ui["alt_label"])} {esc(alt)}</span></button>'
                if alt else ""
            )
            slots_html.append(
                f'<div class="slot-item">'
                f'<span class="slot-swatch" style="background:{esc(hx)}" aria-hidden="true"></span>'
                f'<div class="slot-info"><div class="slot-top">'
                f'<span class="slot-name">{esc(sname)}</span>'
                f'<button type="button" class="code-copy-btn" data-copy-text="{esc(hx)}" data-copied-label="{esc(ui["copied"])}">'
                f'<span data-copy-label>{esc(hx)}</span></button>{alt_btn}</div>'
                f'<p class="slot-note">{esc(snote)}</p></div></div>'
            )

        featured_cards.append(
            f'<article class="scheme-card" id="scheme-{esc(str(item["id"]))}">'
            f'<div class="scheme-head"><div>'
            f'<div class="scheme-meta">'
            f'{badge_span(ui["badge_test"], "third")}'
            f'<span class="codex-pill">{esc(faction_label(locale, str(item["faction"])))}</span>'
            f'<span class="codex-pill">{esc(ui["parent"])}: {esc(parent)}</span>'
            f'</div><h3>{esc(title)}</h3></div>'
            f'<div>{code_html}</div></div>'
            f'<p class="scheme-summary">{esc(summary)}</p>'
            f'<div class="scheme-shots">{"".join(shots_html)}</div>'
            f'<p class="painter-note">{esc(mat_note)}</p>'
            f'<div class="scheme-sliders">{"".join(sliders_html)}</div>'
            f'<details class="scheme-slots-fold"><summary>{esc(ui["slots_btn"])}</summary>'
            f'<div class="slot-grid">{"".join(slots_html)}</div></details>'
            f'</article>'
        )

    factions_order = ["space-marines", "necrons", "orks", "adeptus-mechanicus"]
    filter_btns = [f'<button type="button" class="codex-btn is-active" data-pf-faction="all" aria-pressed="true">{esc(ui["all"])}</button>']
    for fkey in factions_order:
        filter_btns.append(
            f'<button type="button" class="codex-btn" data-pf-faction="{esc(fkey)}" aria-pressed="false">{esc(faction_label(locale, fkey))}</button>'
        )

    comm_items = data["community"]
    comm_cards = []
    for row in comm_items:
        fkey = str(row.get("faction") or "space-marines")
        cname = loc(row.get("name"))
        cnote = loc(row.get("note"))
        ccode = str(row.get("code") or "")
        cat = str(row.get("category") or "custom")
        cat_label = ui["cats"].get(cat, cat)
        credit = str(row.get("credit") or "")
        url = str(row.get("url") or "")
        cite = ledger_cite(ledger, url) if url else ""
        hay = " ".join([cname, cnote, ccode, faction_label(locale, fkey), cat_label, credit])
        plain_parts.extend([cname, cnote, ccode, credit])
        comm_cards.append(
            f'<article class="community-card" data-faction="{esc(fkey)}" data-search="{esc(hay)}">'
            f'<div><div class="community-top"><h3>{esc(cname)}</h3>'
            f'<button type="button" class="code-copy-btn" data-copy-text="{esc(ccode)}" data-copied-label="{esc(ui["copied"])}">'
            f'<strong data-copy-label>{esc(ccode)}</strong></button></div>'
            f'<p class="codex-pills"><span class="codex-pill">{esc(faction_label(locale, fkey))}</span>'
            f'<span class="codex-pill">{esc(cat_label)}</span>{badge_span(ui["badge_third"], "third")}</p>'
            f'<p class="community-note">{esc(cnote)}</p></div>'
            f'<div class="community-foot"><span>{esc(credit)}</span><span>{cite}</span></div>'
            f'</article>'
        )

    count_text = ui["count"].format(shown=len(comm_items), total=len(comm_items))
    filters_html = (
        f'<div class="codex-filters" data-painter-filters>'
        f'<div class="codex-filter-row" role="group">{"".join(filter_btns)}</div>'
        f'<label class="vh" for="painter-filter-q">{esc(ui["search"])}</label>'
        f'<input id="painter-filter-q" type="search" autocomplete="off" placeholder="{esc(ui["search"])}">'
        f'<p class="codex-count" data-painter-count data-template="{esc(ui["count"])}" aria-live="polite">{esc(count_text)}</p>'
        f'</div>'
    )

    lightbox = (
        f'<dialog id="painter-lightbox" class="painter-dialog">'
        f'<img src="" alt="">'
        f'<div class="painter-dialog-bar"><span data-lightbox-cap></span>'
        f'<button type="button" class="painter-dialog-close" data-lightbox-close>{esc(ui["close"])}</button></div>'
        f'</dialog>'
    )

    body = (
        f'<section class="painter-section" id="{ui["featured_id"]}">'
        f'<h2>{esc(ui["featured_h2"])}</h2>'
        f'<p class="painter-note">{esc(ui["featured_note"])}</p>'
        f'<div class="scheme-list">{"".join(featured_cards)}</div>'
        f'</section>'
        f'<section class="painter-section" id="{ui["community_id"]}">'
        f'<h2>{esc(ui["community_h2"])}</h2>'
        f'<p class="painter-note">{esc(ui["community_note"])}</p>'
        + filters_html
        + f'<div class="community-grid">{"".join(comm_cards)}</div>'
        + f'<p class="codex-empty" data-painter-empty hidden>{esc(ui["empty"])}</p>'
        + lightbox
        + "</section>"
    )
    h2s = [(ui["featured_id"], ui["featured_h2"]), (ui["community_id"], ui["community_h2"])]
    return body, extend_sources_note(sources_note, ledger["sources"], locale), h2s, " ".join(plain_parts)


def accordion(locale: str, current: str, kind: str, prefix: str, pages: dict, index_bits: dict, archive: dict) -> str:
    ui = UI[locale]
    bits = index_bits[locale]
    panels: list[tuple[str, str]] = []

    start_chart = reading_flow(bits["start_html"], locale) if prefix == "home" else ""
    start_rest = bits["start_html"]
    if start_chart:
        start_rest = re.sub(r"<ol>.*?</ol>", "", start_rest, count=1, flags=re.S)
    start = (
        f'<p class="acc-source">{esc(bits["start_title"])}</p>'
        f"{start_chart}"
        f'<div class="prose">{start_rest}</div>'
    )
    panels.append(("start", start))

    def linked(slugs: list[str]) -> str:
        lis = "".join(f"<li>{page_anchor(locale, slug, current, pages)}</li>" for slug in slugs)
        return f'<ul class="menu-list">{lis}</ul>'

    panels.append(("play", linked(PLAY)))
    panels.append(("story", linked(STORY)))
    panels.append(("factions", linked(FACTIONS)))
    panels.append(("modes", linked(MODES)))
    archive_current = current if kind in ("archive", "archive-index") else ""
    archive_html = f'<p class="acc-note">{esc(ui["archive_note"])}</p>' + archive_items(locale, archive_current, archive, ui)
    panels.append(("archive", archive_html))

    ref_links = "".join(f"<li>{page_anchor(locale, slug, current, pages)}</li>" for slug in REF)
    inbox_ui = INBOX_UI[locale]
    inbox_links = "".join(
        f'<li><a href="{page_url(locale, "not-yet-confirmed")}#inbox-{key}">{esc(label)}</a></li>'
        for key, (label, _kind, _blurb) in inbox_ui["buckets"].items()
    )
    ref_links += (
        f'<li><a href="{page_url(locale, "not-yet-confirmed")}#inbox">{esc(inbox_ui["title"])}</a>'
        f'<ul class="menu-list">{inbox_links}</ul></li>'
    )
    panels.append(("reference", f'<ul class="menu-list">{ref_links}</ul>'))

    blocks = []
    for index, (gid, inner) in enumerate(panels):
        opened = " open" if is_open(gid, current, kind) else ""
        label = ui["groups"][gid]
        blocks.append(
            f'<details class="acc" id="{prefix}-{gid}"{opened}>'
            f"<summary>"
            f'<span class="acc-no" aria-hidden="true">{ROMAN[index]}</span>'
            f"{icon(gid)}"
            f'<span class="acc-title">{esc(label)}</span>'
            f'<span class="acc-chev" aria-hidden="true"></span>'
            f"</summary>"
            f'<div class="acc-panel">{inner}</div>'
            f"</details>"
        )
    return (
        f'<nav class="codex" data-acc-nav aria-label="{esc(ui["menu"])}">'
        f'<p class="menu-label">{esc(ui["menu"])}</p>'
        + "".join(blocks)
        + "</nav>"
    )


def langs(locale: str, current: str, kind: str) -> str:
    links = []
    for loc in LOCALES:
        if kind == "dow4" or kind == "home":
            href = page_url(loc, current if kind == "dow4" else "index")
        elif kind == "archive" and loc == "zh-Hant":
            href = archive_url(current)
        elif kind in ("archive", "archive-index"):
            href = f"{BASE}/{loc}/archive/"
        else:
            href = page_url(loc, "index")
        cur = ' aria-current="true"' if loc == locale else ""
        links.append(
            f'<a href="{href}" hreflang="{loc}" lang="{loc}" data-set-locale="{loc}"{cur}>{esc(LANG_SHORT[loc])}</a>'
        )
    return f'<nav class="langs" aria-label="{esc(UI[locale]["lang"])}">{"".join(links)}</nav>'


def alternates(locale: str, current: str, kind: str) -> str:
    tags = []
    if kind in ("dow4", "home"):
        slug = "index" if kind == "home" else current
        for loc in LOCALES:
            tags.append(f'<link rel="alternate" hreflang="{loc}" href="{abs_url(page_url(loc, slug))}">')
        tags.append(f'<link rel="alternate" hreflang="x-default" href="{abs_url(page_url(DEFAULT, slug))}">')
    elif kind == "archive-index":
        for loc in LOCALES:
            tags.append(f'<link rel="alternate" hreflang="{loc}" href="{abs_url(f"{BASE}/{loc}/archive/")}">')
    else:
        tags.append(f'<link rel="alternate" hreflang="zh-Hant" href="{abs_url(archive_url(current))}">')
    return "\n".join(tags)


def toc_html(h2s: list[tuple[str, str]], locale: str) -> str:
    if not h2s:
        return ""
    items = "".join(f'<li><a href="#{hid}">{esc(text)}</a></li>' for hid, text in h2s)
    label = UI[locale]["toc"]
    return (
        f'<details class="toc-fold" open><summary>{esc(label)}</summary><ol>{items}</ol></details>'
    )


def first_paragraph(doc: str) -> str:
    match = re.search(r"<p>.*?</p>", doc, re.S)
    return match.group(0) if match else ""


def glossary_tag(locale: str) -> str:
    if locale == "en":
        return ""
    data = json.loads((CONTENT / "glossary.json").read_text(encoding="utf-8"))
    terms = []
    for entry in data["terms"]:
        forms = []
        for form in entry["forms"]:
            if form["locale"] != locale:
                continue
            item = {
                "official": form["official"],
                "source": public_steam_url(form["source"]),
                "source_label": form.get("source_label", ""),
                "explanation": form.get("explanation", ""),
            }
            form_link = form.get("link")
            if isinstance(form_link, str) and form_link.strip():
                item["link"] = form_link.strip()
            forms.append(item)
        distinct = [form for form in forms if form["official"].casefold() != entry["en"].casefold()]
        mark = bool(distinct) or len(forms) > 1
        term = {"en": entry["en"], "mark": mark, "forms": forms if mark else []}
        entry_link = entry.get("link")
        if isinstance(entry_link, str) and entry_link.strip():
            term["link"] = entry_link.strip()
        terms.append(term)
    if not any(term["mark"] for term in terms):
        return ""
    labels = {
        "zh-Hant": {"close": "關閉", "official": "官方", "english": "英文", "hk": "香港時間"},
        "zh-Hans": {"close": "关闭", "official": "官方", "english": "英文", "hk": "香港时间"},
        "ja": {"close": "閉じる", "official": "公式", "english": "英語", "hk": "香港時間"},
        "ko": {"close": "닫기", "official": "공식", "english": "영어", "hk": "홍콩 시간"},
    }
    payload = dict(labels[locale])
    payload["guide_link"] = GUIDE_LINK[locale]
    payload["terms"] = terms
    return f'<script type="application/json" id="term-glossary">{json.dumps(payload, ensure_ascii=False)}</script>'


def shell(
    locale: str,
    title: str,
    description: str,
    canonical: str,
    body: str,
    current: str,
    kind: str,
    home: bool,
) -> str:
    ui = UI[locale]
    home_attr = ' data-home="1"' if home else ""
    chip = page_url(locale, "disclaimer")
    menu_btn = ""
    if not home:
        menu_btn = (
            f'<button type="button" class="menu-toggle" aria-expanded="false" aria-controls="drawer">'
            f'{esc(ui["menu"])}</button>'
        )
    return f"""<!DOCTYPE html>
<html lang="{locale}" data-base="{BASE}" data-locale="{locale}" data-search-empty="{esc(ui["search_empty"])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
{alternates(locale, current, kind)}
<link rel="icon" href="{BASE}/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{BASE}/assets/site.css">
</head>
<body{home_attr}>
<a class="skip" href="#content">{esc(ui["skip"])}</a>
<div class="shell">
<header class="site-header">
  <div class="head-row">
  <div class="head-main">
  <a class="brand" href="{page_url(locale, "index")}">
    <span class="mark" aria-hidden="true"></span>
    <span class="brand-text"><span class="wordmark">{esc(ui["wordmark"])}</span><span class="brand-sub">{esc(ui["brand_sub"])}</span></span>
  </a>
  <a class="unofficial-chip" href="{chip}">{esc(ui["chip"])}</a>
  <a class="credit-mini" href="{YOUTUBE}" target="_blank" rel="noopener noreferrer">KinGor RTS</a>
  </div>
  {langs(locale, current, kind)}
  {menu_btn}
  <div class="search">
    <label class="vh" for="q">{esc(ui["search"])}</label>
    <input id="q" type="search" name="q" autocomplete="off" enterkeyhint="search" placeholder="{esc(ui["search"])}" aria-label="{esc(ui["search"])}" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="search-results">
    <ul id="search-results" class="search-results" role="listbox" hidden></ul>
  </div>
  </div>
</header>
{board(locale,page_url,current) if not home else ""}
<main id="content">
{body}
</main>
</div>
{metrics(locale)}
{glossary_tag(locale)}
<script src="{BASE}/assets/site.js" defer></script>
</body>
</html>
"""


def footer(locale: str, disclaimer_html: str) -> str:
    ui = UI[locale]
    return (
        f'<footer class="site-footer"><div class="disclaimer prose">{disclaimer_html}</div>'
        f'<p class="foot-links"><a href="{page_url(locale, "disclaimer")}">{esc(ui["more"])}</a>'
        f'<a href="{page_url(locale, "badge-legend")}">{esc(UI[locale]["groups"]["reference"])}</a></p>'
        f'<p class="credit">{esc(ui["credit"])} '
        f'<a href="{YOUTUBE}" target="_blank" rel="noopener noreferrer">@sc2nohope</a></p>'
        f'<p class="foot-small">{esc(ui["footer_note"])}</p></footer>'
    )


BANNER = {
    "zh-Hant": "並非官方網站。未獲 Games Workshop、Relic、KING Art、Deep Silver 或 PLAION 隸屬、贊助或認可。",
    "zh-Hans": "并非官方网站。未获 Games Workshop、Relic、KING Art、Deep Silver 或 PLAION 隶属、赞助或认可。",
    "en": "Not an official website, and not affiliated with, sponsored by, or endorsed by Games Workshop, Relic, KING Art, Deep Silver, or PLAION.",
    "ja": "公式サイトではありません。Games Workshop、Relic、KING Art、Deep Silver、PLAION の所属、後援、承認はありません。",
    "ko": "공식 웹사이트가 아닙니다. Games Workshop, Relic, KING Art, Deep Silver, PLAION의 소속, 후원, 승인이 없습니다.",
}


def banner(locale: str, disclaimer_html: str) -> str:
    ui = UI[locale]
    return (
        f'<div class="banner" role="note"><p>{esc(BANNER[locale])} '
        f'<a class="more" href="{page_url(locale, "disclaimer")}">{esc(ui["more"])}</a></p></div>'
    )


def write(rel: str, text: str) -> None:
    path = DIST / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def desc_from(text: str) -> str:
    flat = plain_text(text)
    return flat[:180]


OFFICIAL_COPY = {
    "zh-Hant": {
        "kicker": "最新官方動態",
        "no_patch": "暫無官方公告。",
        "page": "官方更新說明",
        "comp": "競技：單位強度與克制",
        "announce": "官方公告",
        "patch_word": "更新說明",
        "empty_patch": "目前暫無遊戲平衡或版本更新日誌，以下為近期 Steam 官方公告：",
        "empty_units": "暫未有實裝的單位平衡改動記錄。",
        "unit_cols": ("單位", "派系", "最近官方更新", "判定", "原文要旨", "來源"),
        "third": "第三方強度／梯隊",
        "third_note": "暫未收錄具名評測或社區梯隊榜單。",
        "counter": "克制",
        "counter_note": "暫未收錄已實證的單位克制資料。",
        "newer": "較新的在前。",
    },
    "zh-Hans": {
        "kicker": "最新官方动态",
        "no_patch": "暂无官方公告。",
        "page": "官方更新说明",
        "comp": "竞技：单位强度与克制",
        "announce": "官方公告",
        "patch_word": "更新说明",
        "empty_patch": "目前暂无游戏平衡或版本更新日志，以下为近期 Steam 官方公告：",
        "empty_units": "暂未有实装的单位平衡改动记录。",
        "unit_cols": ("单位", "阵营", "最近官方更新", "判定", "原文要旨", "来源"),
        "third": "第三方强度／梯队",
        "third_note": "暂未收录具名评测或社区梯队榜单。",
        "counter": "克制",
        "counter_note": "暂未收录已实证的单位克制资料。",
        "newer": "较新的在前。",
    },
    "en": {
        "kicker": "Latest official news",
        "no_patch": "No official announcements yet.",
        "page": "Official update notes",
        "comp": "Competitive: unit strength and counters",
        "announce": "Official announcement",
        "patch_word": "Update note",
        "empty_patch": "No balance or version patch notes yet. Recent official Steam announcements:",
        "empty_units": "No live unit-balance changes recorded yet.",
        "unit_cols": ("Unit", "Faction", "Latest official update", "Reading", "What the note says", "Source"),
        "third": "Third-party strength / tier",
        "third_note": "No named reviews or community tier lists included yet.",
        "counter": "Counters",
        "counter_note": "No verified unit-counter notes included yet.",
        "newer": "Newer first.",
    },
    "ja": {
        "kicker": "最新の公式発表",
        "no_patch": "公式発表はまだありません。",
        "page": "公式更新説明",
        "comp": "対戦：ユニットの強さと相性",
        "announce": "公式告知",
        "patch_word": "更新説明",
        "empty_patch": "バランス調整やバージョン更新のログはまだありません。最近の Steam 公式発表：",
        "empty_units": "実装済みのユニットバランス変更は、まだ記録がありません。",
        "unit_cols": ("ユニット", "勢力", "最近の公式更新", "判定", "原文の要旨", "出典"),
        "third": "第三者の強度／ティア",
        "third_note": "記名のレビューやコミュニティのティア表は、まだ収録していません。",
        "counter": "相性",
        "counter_note": "裏づけのあるユニット相性は、まだ収録していません。",
        "newer": "新しい順。",
    },
    "ko": {
        "kicker": "최신 공식 소식",
        "no_patch": "아직 공식 소식이 없습니다.",
        "page": "공식 업데이트 설명",
        "comp": "경쟁: 유닛 강도와 상성",
        "announce": "공식 공지",
        "patch_word": "업데이트 설명",
        "empty_patch": "아직 밸런스나 버전 업데이트 로그는 없습니다. 최근 Steam 공식 공지:",
        "empty_units": "적용된 유닛 밸런스 변경 기록은 아직 없습니다.",
        "unit_cols": ("유닛", "진영", "최근 공식 업데이트", "판정", "원문 요지", "출처"),
        "third": "제3자 강도／티어",
        "third_note": "이름이 있는 리뷰나 커뮤니티 티어 목록은 아직 수록하지 않았습니다.",
        "counter": "상성",
        "counter_note": "확인된 유닛 상성 자료는 아직 수록하지 않았습니다.",
        "newer": "최근 것이 앞입니다.",
    },
}


def steam_news_url(gid: str) -> str:
    return f"https://store.steampowered.com/news/app/2272360/view/{gid}"


def public_steam_url(url: str) -> str:
    text = url.strip()
    app = re.search(r"https://store\.steampowered\.com/api/appdetails\?(\S+)", text)
    if app:
        query = app.group(1)
        appid = re.search(r"appids=(\d+)", query)
        lang = re.search(r"(?:^|&)l=([A-Za-z]+)", query)
        if appid:
            page = f"https://store.steampowered.com/app/{appid.group(1)}/"
            return page + (f"?l={lang.group(1)}" if lang else "")
    package = re.search(r"https://store\.steampowered\.com/api/packagedetails\?(\S+)", text)
    if package:
        query = package.group(1)
        package_id = re.search(r"packageids=(\d+)", query)
        lang = re.search(r"(?:^|&)l=([A-Za-z]+)", query)
        if package_id:
            page = f"https://store.steampowered.com/sub/{package_id.group(1)}/"
            return page + (f"?l={lang.group(1)}" if lang else "")
    return text


def entry_url(item: dict) -> str:
    url = str(item.get("url") or "").strip()
    if url:
        return url
    return steam_news_url(str(item.get("gid") or ""))


def load_patch_entries() -> list[dict]:
    data = json.loads((CONTENT / "patches.json").read_text(encoding="utf-8"))
    entries = list(data.get("entries") or [])
    entries.sort(key=lambda item: item.get("at", ""), reverse=True)
    return entries


def official_panel(locale: str) -> str:
    copy = OFFICIAL_COPY[locale]
    entries = load_patch_entries()
    patches = [item for item in entries if item.get("kind") == "patch"]
    shown = patches[0] if patches else (entries[0] if entries else None)
    if shown is None:
        return (
            f'<section class="official-panel" aria-labelledby="official-now">'
            f'<p class="eyebrow" id="official-now">{esc(copy["kicker"])}</p>'
            f'<p>{esc(copy["no_patch"])}</p></section>'
        )
    when = format_hk(shown["at"], locale, str(shown.get("at_precision") or "minute"))
    tag = copy["patch_word"] if shown.get("kind") == "patch" else copy["announce"]
    link_url = entry_url(shown)
    link_label = source_host_label(link_url)
    return (
        f'<section class="official-panel" aria-labelledby="official-now">'
        f'<p class="eyebrow" id="official-now">{esc(copy["kicker"])}</p>'
        f'<p class="official-when"><time datetime="{esc(shown["at"])}">{esc(when)}</time> '
        f'<span class="official-tag">{esc(tag)}</span></p>'
        f'<h2>{esc(shown["title"])}</h2>'
        f'<p class="official-links"><a href="{esc(link_url)}">{esc(link_label)}</a> '
        f'<a href="{page_url(locale, "official-updates")}">{esc(copy["page"])}</a></p>'
        f"</section>"
    )


def locale_highlights(item: dict, locale: str) -> list[str]:
    """Launch-changelog bullets. highlights is a locale dict, or a shared list."""
    raw = item.get("highlights")
    if isinstance(raw, dict):
        bullets = raw.get(locale) or raw.get(DEFAULT) or []
    elif isinstance(raw, list):
        bullets = raw
    else:
        return []
    if isinstance(bullets, str):
        bullets = [bullets]
    return [str(bullet).strip() for bullet in bullets if str(bullet).strip()]


def render_official_updates(locale: str) -> tuple[str, str]:
    copy = OFFICIAL_COPY[locale]
    entries = load_patch_entries()
    has_patch = any(item.get("kind") == "patch" for item in entries)
    sep = ". " if locale == "en" else "。"
    source_label = {"zh-Hant": "來源", "zh-Hans": "来源", "en": "Source", "ja": "出典", "ko": "출처"}[locale]
    colon = ": " if locale in ("en", "ko") else "："
    support_tag = {
        "zh-Hant": "玩家支援",
        "zh-Hans": "玩家支持",
        "en": "Support",
        "ja": "サポート",
        "ko": "지원",
    }[locale]
    lines: list[str] = []
    if not has_patch:
        lines.extend([copy["empty_patch"], ""])
    lines.extend([copy["newer"], ""])
    for item in entries:
        kind = copy["patch_word"] if item.get("kind") == "patch" else copy["announce"]
        lines.append(
            f'- {format_hk(item["at"], locale, str(item.get("at_precision") or "minute"))}'
            f'{sep}{item["title"]}{sep}{kind}'
        )
        lines.append(f'  {source_label}{colon}{entry_url(item)}')
        support = str(item.get("support_url") or "").strip()
        if support:
            if locale in ("en", "ko"):
                tagged = f"{source_label} ({support_tag})"
            else:
                tagged = f"{source_label}（{support_tag}）"
            lines.append(f"  {tagged}{colon}{support}")
        # Four spaces: sane_lists only nests a list indented to the parent's text.
        for bullet in locale_highlights(item, locale):
            lines.append(f"    - {bullet}")
        lines.append("")
    body, note = lift_sources("\n".join(lines), locale)
    return render_md(body, locale), note


PVP_GUIDE = {
    "zh-Hant": {
        "banner_title": "資料狀態：2026 年 10 月封測實測（正式版 12/3 平衡後更新）",
        "banner_body": "指揮官版於 2026-11-30 解鎖、正式版為 12-03，目前全網尚無經正式版天梯驗證的分鐘級 Build Order。下表整理自 2026 年 10 月封測實戰（Dawn of War Central、BlueInferno 66 小時封測、前 DoW2 冠軍 Faraam、DawnOfWar4DB）並對照 11/30 Steam 造價表，供起步開局與避坑參考。",
        "h_macro": "通用 PVP 營運與熱鍵心法",
        "macro": [
            "頭 5 分鐘核心抉擇：出兵還是升級資源點，只升級守得住的點位。",
            "不要囤積 Power：升級徵用點（Requisition）需要 Power；手上累積約 600 Power 代表營運已落後。",
            "早出指揮官：BlueInferno 封測實測每場早出指揮官後，勝率提升 2 至 3 倍。",
            "不要裸衝後期坦克：高階單位並非前期步兵的全面上位替代，衝坦克的 Space Marines 在封測幾乎場場落敗；線上局多在 10 至 15 分鐘結束。",
            "常用熱鍵與掩體：R 撤退（再按一次跑步）、Backspace 返基地、Y Attack-Move；Orks 可自建掩體、Adeptus Mechanicus 有可駐守建築、Necrons 不用掩體。",
            "Orks 策略（Stratagems）跟隨 Waaagh! 等級免費解鎖，冷卻完成即施放；其餘三派系消耗 Command Points。",
        ],
        "h_openings": "四派系 PvP 專頁",
        "lbl_open": "開局思路",
        "lbl_trap": "新手避坑",
        "lbl_picks": "封測老手評價",
        "factions": [
            (
                "space-marines",
                "Space Marines",
                "開局 Infiltrator（1v1 可贏除 Scarab 外所有開局單位）接第二隊分頭佔點，隨後二選一：早建 Chapel Barracks 研究 Take and Hold（佔點 +100%），或優先升級 Auspex Shrine Lv2 架設砲塔。補給分歧：DOWC 偏向自動補員，BlueInferno 則以 Thunderhawk Relay 免費補滿並保留老兵。",
                "切忌裸衝坦克；兩座 Tarantula 砲塔造價約等於一隊 Intercessors，僅在關鍵必守點位配置。Outriders 無法進 Reserve／Relay，需手動補強。",
                "指揮官：Chaplain Ezrael（搭 1–2 隊 Outriders）獲 BlueInferno 評為首選。單位則有分歧：BlueInferno 推 Outrider／Infiltrator／Eradicator；前 DoW2 冠軍 Faraam 推 Bladeguard（「Triple S」）與 Repulsor Executioner。",
            ),
            (
                "orks",
                "Orks",
                "路線 A（DOWC）：Gretchin 先佔 1 個徵用點再起樓，Shoota 遠程輸出、Slugga 纏住敵方射擊單位，5 分鐘前累積 Waaagh! 解鎖 Stormboyz 與 Meganobz。路線 B（DB）：3–4 隊 Gretchin 搶圖後直起 Beast Snagga Hut，滿 Waaagh! 前留約 1000 Req，見頂後 2–4 分鐘一波結束對局。",
                "不要把 Slugga／Shoota 當成主力輸出（高維持費且慢儲 Waaagh!，僅作卡位消耗）；封測 Deff Dread 進場過慢易倒，前期優先出 Mek 配載具。",
                "指揮官：騎乘 Squigosaur 的 Beastboss 評級最高（高操作需求，可全圖空投 Squighog）。強勢單位：Squighog Riders、Gunwagon、Beast Snagga Boyz、Weirdboy。",
            ),
            (
                "necrons",
                "Necrons",
                "以 Scarabs 貼身騷擾敵方遠程並干擾佔點，同時以不重疊方式向外鋪設 Convergence of the Dominion 擴展 Power Matrix。建立 4–5 個 Dominion 來源後，先建 1–2 座 Power Crucible（降低高階單位費用），再補 Protocol Relay 加速生產。",
                "Resurrection Gallery 務必留在基地後方（遭摧毀不退費）；準備送死的砲灰隊伍不要花資源升級（復活後會失去升級與老兵等級）。多出 6–10 隊 Scarabs 拖入長戰。",
                "指揮官：Chronomancer Thothmek（40% 無敵減傷＋大幅加速建築）團隊輔助最佳。強勢單位：Wraith（兩位老手唯一共同 S 級）、Immortal、Canoptek Spyder、Tomb Pylon。",
            ),
            (
                "adeptus-mechanicus",
                "Adeptus Mechanicus",
                "Dominus Forge Shrine 研究 Optimized Fabrication（Cogitator Relay 費用減半）與 Battle Codifier I（場上 2 隻以下 Datasmith 免費快建），穩健鋪設 Noosphere Network 並推進至 T2 出動重火力單位。",
                "不要狂建純 Cogitator Relay（50 Req 僅 +1 網絡）；改建 Emanatus Field Generator（45 Req + 10 Power，+2 網絡且可駐守 Skitarii），每單位資源網絡效率高出一倍以上。不要盲目量產 Kataphron Breachers。",
                "指揮官：Skitarii Marshal Sek-Ix-23（附帶 2 名電漿保鑣＋空投擴網砲台）評級最高。強勢單位：Kastelan Robot、Skorpius Disintegrator、Emanatus 駐守堡壘。",
            ),
        ],
        "h_matchups": "12 組陣營對位起步表（2026 年 10 月封測）",
        "m_cols": ("我方 vs 敵方", "封測對局起步計劃", "官方對敵核心原則"),
        "matchups": [
            ("SM vs Orks", "短打即撤，避免長纏替對手累積 Waaagh!。", "磨耗建築、懲罰孤軍深入。"),
            ("SM vs Necrons", "持續施壓，以 Bladeguard 與突擊砲 Terminator 處理 Destroyer。", "在 Power Matrix 外作戰、確實集火擊殺。"),
            ("SM vs AdMech", "提早摧毀敵方發電機與 Sensorium，不要只佔點。", "拆除 Cogitator Relay 並拉近距離。"),
            ("Orks vs SM", "避開重防堡壘交戰，派 Squighog 切斷 Power 點。", "分散其兵力、打消耗並切斷 Power。"),
            ("Orks vs Necrons", "在對手後期死亡球成型前結束對局，以 Bomb Squig 懲罰密集 Warriors。", "避免拖入後期 Matrix 消耗戰。"),
            ("Orks vs AdMech", "以 Stormboyz 突進敵方步兵陣線並同步開啟 Waaagh!。", "貼身壓制射程優勢並拆網絡中繼。"),
            ("Necrons vs SM", "大量 Scarabs 釘住少數精銳，由 Immortal／Deathmark 遠程輸出。", "拖入多線消耗並切斷 Power。"),
            ("Necrons vs Orks", "以 Lychguard 守住 Matrix 邊界，提防 Deffkopta 打散 Warriors。", "利用 Matrix 回復優勢消耗廉價人海。"),
            ("Necrons vs AdMech", "避免無意義拉鋸換血（對手重建便宜），集中摧毀關鍵節點。", "拆 Relay 並切斷前線強化。"),
            ("AdMech vs SM", "優先保護 Sensorium 與 Power 發電機免遭早拆。", "以 Noosphere 產能與遠程火力打消耗。"),
            ("AdMech vs Orks", "集火先殺 Squighog 等高機動突進單位。", "善用駐守堡壘與重火懲罰衝鋒。"),
            ("AdMech vs Necrons", "善用 Electro-Priest 在狹窄地形打出爆發清場。", "切斷 Matrix 延伸並確實擊殺小隊。"),
        ],
        "h_diff": "封測記憶 vs 11/30 上市實測造價差異",
        "d_cols": ("單位／項目", "10 月封測紀錄", "11/30 Steam Skirmish 表"),
        "diffs": [
            ("Beast Snagga Boyz", "150 Req", "150 Req + 15 Power（3000 HP）"),
            ("Squighog Riders", "約 180 Req + 20 Power", "250 Req + 20 Power（1500 HP）"),
            ("Chaplain Ezrael", "約 550 Req + 45 Power", "550 Req + 40 Power（1600 HP）"),
            ("Warboss Gorgutz HP", "3850 HP", "3500 HP"),
            ("Marshal Sek-Ix-23 HP", "1970 HP", "1970 HP（一致）"),
            ("Canoptek Spyder / Wraith", "25 / 55 Dominion", "25 / 55 Dominion（一致）"),
        ],
        "h_patch": "官方平衡改動紀錄",
    },
    "zh-Hans": {
        "banner_title": "资料状态：2026 年 10 月封测实测（正式版 12/3 平衡后更新）",
        "banner_body": "指挥官版于 2026-11-30 解锁、正式版为 12-03，目前全网尚无经正式版天梯验证的分钟级 Build Order。下表整理自 2026 年 10 月封测实战（Dawn of War Central、BlueInferno 66 小时封测、前 DoW2 冠军 Faraam、DawnOfWar4DB）并对照 11/30 Steam 造价表，供起步开局与避坑参考。",
        "h_macro": "通用 PVP 运营与热键心法",
        "macro": [
            "前 5 分钟核心抉择：出兵还是升级资源点，只升级守得住的点位。",
            "不要囤积 Power：升级征用点需要 Power；手上累积约 600 Power 代表运营已落后。",
            "早出指挥官：BlueInferno 封测实测每场早出指挥官后，胜率提升 2 至 3 倍。",
            "不要裸冲后期坦克：高阶单位并非前期步兵的全面上位替代，冲坦克的 Space Marines 在封测几乎场场落败；线上局多在 10 至 15 分钟结束。",
            "常用热键与掩体：R 撤退（再按一次跑步）、Backspace 返基地、Y Attack-Move；Orks 可自建掩体、Adeptus Mechanicus 有可驻守建筑、Necrons 不用掩体。",
            "Orks 策略（Stratagems）跟随 Waaagh! 等级免费解锁，冷却完成即施放；其余三阵营消耗 Command Points。",
        ],
        "h_openings": "四阵营 PvP 专页",
        "lbl_open": "开局思路",
        "lbl_trap": "新手避坑",
        "lbl_picks": "封测老手评价",
        "factions": [
            (
                "space-marines",
                "Space Marines",
                "开局 Infiltrator（1v1 可赢除 Scarab 外所有开局单位）接第二队分头占点，随后二选一：早建 Chapel Barracks 研究 Take and Hold（占点 +100%），或优先升级 Auspex Shrine Lv2 架设炮塔。补给分歧：DOWC 偏向自动补员，BlueInferno 则以 Thunderhawk Relay 免费补满并保留老兵。",
                "切忌裸冲坦克；两座 Tarantula 炮塔造价约等于一队 Intercessors，仅在关键必守点位配置。Outriders 无法进 Reserve／Relay，需手动补强。",
                "指挥官：Chaplain Ezrael（搭 1–2 队 Outriders）获 BlueInferno 评为首选。单位则有分歧：BlueInferno 推 Outrider／Infiltrator／Eradicator；前 DoW2 冠军 Faraam 推 Bladeguard（「Triple S」）与 Repulsor Executioner。",
            ),
            (
                "orks",
                "Orks",
                "路线 A（DOWC）：Gretchin 先占 1 个征用点再起楼，Shoota 远程输出、Slugga 缠住敌方射击单位，5 分钟前累积 Waaagh! 解锁 Stormboyz 与 Meganobz。路线 B（DB）：3–4 队 Gretchin 抢图后直起 Beast Snagga Hut，满 Waaagh! 前留约 1000 Req，见顶后 2–4 分钟一波结束对局。",
                "不要把 Slugga／Shoota 当成主力输出（高维持费且慢储 Waaagh!，仅作卡位消耗）；封测 Deff Dread 进场过慢易倒，前期优先出 Mek 配载具。",
                "指挥官：骑乘 Squigosaur 的 Beastboss 评级最高（高操作需求，可全图空投 Squighog）。强势单位：Squighog Riders、Gunwagon、Beast Snagga Boyz、Weirdboy。",
            ),
            (
                "necrons",
                "Necrons",
                "以 Scarabs 贴身骚扰敌方远程并干扰占点，同时以不重叠方式向外铺设 Convergence of the Dominion 扩展 Power Matrix。建立 4–5 个 Dominion 来源后，先建 1–2 座 Power Crucible（降低高阶单位费用），再补 Protocol Relay 加速生产。",
                "Resurrection Gallery 务必留在基地后方（遭摧毁不退费）；准备送死的炮灰队伍不要花资源升级（复活后会失去升级与老兵等级）。多出 6–10 队 Scarabs 拖入长战。",
                "指挥官：Chronomancer Thothmek（40% 无敌减伤＋大幅加速建筑）团队辅助最佳。强势单位：Wraith（两位老手唯一共同 S 级）、Immortal、Canoptek Spyder、Tomb Pylon。",
            ),
            (
                "adeptus-mechanicus",
                "Adeptus Mechanicus",
                "Dominus Forge Shrine 研究 Optimized Fabrication（Cogitator Relay 费用减半）与 Battle Codifier I（场上 2 只以下 Datasmith 免费快建），稳健铺设 Noosphere Network 并推进至 T2 出动重火力单位。",
                "不要狂建纯 Cogitator Relay（50 Req 仅 +1 网络）；改建 Emanatus Field Generator（45 Req + 10 Power，+2 网络且可驻守 Skitarii），每单位资源网络效率高出一倍以上。不要盲目量产 Kataphron Breachers。",
                "指挥官：Skitarii Marshal Sek-Ix-23（附带 2 名等离子保镖＋空投扩网炮台）评级最高。强势单位：Kastelan Robot、Skorpius Disintegrator、Emanatus 驻守堡垒。",
            ),
        ],
        "h_matchups": "12 组阵营对位起步表（2026 年 10 月封测）",
        "m_cols": ("我方 vs 敌方", "封测对局起步计划", "官方对敌核心原则"),
        "matchups": [
            ("SM vs Orks", "短打即撤，避免长缠替对手累积 Waaagh!。", "磨耗建筑、惩罚孤军深入。"),
            ("SM vs Necrons", "持续施压，以 Bladeguard 与突击炮 Terminator 处理 Destroyer。", "在 Power Matrix 外作战、确实集火击杀。"),
            ("SM vs AdMech", "提早摧毁敌方发电机与 Sensorium，不要只占点。", "拆除 Cogitator Relay 并拉近距离。"),
            ("Orks vs SM", "避开重防堡垒交战，派 Squighog 切断 Power 点。", "分散其兵力、打消耗并切断 Power。"),
            ("Orks vs Necrons", "在对手后期死亡球成型前结束对局，以 Bomb Squig 惩罚密集 Warriors。", "避免拖入后期 Matrix 消耗战。"),
            ("Orks vs AdMech", "以 Stormboyz 突进敌方步兵阵线并同步开启 Waaagh!。", "贴身压制射程优势并拆网络中继。"),
            ("Necrons vs SM", "大量 Scarabs 钉住少数精锐，由 Immortal／Deathmark 远程输出。", "拖入多线消耗并切断 Power。"),
            ("Necrons vs Orks", "以 Lychguard 守住 Matrix 边界，提防 Deffkopta 打散 Warriors。", "利用 Matrix 回复优势消耗廉价人海。"),
            ("Necrons vs AdMech", "避免无意义拉锯换血（对手重建便宜），集中摧毁关键节点。", "拆 Relay 并切断前线强化。"),
            ("AdMech vs SM", "优先保护 Sensorium 与 Power 发电机免遭早拆。", "以 Noosphere 产能与远程火力打消耗。"),
            ("AdMech vs Orks", "集火先杀 Squighog 等高机动突进单位。", "善用驻守堡垒与重火惩罚冲锋。"),
            ("AdMech vs Necrons", "善用 Electro-Priest 在狭窄地形打出爆发清场。", "切断 Matrix 延伸并确实击杀小队。"),
        ],
        "h_diff": "封测记忆 vs 11/30 上市实测造价差异",
        "d_cols": ("单位／项目", "10 月封测记录", "11/30 Steam Skirmish 表"),
        "diffs": [
            ("Beast Snagga Boyz", "150 Req", "150 Req + 15 Power（3000 HP）"),
            ("Squighog Riders", "约 180 Req + 20 Power", "250 Req + 20 Power（1500 HP）"),
            ("Chaplain Ezrael", "约 550 Req + 45 Power", "550 Req + 40 Power（1600 HP）"),
            ("Warboss Gorgutz HP", "3850 HP", "3500 HP"),
            ("Marshal Sek-Ix-23 HP", "1970 HP", "1970 HP（一致）"),
            ("Canoptek Spyder / Wraith", "25 / 55 Dominion", "25 / 55 Dominion（一致）"),
        ],
        "h_patch": "官方平衡改动记录",
    },
    "en": {
        "banner_title": "Status: Oct 2026 Closed Beta Benchmarks (Pre-Launch Dec 3 Meta)",
        "banner_body": "Commander Edition unlocked Nov 30 and full launch is Dec 3, 2026; no post-launch ranked minute-by-minute build orders are verified yet. Below synthesizes named Oct 2026 Closed Beta testing (Dawn of War Central, BlueInferno 66h beta, ex-DoW2 champ Faraam, DawnOfWar4DB) cross-checked against the Nov 30 Steam Skirmish cost table.",
        "h_macro": "Universal PVP Macro & Hotkey Principles",
        "macro": [
            "First 5-minute decision: units vs upgrading resource points—only upgrade points you can actually hold.",
            "Do not float Power: upgrading Requisition points costs Power; floating ~600 Power signals falling behind.",
            "Field your Commander early: BlueInferno reported winrate jumping 2–3x after deploying Commanders every match.",
            "Do not rush late-game tanks blind: late units are not flat upgrades over early squads; tank-rushing Space Marines lost repeatedly in beta (typical matches lasted 10–15 min).",
            "Core controls & cover: R retreat (double-tap sprint), Backspace jump to HQ, Y attack-move; Orks build cover, AdMech garrison structures, Necrons ignore cover.",
            "Ork Stratagems unlock via Waaagh! tiers for zero Command Points—cast on cooldown; other factions spend Command Points.",
        ],
        "h_openings": "Four Faction PvP Guides",
        "lbl_open": "Opening Plan",
        "lbl_trap": "Beginner Trap",
        "lbl_picks": "Beta Veteran Impressions",
        "factions": [
            (
                "space-marines",
                "Space Marines",
                "Start Infiltrator (beats every other opener 1v1 except Scarabs) into a 2nd squad to split-cap, then branch: fast Chapel Barracks with Take and Hold (+100% cap speed) or Auspex Shrine Lv2 turret. Refill debate: DOWC uses auto-reinforce, while BlueInferno favors Thunderhawk Relay free refills to preserve veterans.",
                "Never rush tanks blind; two Tarantula turrets cost roughly one Intercessor squad—reserve them for must-hold points. Outriders cannot enter Reserve/Relay and must reinforce manually.",
                "Commander: Chaplain Ezrael (+1–2 Outriders) topped BlueInferno's list. Units diverge: BlueInferno favors Outrider/Infiltrator/Eradicator, while Faraam rates Bladeguard ('Triple S') and Repulsor Executioner S-tier.",
            ),
            (
                "orks",
                "Orks",
                "Line A (DOWC): Gretchin caps 1 Req point before building; Shootas deal ranged damage while Sluggas tie up enemy ranged, pushing Waaagh! for Stormboyz/Meganobz by 5 min. Line B (DB): 3–4 Gretchin -> Power -> early Beast Snagga Hut at ~10 Power, banking ~1000 Req to close within 2–4 min of peak Waaagh!.",
                "Do not rely on Slugga/Shoota Boyz as main DPS (high upkeep, slow Waaagh! gain—use as screens/decappers); early Deff Dread underperformed in beta—favor Mek + vehicles first.",
                "Commander: Mounted Squigosaur Beastboss rated S (high APM, global Squighog drop). Top units: Squighog Riders, Gunwagon, Beast Snagga Boyz, Weirdboy.",
            ),
            (
                "necrons",
                "Necrons",
                "Use Scarabs aggressively to tie up ranged squads and stall captures while expanding non-overlapping Convergences of the Dominion. After 4–5 Dominion sources, drop 1–2 Power Crucibles (cheaper high-tier units), then Protocol Relays for faster production.",
                "Keep Resurrection Gallery at base (destroyed Galleries refund nothing); never upgrade expendable fodder squads (revived squads lose upgrades and veterancy). Build 6–10 Scarabs to drag fights long.",
                "Commander: Chronomancer Thothmek (40% invuln + halves build times) rated best support. Top units: Wraith (only consensus S-tier between BlueInferno & Faraam), Immortal, Canoptek Spyder, Tomb Pylon.",
            ),
            (
                "adeptus-mechanicus",
                "Adeptus Mechanicus",
                "Research Optimized Fabrication (halves Cogitator Relay cost) and Battle Codifier I (free fast build with <=2 Datasmiths) from Dominus Forge Shrine to expand Noosphere efficiently into T2 heavy firepower.",
                "Do not spam bare Cogitator Relays (50 Req = +1 network); build Emanatus Field Generators (45 Req + 10 Power = +2 network + garrisonable bunker for Skitarii) for over 2x network per Req. Avoid spamming Kataphron Breachers.",
                "Commander: Skitarii Marshal Sek-Ix-23 (2 plasma guards + network-expanding drop turret) rated S. Top units: Kastelan Robots, Skorpius Disintegrator, Emanatus bunker.",
            ),
        ],
        "h_matchups": "12-Matchup Starting Plans (Oct 2026 Closed Beta)",
        "m_cols": ("Matchup", "Closed Beta Plan", "Official Counterplay Intent"),
        "matchups": [
            ("SM vs Orks", "Take short skirmishes and pull back—never feed long brawls into Waaagh!.", "Grind structures and punish overextension."),
            ("SM vs Necrons", "Maintain constant pressure; use Bladeguard & assault-cannon Terminators vs Destroyers.", "Fight off Power Matrix and finish squads."),
            ("SM vs AdMech", "Destroy enemy Power generators and Sensoriums early instead of only capping.", "Destroy Cogitator Relays and close distance."),
            ("Orks vs SM", "Fight away from bunkers; raid Power points with Squighog Riders.", "Spread them thin, attrit, and cut Power."),
            ("Orks vs Necrons", "Close out before Necron late-game deathball; punish clumped Warriors with Bomb Squigs.", "Deny late-game Matrix attrition."),
            ("Orks vs AdMech", "Dive Stormboyz straight into enemy infantry while popping Waaagh!.", "Collapse ranged lines and break relays."),
            ("Necrons vs SM", "Tie up small elite squads with Scarabs while Immortals/Deathmarks fire safely.", "Force attrition and cut Power."),
            ("Necrons vs Orks", "Hold Matrix borders with Lychguard; watch Deffkoptas disrupting Warriors.", "Outlast cheap swarms inside Matrix."),
            ("Necrons vs AdMech", "Avoid drawn-out trades (AdMech rebuilds cheaply); focus-fire network nodes.", "Break relays to raise enemy unit costs."),
            ("AdMech vs SM", "Protect Sensoriums and Power generators against early raids.", "Leverage Noosphere production and range."),
            ("AdMech vs Orks", "Focus-fire Squighogs and fast divers first.", "Punish rushes from garrisoned bunkers."),
            ("AdMech vs Necrons", "Leverage Electro-Priests in choke points for burst wipes.", "Cut Matrix growth and confirm kills."),
        ],
        "h_diff": "Closed Beta Memory vs Nov 30 Launch Skirmish Cost Differences",
        "d_cols": ("Unit / Stat", "Oct Beta Record", "Nov 30 Steam Skirmish Table"),
        "diffs": [
            ("Beast Snagga Boyz", "150 Req", "150 Req + 15 Power (3000 HP)"),
            ("Squighog Riders", "~180 Req + 20 Power", "250 Req + 20 Power (1500 HP)"),
            ("Chaplain Ezrael", "~550 Req + 45 Power", "550 Req + 40 Power (1600 HP)"),
            ("Warboss Gorgutz HP", "3850 HP", "3500 HP"),
            ("Marshal Sek-Ix-23 HP", "1970 HP", "1970 HP (Matches)"),
            ("Canoptek Spyder / Wraith", "25 / 55 Dominion", "25 / 55 Dominion (Matches)"),
        ],
        "h_patch": "Official Balance Changes",
    },
}
PVP_GUIDE["ja"] = {
    **PVP_GUIDE["en"],
    "banner_title": "データ状態：2026年10月クローズドベータ実測（12/3 正式版後に更新）",
    "h_macro": "共通 PVP マクロ・操作の要点",
    "h_openings": "4 勢力の PvP ガイド",
    "h_matchups": "12 組み合わせ対策プラン（2026年10月ベータ）",
    "h_diff": "ベータ記憶 vs 11/30 製品版コスト差異",
    "h_patch": "公式バランス調整履歴",
}
PVP_GUIDE["ko"] = {
    **PVP_GUIDE["en"],
    "banner_title": "데이터 상태: 2026년 10월 클로즈 베타 실측(12/3 정식 출시 후 갱신)",
    "h_macro": "공통 PVP 매크로·단축키 핵심",
    "h_openings": "4 진영 PvP 가이드",
    "h_matchups": "12 매치업 초반 플랜 (2026년 10월 베타)",
    "h_diff": "베타 기록 vs 11/30 출시 비용 차이",
    "h_patch": "공식 밸런스 패치 기록",
}


def render_competitive(locale: str, data: dict | None = None) -> tuple[str, str]:
    """Competitive PVP guide + balance table + sources note. data overrides content/unit-changes.json."""
    copy = OFFICIAL_COPY[locale]
    heads = "".join(f"<th>{esc(name)}</th>" for name in copy["unit_cols"])
    span = len(copy["unit_cols"])
    is_custom_sample = data is not None
    if data is None:
        changes = json.loads((CONTENT / "unit-changes.json").read_text(encoding="utf-8"))
    else:
        changes = data
    ledger = new_source_ledger()
    rows = changes.get("rows") or []
    if rows:
        body_rows = []
        for row in rows:
            cells = "".join(
                f"<td>{cite_inline(str(row.get(key) or ''), ledger)}</td>"
                for key in ("unit", "faction", "patch_at", "verdict", "summary", "source")
            )
            body_rows.append(f"<tr>{cells}</tr>")
        table = (
            f'<div class="table-wrap"><table><thead><tr>{heads}</tr></thead>'
            f"<tbody>{''.join(body_rows)}</tbody></table></div>"
        )
    else:
        table = (
            f'<div class="table-wrap"><table><thead><tr>{heads}</tr></thead>'
            f'<tbody><tr><td colspan="{span}">{esc(copy["empty_units"])}</td></tr></tbody></table></div>'
        )
    third_rows = changes.get("third_party") or []
    counter_rows = changes.get("counters") or []

    def bits(*parts: str) -> str:
        return " ".join(part for part in parts if part)

    if third_rows:
        third_html = "<ul>" + "".join(
            "<li>"
            + bits(
                cite_inline(str(row.get("source_name") or ""), ledger),
                ledger_cite(ledger, str(row.get("url") or "")),
                cite_inline(str(row.get("note") or ""), ledger),
            )
            + "</li>"
            for row in third_rows
        ) + "</ul>"
    else:
        third_html = f"<p>{esc(copy['third_note'])}</p>"
    if counter_rows:
        counter_html = "<ul>" + "".join(
            "<li>"
            + bits(
                cite_inline(str(row.get("note") or ""), ledger),
                ledger_cite(ledger, str(row.get("url") or "")),
            )
            + "</li>"
            for row in counter_rows
        ) + "</ul>"
    else:
        counter_html = f"<p>{esc(copy['counter_note'])}</p>"

    if is_custom_sample:
        html_body = (
            f"{table}"
            f"<h2>{esc(copy['third'])}</h2>{third_html}"
            f"<h2>{esc(copy['counter'])}</h2>{counter_html}"
        )
        return html_body, sources_note_html(ledger["sources"], locale)

    g = PVP_GUIDE.get(locale, PVP_GUIDE["en"])
    ib = f"{BASE}/assets/icons"
    crests = {k: f"{ib}/pvp/crest_{k}.png" for k in ("spm", "ork", "nec", "adm")}
    is_zh = locale in ("zh-Hant", "zh-Hans")

    def t_zh(hant: str, hans: str, en_s: str) -> str:
        if locale == "zh-Hant": return hant
        if locale == "zh-Hans": return hans
        return en_s

    banner = (
        f'<div class="pvp-banner">'
        f'<p class="pvp-banner-title">{esc(g["banner_title"])}</p>'
        f'<p>{esc(g["banner_body"])}</p>'
        f"</div>"
    )

    # 1. Macro Rules + 11/30 Economy Dashboard + Visual Keycap Hotkeys
    macro_items = "".join(
        f'<div class="pvp-rule"><span class="pvp-rule-no">{i:02d}</span><div>{esc(x)}</div></div>'
        for i, x in enumerate(g["macro"], 1)
    )
    eco_cells = [
        (t_zh("初始徵用 / 能源", "初始征用 / 能源", "Start Req / Power"), "400 Req / 10 P"),
        (t_zh("初始 Waaagh! / Dom", "初始 Waaagh! / Dom", "Start Waaagh! / Dom"), "10 W / 20 Dom"),
        (t_zh("基礎每秒收入", "基础每秒收入", "Base Income / sec"), "5.17 Req · 0.25 P"),
        (t_zh("聽點 I / II / III", "听点 I / II / III", "Outpost I / II / III"), "2.17 / 3.25 / 4.33/s"),
        (t_zh("單一 Power Node", "单一 Power Node", "Single Power Node"), "+0.25 Power / s"),
        (t_zh("人口上限（預設/6人）", "人口上限（默认/6人）", "Pop Cap (Std / 6P)"), "200 / 180 Pop"),
    ]
    eco_html = (
        f'<div class="pvp-subhead">{esc(t_zh("11/30 Skirmish / 多人標準開局經濟與人口", "11/30 Skirmish / 多人标准开局经济与人口", "Nov 30 Skirmish / MP Standard Economy & Pop Cap"))}</div>'
        f'<div class="pvp-eco-grid">'
        + "".join(f'<div class="pvp-eco-cell"><span>{esc(k)}</span><strong>{esc(v)}</strong></div>' for k, v in eco_cells)
        + "</div>"
    )
    kbd_html = (
        f'<div class="pvp-kbd-grid">'
        f'<div class="pvp-kbd-card"><kbd>R</kbd><div><strong>{esc(t_zh("撤退 Retreat", "撤退 Retreat", "Retreat"))}</strong><span>{esc(t_zh("連按兩次啟動衝刺加速", "连按两次启动冲刺加速", "Double-tap to sprint"))}</span></div></div>'
        f'<div class="pvp-kbd-card"><kbd>Backspace</kbd><div><strong>{esc(t_zh("瞬返基地 HQ", "瞬返基地 HQ", "Jump to HQ"))}</strong><span>{esc(t_zh("鏡頭一秒拉回主堡", "镜头一秒拉回主堡", "Snap camera back to HQ"))}</span></div></div>'
        f'<div class="pvp-kbd-card"><kbd>Y</kbd><div><strong>{esc(t_zh("攻擊移動 Attack-Move", "攻击移动 Attack-Move", "Attack-Move"))}</strong><span>{esc(t_zh("行軍自動接戰防白跑", "行军自动接战防白跑", "Auto-engage while moving"))}</span></div></div>'
        f"</div>"
    )
    macro_section = f'<div class="pvp-rule-grid">{macro_items}</div>{eco_html}{kbd_html}'

    # Faction openings live on the four standalone PvP pages.
    openings_html = pvp_portal_html(locale)

    # 3. Interactive 12-Matchup Picker + 12-Row Table Toggle!
    SHORT_BY_PREFIX = {"SM": "spm", "Orks": "ork", "Necrons": "nec", "AdMech": "adm"}
    F_NAME_SHORT = {
        "spm": t_zh("星際戰士 Space Marines", "星际战士 Space Marines", "Space Marines"),
        "ork": t_zh("歐克獸人 Orks", "欧克兽人 Orks", "Orks"),
        "nec": t_zh("太空死靈 Necrons", "太空死灵 Necrons", "Necrons"),
        "adm": t_zh("機械修會 AdMech", "机械修会 AdMech", "Adeptus Mechanicus"),
    }
    KEY_UNITS = {
        ("spm", "ork"): [("spm-infiltrator", "Infiltrators", "350R · 1100 HP"), ("spm-outrider", "Outriders", "450R 15P · 1950 HP"), ("ezrael", "Chaplain Ezrael", "550R 40P · 1600 HP")],
        ("spm", "nec"): [("spm-bladeguard", "Bladeguard", "500R 20P · 2400 HP"), ("spm-terminator", "Terminators", "Assault Cannon"), ("spm-eradicator", "Eradicators", "450R 30P · 1800 HP")],
        ("spm", "adm"): [("spm-outrider", "Outriders", "450R 15P · Raid"), ("spm-infiltrator", "Infiltrators", "350R · Stealth"), ("spm-bladeguard", "Bladeguard", "500R 20P · Breach")],
        ("ork", "spm"): [("ork-squighog-boyz", "Squighog Riders", "250R 20P · 1500 HP"), ("ork-beast-snagga-boyz", "Beast Snagga Boyz", "150R 15P · 3000 HP"), ("ork-beastboss-squigosaur", "Beastboss (Squig)", "550R 40P 18W")],
        ("ork", "nec"): [("ork-bomb-squig", "Bomb Squigs", "50R 25P · Anti-Blob"), ("ork-beast-snagga-boyz", "Beast Snagga Boyz", "150R 15P · 3000 HP"), ("ork-gunwagon", "Gunwagon", "500R 70P 40W")],
        ("ork", "adm"): [("ork-stormboyz", "Stormboyz", "210R 5P · 2500 HP"), ("ork-squighog-boyz", "Squighog Riders", "250R 20P · 1500 HP"), ("ork-wurrboy", "Weirdboy", "~200R · AoE")],
        ("nec", "spm"): [("scarabs", "Scarabs", "6 Dom · Tie-up"), ("nec-immortals", "Immortals", "20 Dom · 2000 HP"), ("deathmarks", "Deathmarks", "30 Dom · Sniper")],
        ("nec", "ork"): [("nec-lychguards", "Lychguard", "50 Dom · 2750 HP"), ("nec-wraiths", "Canoptek Wraiths", "55 Dom · 2400 HP"), ("thothmek", "Chronomancer", "45 Dom · 2000 HP")],
        ("nec", "adm"): [("nec-wraiths", "Canoptek Wraiths", "55 Dom · Dive"), ("canoptek-spyders", "Canoptek Spyders", "25 Dom · Pylon"), ("nec-immortals", "Immortals", "20 Dom · Push")],
        ("adm", "spm"): [("sek-ix-23", "Marshal Sek-Ix-23", "370R 30P · 1970 HP"), ("adm-skitarii-rangers", "Skitarii Rangers", "100R · Bunker"), ("adm-skorpius", "Skorpius", "620R 110P · 4200 HP")],
        ("adm", "ork"): [("adm-kastelan", "Kastelan Robots", "400R 50P · 2200 HP"), ("adm-kataphron-destroyers", "Destroyers", "190R 15P · 1800 HP"), ("sek-ix-23", "Marshal Sek-Ix-23", "370R 30P · Turret")],
        ("adm", "nec"): [("adm-electropriest", "Electro-Priests", "250R 20P · Burst"), ("adm-skorpius", "Skorpius", "620R 110P · 4200 HP"), ("adm-kastelan", "Kastelan Robots", "400R 50P · 2200 HP")],
    }
    m_payload = []
    m_rows_list = []
    for pair_str, beta_txt, off_txt in g["matchups"]:
        lhs, rhs = [s.strip() for s in pair_str.split("vs")]
        me_k, vs_k = SHORT_BY_PREFIX[lhs], SHORT_BY_PREFIX[rhs]
        ku = [{"img": f"{ib}/units/{uk}.jpg", "name": un, "stat": us} for uk, un, us in KEY_UNITS[(me_k, vs_k)]]
        m_payload.append({
            "me": me_k, "vs": vs_k,
            "meName": F_NAME_SHORT[me_k], "vsName": F_NAME_SHORT[vs_k],
            "meCrest": crests[me_k], "vsCrest": crests[vs_k],
            "beta": beta_txt, "official": off_txt, "units": ku,
        })
        m_rows_list.append(
            f'<tr data-m-pick="{me_k}:{vs_k}">'
            f'<td><button type="button" class="pvp-row-open">{esc(pair_str)}</button></td>'
            f"<td>{esc(beta_txt)}</td><td>{esc(off_txt)}</td></tr>"
        )
    m_head = "".join(f"<th>{esc(c)}</th>" for c in g["m_cols"])
    m_json = esc(json.dumps(m_payload, ensure_ascii=False))
    # Button text must not use .split()[0]: "Space Marines" / "Adeptus Mechanicus" become "Space" / "Adeptus".
    F_BTN = {
        "spm": t_zh("星際戰士", "星际战士", "SM"),
        "ork": t_zh("歐克獸人", "欧克兽人", "Orks"),
        "nec": t_zh("太空死靈", "太空死灵", "Necrons"),
        "adm": t_zh("機械修會", "机械修会", "AdMech"),
    }
    if locale == "ja":
        F_BTN = {"spm": "SM", "ork": "オルク", "nec": "ネクロン", "adm": "技術局"}
    elif locale == "ko":
        F_BTN = {"spm": "SM", "ork": "오크", "nec": "네크론", "adm": "메카니쿠스"}
    btn_me = "".join(
        f'<button type="button" class="pvp-mpick{" is-active" if k=="spm" else ""}" data-m-me="{k}" aria-pressed="{"true" if k=="spm" else "false"}"><img src="{crests[k]}" alt="" width="22" height="22">{esc(F_BTN[k])}</button>'
        for k in ("spm", "ork", "nec", "adm")
    )
    btn_vs = "".join(
        f'<button type="button" class="pvp-mpick{" is-active" if k=="ork" else ""}" data-m-vs="{k}"{" disabled" if k=="spm" else ""} aria-pressed="{"true" if k=="ork" else "false"}"><img src="{crests[k]}" alt="" width="22" height="22">{esc(F_BTN[k])}</button>'
        for k in ("spm", "ork", "nec", "adm")
    )
    first_m = m_payload[0]
    first_u = "".join(
        f'<div class="pvp-unit"><img src="{u["img"]}" alt="{esc(u["name"])}" width="48" height="48" loading="lazy"><div class="pvp-unit-meta"><strong>{esc(u["name"])}</strong><span class="pvp-unit-st">{esc(u["stat"])}</span></div></div>'
        for u in first_m["units"]
    )
    matchups_html = (
        f'<div class="pvp-matchup-widget" data-pvp-matchups data-matchups="{m_json}" '
        f'data-lbl-beta="{esc(t_zh("2026 年 10 月封測對局起步計劃", "2026 年 10 月封测对局起步计划", "Oct 2026 Closed Beta Plan"))}" '
        f'data-lbl-off="{esc(t_zh("官方開發者對敵核心原則", "官方开发者对敌核心原则", "Official Developer Counterplay"))}" '
        f'data-lbl-units="{esc(t_zh("本組對位關鍵單位（11/30 實測數據）", "本组对位关键单位（11/30 实测数据）", "Key Matchup Units (Nov 30 Stats)"))}">'
        f'<div class="pvp-m-bar">'
        f'<button type="button" class="pvp-mtab is-active" data-m-mode="card" aria-pressed="true">{esc(t_zh("互動對決選取器", "互动对决选取器", "Interactive Matchup Picker"))}</button>'
        f'<button type="button" class="pvp-mtab" data-m-mode="table" aria-pressed="false">{esc(t_zh("12 組總覽表", "12 组总览表", "Full 12-Matchup Table"))}</button>'
        f"</div>"
        f'<div class="pvp-m-card-pane" data-m-pane="card">'
        f'<div class="pvp-m-controls">'
        f'<div class="pvp-m-group" role="group" aria-labelledby="pvp-m-me-k"><span class="pvp-m-k" id="pvp-m-me-k">{esc(t_zh("我方陣營", "我方阵营", "My Faction"))}</span><div class="pvp-m-btns">{btn_me}</div></div>'
        f'<div class="pvp-m-group" role="group" aria-labelledby="pvp-m-vs-k"><span class="pvp-m-k" id="pvp-m-vs-k">{esc(t_zh("敵方陣營", "敌方阵营", "Enemy Faction"))}</span><div class="pvp-m-btns">{btn_vs}</div></div>'
        f"</div>"
        f'<div class="pvp-vs-stage" data-m-stage aria-live="polite">'
        f'<div class="pvp-vs-banner"><span class="pvp-vs-side"><img src="{first_m["meCrest"]}" alt="" width="36" height="36">{esc(first_m["meName"])}</span><strong class="pvp-vs-bolt">VS</strong><span class="pvp-vs-side">{esc(first_m["vsName"])}<img src="{first_m["vsCrest"]}" alt="" width="36" height="36"></span></div>'
        f'<div class="pvp-vs-cols">'
        f'<div class="pvp-vs-box is-beta"><h4>{esc(t_zh("2026 年 10 月封測對局起步計劃", "2026 年 10 月封测对局起步计划", "Oct 2026 Closed Beta Plan"))}</h4><p>{esc(first_m["beta"])}</p></div>'
        f'<div class="pvp-vs-box is-off"><h4>{esc(t_zh("官方開發者對敵核心原則", "官方开发者对敌核心原则", "Official Developer Counterplay"))}</h4><p>{esc(first_m["official"])}</p></div>'
        f"</div>"
        f'<div class="pvp-vs-uhead">{esc(t_zh("本組對位關鍵單位（11/30 實測數據）", "本组对位关键单位（11/30 实测数据）", "Key Matchup Units (Nov 30 Stats)"))}</div>'
        f'<div class="pvp-vs-units">{first_u}</div>'
        f"</div></div>"
        f'<div class="pvp-m-table-pane" data-m-pane="table" hidden>'
        f'<div class="table-wrap"><table><thead><tr>{m_head}</tr></thead><tbody>{"".join(m_rows_list)}</tbody></table></div>'
        f"</div></div>"
    )

    # 4. Visual Beta vs 11/30 Cost Delta Bars with 3D Unit Portraits
    DIFF_VISUAL = [
        ("ork-squighog-boyz", t_zh("史奎格野豬騎兵", "史奎格野猪骑兵", "Squighog Riders"), "Squighog Riders", "~180R + 20P", "250R + 20P (1500 HP)", 62, 92, "+39% Req", "nerf"),
        ("ork-beast-snagga-boyz", t_zh("野獸獵手小子", "野兽猎手小子", "Beast Snagga Boyz"), "Beast Snagga Boyz", "150 Req", "150R + 15P (3000 HP)", 55, 84, "+15 Power", "nerf"),
        ("spm-repulsor", t_zh("反重力處決者", "反重力处决者", "Repulsor Executioner"), "Repulsor Executioner", "8,000 HP", "9,500 HP (1000R/200P)", 76, 96, "+1,500 HP", "buff"),
        ("gorgutz", t_zh("戰爭老大戈古茲", "战争老大戈古兹", "Warboss Gorgutz"), "Warboss Gorgutz", "3,850 HP", "3,500 HP (400R/30P)", 92, 82, "-350 HP", "nerf"),
        ("ezrael", t_zh("牧師伊茲瑞爾", "牧师伊兹瑞尔", "Chaplain Ezrael"), "Chaplain Ezrael", "~550R + 45P", "550R + 40P (1600 HP)", 84, 74, "-5 Power", "buff"),
        ("sek-ix-23", t_zh("元帥 / 蜘蛛＆幽靈", "元帅 / 蜘蛛与幽灵", "Marshal & Spyders/Wraiths"), "Sek-Ix-23 · Necrons", "1970 HP · 25/55 Dom", "1970 HP · 25/55 Dom", 86, 86, t_zh("一致", "一致", "Matches"), "same"),
    ]
    diff_cards = []
    for uk, ucn, uen, bval, lval, bw, lw, delta, dcls in DIFF_VISUAL:
        diff_cards.append(
            f'<div class="pvp-diff-row">'
            f'<div class="pvp-diff-u"><img src="{ib}/units/{uk}.jpg" alt="{esc(uen)}" width="48" height="48" loading="lazy"><div><strong>{esc(ucn)}</strong><span>{esc(uen)}</span></div></div>'
            f'<div class="pvp-diff-bars">'
            f'<div class="pvp-dline"><span>{esc(t_zh("10月封測", "10月封测", "Oct Beta"))}</span><div class="pvp-dtrack"><div class="pvp-dfill is-beta" style="width:{bw}%"></div></div><b>{esc(bval)}</b></div>'
            f'<div class="pvp-dline"><span>{esc(t_zh("11/30實測", "11/30实测", "Nov 30"))}</span><div class="pvp-dtrack"><div class="pvp-dfill is-{dcls}" style="width:{lw}%"></div></div><b>{esc(lval)}</b></div>'
            f"</div>"
            f'<span class="pvp-dpill is-{dcls}">{esc(delta)}</span>'
            f"</div>"
        )
    diffs_html = f'<div class="pvp-diff-list">{"".join(diff_cards)}</div>'

    # 5. Veteran Impressions & Disagreement Grid
    h_tiers = t_zh("四族老手分級總覽與爭議焦點", "四阵营老手分级总览与争议焦点", "Closed Beta Veteran Impressions & Debates")
    TIERS = [
        ("space-marines", "spm", "Space Marines", "ezrael", "Chaplain Ezrael (S)",
         t_zh("BI 評 S：Outriders、Infiltrators、Eradicators、雷鷹中繼站。", "BI 评 S：Outriders、Infiltrators、Eradicators、雷鹰中继站。", "BI S-tier: Outriders, Infiltrators, Eradicators, Relay."),
         t_zh("分歧最大：Faraam 把 Bladeguard 評「Triple S」＋ Repulsor S，兩位老手無一個 SM 單位同時 S。", "分歧最大：Faraam 把 Bladeguard 评「Triple S」＋ Repulsor S，两位老手无一个 SM 单位同时 S。", "Major split: Faraam rates Bladeguard ('Triple S') & Repulsor S—zero shared SM S-tier.")),
        ("orks", "ork", "Orks", "ork-beastboss-squigosaur", "Beastboss on Squigosaur (S)",
         t_zh("BI 評 S：Squighog、Gunwagon、Beast Snagga Boyz、Weirdboy。", "BI 评 S：Squighog、Gunwagon、Beast Snagga Boyz、Weirdboy。", "BI S-tier: Squighog, Gunwagon, Beast Snagga Boyz, Weirdboy."),
         t_zh("爭議點：FluxyBOYS 質疑獸人步兵易崩；11/30 正式版野豬與野獸獵手雙雙加價，上市後待實測。", "争议点：FluxyBOYS 质疑兽人步兵易崩；11/30 正式版野猪与野兽猎手双双加价，上市后待实测。", "Debate: FluxyBOYS questioned Ork infantry durability; Nov 30 raised Squighog & Snagga costs.")),
        ("necrons", "nec", "Necrons", "thothmek", "Chronomancer Thothmek (A)",
         t_zh("BI 評 S：Wraith、Immortal、Spyder、Tomb Pylon、復活廊。", "BI 评 S：Wraith、Immortal、Spyder、Tomb Pylon、复活廊。", "BI S-tier: Wraith, Immortal, Spyder, Tomb Pylon, Gallery."),
         t_zh("全場唯一共識 S：Canoptek Wraiths 是 BlueInferno 與 Faraam 唯一共同評 S 的單位。", "全场唯一共识 S：Canoptek Wraiths 是 BlueInferno 与 Faraam 唯一共同评 S 的单位。", "Only consensus S-tier: Canoptek Wraiths is the sole unit both veterans rated S.")),
        ("adeptus-mechanicus", "adm", "Adeptus Mechanicus", "sek-ix-23", "Marshal Sek-Ix-23 (S)",
         t_zh("BI 評 S：Kastelan Robot、Skorpius Disintegrator、Emanatus 堡壘。", "BI 评 S：Kastelan Robot、Skorpius Disintegrator、Emanatus 堡垒。", "BI S-tier: Kastelan Robot, Skorpius Disintegrator, Emanatus."),
         t_zh("四族操作最複雜：掌握「用 Emanatus 堡壘取代白板 Relay 鋪網」後強度大幅提升。", "四阵营操作最复杂：掌握「用 Emanatus 堡垒取代白板 Relay 铺网」后强度大幅提升。", "Highest complexity: replacing bare Relay spam with Emanatus bunkers transforms economy.")),
    ]
    tiers_html = '<div class="pvp-tier-grid">' + "".join(
        f'<div class="pvp-tier-card faction-{fs}">'
        f'<div class="pvp-tier-head"><img src="{crests[sh]}" alt="" width="28" height="28"><h3>{esc(fn)}</h3></div>'
        f'<div class="pvp-tier-cmd"><img src="{ib}/units/{ck}.jpg" alt="{esc(cn)}" width="42" height="42" loading="lazy"><strong>{esc(cn)}</strong></div>'
        f'<p>{esc(sp)}</p><p class="pvp-tier-note">{esc(dn)}</p></div>'
        for fs, sh, fn, ck, cn, sp, dn in TIERS
    ) + "</div>"

    html_body = (
        f"{banner}"
        f'<h2 id="pvp-macro">{esc(g["h_macro"])}</h2>{macro_section}'
        f'<h2 id="pvp-openings">{esc(g["h_openings"])}</h2>{openings_html}'
        f'<h2 id="pvp-matchups">{esc(g["h_matchups"])}</h2>{matchups_html}'
        f'<h2 id="pvp-cost-diff">{esc(g["h_diff"])}</h2>{diffs_html}'
        f'<h2 id="pvp-tiers">{esc(h_tiers)}</h2>{tiers_html}'
        f'<h2 id="pvp-patches">{esc(g["h_patch"])}</h2>{table}'
        f'<h2 id="pvp-sources">{esc(copy["third"])}</h2>{third_html}'
        f'<h2 id="pvp-notes">{esc(copy["counter"])}</h2>{counter_html}'
    )
    return html_body, sources_note_html(ledger["sources"], locale)


FACTION_ORDER = ("space-marines", "orks", "adeptus-mechanicus", "necrons", "astra-militarum")
KIND_ORDER = ("commander", "unit", "mechanic")
MODE_ORDER = ("skirmish", "campaign-only", "last-stand")
GROUP_HUBS = {
    "start": "overview",
    "play": "gameplay-basics",
    "story": "campaign",
    "factions": "factions",
    "modes": "last-stand",
    "reference": "badge-legend",
}
FACTION_LABEL = {
    "space-marines": "Space Marines",
    "orks": "Orks",
    "adeptus-mechanicus": "Adeptus Mechanicus",
    "necrons": "Necrons",
    "astra-militarum": "Astra Militarum",
}
GUIDE_LINK = {
    "zh-Hant": "查看攻略頁",
    "zh-Hans": "查看攻略页",
    "en": "Open guide page",
    "ja": "攻略ページを見る",
    "ko": "공략 페이지 보기",
}
PATH_UI = {
    "zh-Hant": {
        "home": "首頁",
        "crumbs": "頁面路徑",
        "related": "相關頁面",
        "pager": "閱讀順序",
        "prev": "上一頁",
        "next": "下一頁",
    },
    "zh-Hans": {
        "home": "首页",
        "crumbs": "页面路径",
        "related": "相关页面",
        "pager": "阅读顺序",
        "prev": "上一页",
        "next": "下一页",
    },
    "en": {
        "home": "Home",
        "crumbs": "Breadcrumb",
        "related": "Related pages",
        "pager": "Learning path",
        "prev": "Previous",
        "next": "Next",
    },
    "ja": {
        "home": "ホーム",
        "crumbs": "ページ経路",
        "related": "関連ページ",
        "pager": "読む順",
        "prev": "前のページ",
        "next": "次のページ",
    },
    "ko": {
        "home": "홈",
        "crumbs": "경로",
        "related": "관련 페이지",
        "pager": "읽는 순서",
        "prev": "이전",
        "next": "다음",
    },
}
CODEX_UI = {
    "zh-Hant": {
        "title": "單位圖鑑",
        "intro": "收錄全 75 項資料（58 個對戰／戰役單位、12 位指揮官與原體、5 項派系核心機制）。可按派系、種類、模式（對戰可用／戰役限定／背水一戰）篩選或搜尋。",
        "filter_label": "篩選圖鑑",
        "faction_filter": "派系",
        "kind_filter": "種類",
        "mode_filter": "模式",
        "search": "搜尋名稱、建築或能力",
        "count": "顯示 {n} 項",
        "all": "全部",
        "empty": "沒有符合的條目。",
        "role": "定位",
        "abilities": "能力",
        "counter": "應對",
        "appears": "出現於",
        "related": "相關",
        "stat_building": "生產建築",
        "stat_hp": "人數 / 血量",
        "stat_cost": "造價",
        "kinds": {"commander": "指揮官", "unit": "單位", "mechanic": "機制"},
        "modes": {"skirmish": "對戰／小規模衝突", "campaign-only": "戰役限定", "last-stand": "背水一戰首發"},
        "mixed": "官方與第三方",
    },
    "zh-Hans": {
        "title": "单位图鉴",
        "intro": "收录全 75 项资料（58 个对战／战役单位、12 位指挥官与原体、5 项阵营核心机制）。可按阵营、种类、模式（对战可用／战役限定／背水一战）筛选或搜索。",
        "filter_label": "筛选图鉴",
        "faction_filter": "阵营",
        "kind_filter": "种类",
        "mode_filter": "模式",
        "search": "搜索名称、建筑或能力",
        "count": "显示 {n} 项",
        "all": "全部",
        "empty": "没有符合的条目。",
        "role": "定位",
        "abilities": "能力",
        "counter": "应对",
        "appears": "出现于",
        "related": "相关",
        "stat_building": "生产建筑",
        "stat_hp": "人数 / 血量",
        "stat_cost": "造价",
        "kinds": {"commander": "指挥官", "unit": "单位", "mechanic": "机制"},
        "modes": {"skirmish": "对战／小规模冲突", "campaign-only": "战役限定", "last-stand": "背水一战首发"},
        "mixed": "官方与第三方",
    },
    "en": {
        "title": "Unit codex",
        "intro": "Complete roster of 75 entries (58 Skirmish & Campaign units, 12 Commanders & Lion El'Jonson, and 5 core faction mechanics). Filter by faction, kind, or mode.",
        "filter_label": "Filter the codex",
        "faction_filter": "Faction",
        "kind_filter": "Kind",
        "mode_filter": "Mode",
        "search": "Search name, building, or ability",
        "count": "Showing {n}",
        "all": "All",
        "empty": "No matching entries.",
        "role": "Role",
        "abilities": "Abilities",
        "counter": "Counterplay",
        "appears": "Appears in",
        "related": "Related",
        "stat_building": "Building",
        "stat_hp": "Models / HP",
        "stat_cost": "Cost",
        "kinds": {"commander": "Commander", "unit": "Unit", "mechanic": "Mechanic"},
        "modes": {"skirmish": "Skirmish / MP", "campaign-only": "Campaign Only", "last-stand": "Last Stand"},
        "mixed": "Official and third-party",
    },
    "ja": {
        "title": "ユニット図鑑",
        "intro": "対戦用 64 ユニット＆指揮官、キャンペーン限定（ライオン・エル＝ジョンソン／帝国防衛軍）、主要システムを収録。勢力・種類・モードで絞り込み可能。",
        "filter_label": "図鑑を絞り込む",
        "faction_filter": "勢力",
        "kind_filter": "種類",
        "mode_filter": "モード",
        "search": "名前・建物・能力を検索",
        "count": "{n} 件",
        "all": "すべて",
        "empty": "一致する項目がありません。",
        "role": "役割",
        "abilities": "能力",
        "counter": "対処",
        "appears": "登場",
        "related": "関連",
        "stat_building": "生産建物",
        "stat_hp": "人数 / HP",
        "stat_cost": "コスト",
        "kinds": {"commander": "指揮官", "unit": "ユニット", "mechanic": "仕組み"},
        "modes": {"skirmish": "対戦・スカーミッシュ", "campaign-only": "キャンペーン限定", "last-stand": "ラストスタンド"},
        "mixed": "公式と第三者",
    },
    "ko": {
        "title": "유닛 도감",
        "intro": "대전용 64개 유닛·지휘관, 캠페인 전용(라이온 엘존슨·아스트라 밀리타룸), 핵심 메커니즘 수록. 진영·종류·모드별로 필터링할 수 있습니다.",
        "filter_label": "도감 거르기",
        "faction_filter": "진영",
        "kind_filter": "종류",
        "mode_filter": "모드",
        "search": "이름, 건물, 능력 검색",
        "count": "{n}개",
        "all": "전체",
        "empty": "맞는 항목이 없습니다.",
        "role": "역할",
        "abilities": "능력",
        "counter": "대응",
        "appears": "등장",
        "related": "관련",
        "stat_building": "생산 건물",
        "stat_hp": "모델 / HP",
        "stat_cost": "비용",
        "kinds": {"commander": "지휘관", "unit": "유닛", "mechanic": "메커니즘"},
        "modes": {"skirmish": "대전 / 스커미시", "campaign-only": "캠페인 전용", "last-stand": "라스트 스탠드"},
        "mixed": "공식과 제3자",
    },
}
_CODEX_PAYLOAD: dict | None = None
_RELATIONS_CACHE: dict | None = None


def codex_payload() -> dict:
    global _CODEX_PAYLOAD
    if _CODEX_PAYLOAD is None:
        data = json.loads((CONTENT / "codex.json").read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
            raise SystemExit("content/codex.json must be an object with an entries list")
        _CODEX_PAYLOAD = data
    return _CODEX_PAYLOAD


def load_codex() -> list[dict]:
    entries = codex_payload()["entries"]
    seen: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict) or not entry.get("id") or not entry.get("name"):
            raise SystemExit("codex entry needs id and name")
        if not entry.get("kind") or not entry.get("faction"):
            raise SystemExit(f"codex entry needs kind and faction: {entry.get('id')}")
        eid = str(entry["id"])
        if eid in seen:
            raise SystemExit(f"duplicate codex id: {eid}")
        seen.add(eid)
    return entries


def load_relations() -> dict:
    global _RELATIONS_CACHE
    if _RELATIONS_CACHE is None:
        data = json.loads((CONTENT / "relations.json").read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise SystemExit("content/relations.json must be an object")
        for key in ("dow4", "archive"):
            table = data.get(key) or {}
            if not isinstance(table, dict):
                raise SystemExit(f"content/relations.json {key} must be an object")
        _RELATIONS_CACHE = data
    return _RELATIONS_CACHE


def loc_field(value: object, locale: str) -> tuple[object, str]:
    """Return (value, borrowed locale). borrowed is '' when the locale has its own text."""
    if not isinstance(value, dict):
        return value, ""
    own = value.get(locale)
    if own not in (None, "", []):
        return own, ""
    for loc in (DEFAULT, "en", *LOCALES):
        fallback = value.get(loc)
        if fallback not in (None, "", []):
            return fallback, loc
    return "", ""


def text_bits(value: object, locale: str) -> tuple[str, str]:
    found, borrowed = loc_field(value, locale)
    if isinstance(found, list):
        found = " ".join(str(part).strip() for part in found if str(part).strip())
    return str(found or "").strip(), borrowed


def borrowed_tag(locale: str, borrowed: str) -> str:
    if borrowed == "zh-Hant" and locale != "zh-Hant":
        return f' <span class="lang-tag">{esc(UI[locale]["zh_tag"])}</span>'
    return ""


def faction_label(locale: str, faction: str) -> str:
    return FACTION_LABEL.get(faction) or faction


def kind_label(locale: str, kind: str) -> str:
    return CODEX_UI[locale]["kinds"].get(kind) or kind


def badge_bits(locale: str, badge: str) -> tuple[str, str]:
    if badge in KICK:
        return KICK[badge][locale], badge
    if badge == "mixed":
        return CODEX_UI[locale]["mixed"], "mixed"
    return badge, "note"


def source_url(item: object) -> str:
    if isinstance(item, str):
        return item.strip()
    if isinstance(item, dict):
        return str(item.get("url") or item.get("href") or "").strip()
    return ""


def fold_query(*parts: str) -> str:
    blob = URL_FIND.sub(" ", " ".join(part for part in parts if part))
    return re.sub(r"\s+", " ", blob).strip().casefold()


def search_blob(*parts: str) -> str:
    blob = URL_FIND.sub(" ", " ".join(part for part in parts if part))
    return re.sub(r"\s+", " ", blob).strip()


def linked_href(locale: str, kind: str, slug: str, pages: dict, archive: dict) -> str:
    page, _, frag = str(slug).partition("#")
    suffix = f"#{frag}" if frag else ""
    if kind == "archive":
        if page not in archive:
            raise SystemExit(f"missing archive target: {page}")
        return archive_url(page) + suffix
    if kind == "dow4":
        if page not in pages.get(locale, {}) and page != "units-codex":
            raise SystemExit(f"missing page target: {locale}:{page}")
        return page_url(locale, page) + suffix
    raise SystemExit(f"unknown link kind: {kind}")


def chip_href(locale: str, raw: object, pages: dict, archive: dict, codex_ids: set[str]) -> str:
    if isinstance(raw, dict):
        kind = raw.get("kind")
        slug = raw.get("slug") or raw.get("id") or ""
        if kind in ("dow4", "archive"):
            return linked_href(locale, str(kind), str(slug), pages, archive)
        raw = slug
    slug = str(raw or "")
    page, _, frag = slug.partition("#")
    suffix = f"#{frag}" if frag else ""
    if not page:
        raise SystemExit("codex related slug is empty")
    if page in pages.get(locale, {}) or page == "units-codex":
        return page_url(locale, page) + suffix
    if page in archive:
        return archive_url(page) + suffix
    if page in codex_ids:
        return page_url(locale, "units-codex") + "#unit-" + page
    raise SystemExit(f"codex related slug not found: {slug}")


def chip_label(locale: str, raw: object, pages: dict, archive: dict, entries_by_id: dict[str, dict]) -> str:
    if isinstance(raw, dict) and raw.get("label"):
        text, _borrowed = text_bits(raw.get("label"), locale)
        if text:
            return text
        raw = raw.get("slug") or raw.get("id") or ""
    elif isinstance(raw, dict):
        raw = raw.get("slug") or raw.get("id") or ""
    slug = str(raw or "").split("#", 1)[0]
    page = pages.get(locale, {}).get(slug)
    if page:
        return str(page.get("title") or slug)
    if slug == "units-codex":
        return CODEX_UI[locale]["title"]
    if slug in archive:
        return str(archive[slug].get("title") or slug)
    if slug in entries_by_id:
        text, _borrowed = text_bits(entries_by_id[slug].get("name"), locale)
        return text or slug
    return slug


def codex_record(entry: dict, locale: str) -> tuple[str, list[str], str]:
    title, _borrowed = text_bits(entry.get("name"), locale)
    title = title or str(entry.get("id") or "")
    faction = faction_label(locale, str(entry.get("faction") or ""))
    kind = kind_label(locale, str(entry.get("kind") or ""))
    parts = [title, faction, kind, str(entry.get("id") or "")]
    for key in ("subfaction", "role", "counterplay"):
        text, _borrowed = text_bits(entry.get(key), locale)
        if text:
            parts.append(text)
    abilities, _borrowed = loc_field(entry.get("abilities"), locale)
    if isinstance(abilities, list):
        for item in abilities:
            text, _item_borrowed = text_bits(item, locale) if isinstance(item, dict) else (str(item).strip(), "")
            if text:
                parts.append(text)
    elif abilities:
        parts.append(str(abilities))
    return title, [faction] if faction else [], search_blob(*parts)


def render_codex(
    locale: str,
    pages: dict,
    archive: dict,
    data: list[dict] | None = None,
) -> tuple[str, str, list[tuple[str, str]], str]:
    """Localized codex page body, sources note, faction h2s, and plain text."""
    ui = CODEX_UI[locale]
    entries = data if data is not None else load_codex()
    if not isinstance(entries, list):
        raise SystemExit("codex entries must be a list")
    seen: set[str] = set()
    for entry in entries:
        eid = str(entry.get("id") or "")
        if not eid or eid in seen:
            raise SystemExit(f"codex entry id missing or duplicate: {eid}")
        seen.add(eid)
    entries_by_id = {str(entry["id"]): entry for entry in entries}
    ledger = new_source_ledger()

    def sort_key(entry: dict) -> tuple:
        kind = str(entry.get("kind") or "")
        rank = KIND_ORDER.index(kind) if kind in KIND_ORDER else len(KIND_ORDER)
        name, _borrowed = text_bits(entry.get("name"), locale)
        return (rank, name.casefold(), str(entry["id"]))

    grouped: dict[str, list[dict]] = {}
    for entry in sorted(entries, key=sort_key):
        grouped.setdefault(str(entry.get("faction") or "other"), []).append(entry)
    order = [key for key in FACTION_ORDER if key in grouped]
    order += sorted(key for key in grouped if key not in FACTION_ORDER)
    h2s = [(key, faction_label(locale, key)) for key in order]

    def card_html(entry: dict) -> str:
        eid = str(entry["id"])
        faction = str(entry.get("faction") or "")
        kind = str(entry.get("kind") or "")
        name, name_borrowed = text_bits(entry.get("name"), locale)
        sub, sub_borrowed = text_bits(entry.get("subfaction"), locale)
        role, role_borrowed = text_bits(entry.get("role"), locale)
        counter, counter_borrowed = text_bits(entry.get("counterplay"), locale)
        abilities, abilities_borrowed = loc_field(entry.get("abilities"), locale)
        ability_items = abilities if isinstance(abilities, list) else ([abilities] if abilities else [])
        query_parts = [eid, faction_label(locale, faction), kind_label(locale, kind), name, sub, role, counter]
        ability_html = []
        for item in ability_items:
            text, _item_borrowed = text_bits(item, locale) if isinstance(item, dict) else (str(item).strip(), "")
            if not text:
                continue
            query_parts.append(text)
            ability_html.append(f"<li>{cite_inline(text, ledger)}</li>")
        badge_text, badge_kind = badge_bits(locale, str(entry.get("badge") or ""))
        modes = [str(m) for m in (entry.get("modes") or []) if str(m)]
        mode_labels = ui.get("modes") or {}
        mode_pills = ""
        for m in MODE_ORDER:
            if m in modes and m in mode_labels:
                mode_pills += f'<span class="codex-mode-pill mode-{esc(m)}">{esc(mode_labels[m])}</span>'
                query_parts.append(mode_labels[m])
        pills = (
            f'<span class="codex-pill">{esc(kind_label(locale, kind))}</span>'
            + mode_pills
        )
        if badge_text:
            pills += badge_span(badge_text, badge_kind)
        img_rel = str(entry.get("image") or "").strip()
        portrait_html = ""
        if img_rel:
            portrait_html = (
                f'<div class="codex-portrait-wrap">'
                f'<img class="codex-portrait" src="{BASE}/{esc(img_rel.lstrip("/"))}" '
                f'alt="{esc(name or eid)}" loading="lazy" width="88" height="88"></div>'
            )
        sub_html = f'<p class="codex-sub">{cite_inline(sub, ledger)}{borrowed_tag(locale, sub_borrowed)}</p>' if sub else ""
        head_meta = (
            f'<div class="codex-head-meta">'
            f'<p class="codex-pills">{pills}</p>'
            f'<h3 class="codex-name">{cite_inline(name, ledger) if name else esc(eid)}{borrowed_tag(locale, name_borrowed)}</h3>'
            f'{sub_html}'
            f'</div>'
        )
        blocks = [f'<div class="codex-hero{" has-portrait" if portrait_html else ""}">{portrait_html}{head_meta}</div>']
        stats = entry.get("stats") if isinstance(entry.get("stats"), dict) else None
        if stats:
            s_cells = []
            for skey, ukey in (("building", "stat_building"), ("hp", "stat_hp"), ("cost", "stat_cost")):
                val = str(stats.get(skey) or "").strip()
                if val:
                    query_parts.append(val)
                    s_cells.append(f'<div class="codex-stat"><span class="codex-stat-k">{esc(ui[ukey])}</span><strong class="codex-stat-v">{esc(val)}</strong></div>')
            if s_cells:
                blocks.append(f'<div class="codex-stats">{"".join(s_cells)}</div>')
        if role:
            blocks.append(
                f'<p class="codex-role"><span class="codex-k">{esc(ui["role"])}</span> '
                f'{cite_inline(role, ledger)}{borrowed_tag(locale, role_borrowed)}</p>'
            )
        if ability_html:
            blocks.append(
                f'<div class="codex-abilities"><p class="codex-k">{esc(ui["abilities"])}</p>'
                f'<ul>{"".join(ability_html)}</ul>{borrowed_tag(locale, abilities_borrowed)}</div>'
            )
        if counter:
            blocks.append(
                f'<p class="codex-counter"><span class="codex-k">{esc(ui["counter"])}</span> '
                f'{cite_inline(counter, ledger)}{borrowed_tag(locale, counter_borrowed)}</p>'
            )
        appearances = entry.get("appearances") or []
        if appearances and not isinstance(appearances, list):
            raise SystemExit(f"codex appearances must be a list: {eid}")
        app_chips = []
        for app in appearances:
            if not isinstance(app, dict) or not app.get("slug") or app.get("kind") not in ("dow4", "archive"):
                raise SystemExit(f"codex appearance needs kind and slug: {eid}")
            label, label_borrowed = text_bits(app.get("label"), locale)
            href = linked_href(locale, str(app["kind"]), str(app["slug"]), pages, archive)
            extra = ""
            if app["kind"] == "archive" and locale != "zh-Hant":
                extra = f' <span class="lang-tag">{esc(UI[locale]["zh_tag"])}</span>'
            else:
                extra = borrowed_tag(locale, label_borrowed)
            app_chips.append(
                f'<li><a class="codex-chip" href="{esc(href)}">{esc(label or str(app["slug"]))}</a>{extra}</li>'
            )
            query_parts.append(label)
        if app_chips:
            blocks.append(
                f'<div class="codex-appearances"><p class="codex-k">{esc(ui["appears"])}</p>'
                f'<ul class="chip-row">{"".join(app_chips)}</ul></div>'
            )
        related = entry.get("related_slugs") or []
        if related and not isinstance(related, list):
            raise SystemExit(f"codex related_slugs must be a list: {eid}")
        rel_chips = []
        for raw in related:
            href = chip_href(locale, raw, pages, archive, seen)
            label = chip_label(locale, raw, pages, archive, entries_by_id)
            rel_chips.append(f'<li><a class="codex-chip" href="{esc(href)}">{esc(label)}</a></li>')
            query_parts.append(label)
        if rel_chips:
            blocks.append(
                f'<div class="codex-links"><p class="codex-k">{esc(ui["related"])}</p>'
                f'<ul class="chip-row">{"".join(rel_chips)}</ul></div>'
            )
        sources = entry.get("sources") or []
        if sources and not isinstance(sources, list):
            raise SystemExit(f"codex sources must be a list: {eid}")
        cites = []
        for item in sources:
            url = source_url(item)
            note, note_borrowed = ("", "")
            if isinstance(item, dict):
                note, note_borrowed = text_bits(item.get("note") or item.get("label") or "", locale)
            piece = " ".join(
                part
                for part in (
                    cite_inline(note, ledger) if note else "",
                    ledger_cite(ledger, url) if url else "",
                )
                if part
            )
            if piece:
                cites.append(piece + borrowed_tag(locale, note_borrowed))
        if cites:
            blocks.append(f'<p class="codex-cites">{" ".join(cites)}</p>')
        return (
            f'<article class="codex-card faction-{esc(faction)}" id="unit-{esc(eid)}" data-faction="{esc(faction)}" '
            f'data-kind="{esc(kind)}" data-modes="{esc(" ".join(modes))}" data-badge="{esc(str(entry.get("badge") or ""))}" '
            f'data-search="{esc(fold_query(*query_parts))}">'
            + "".join(blocks)
            + "</article>"
        )

    sections = []
    for faction in order:
        cards = "".join(card_html(entry) for entry in grouped[faction])
        sections.append(
            f'<section class="codex-faction" id="{esc(faction)}" data-faction="{esc(faction)}">'
            f"<h2>{esc(faction_label(locale, faction))}</h2>"
            f'<div class="codex-grid">{cards}</div></section>'
        )
    if not sections:
        sections.append('<div class="codex-grid"></div>')
    present_kinds = [kind for kind in KIND_ORDER if any(entry.get("kind") == kind for entry in entries)]
    for entry in entries:
        kind = str(entry.get("kind") or "")
        if kind and kind not in present_kinds:
            present_kinds.append(kind)

    def filter_buttons(attr: str, options: list[tuple[str, str]]) -> str:
        buttons = [
            f'<button type="button" class="filter-btn is-active" data-{attr}="all" aria-pressed="true">{esc(ui["all"])}</button>'
        ]
        buttons.extend(
            f'<button type="button" class="filter-btn" data-{attr}="{esc(value)}" aria-pressed="false">{esc(label)}</button>'
            for value, label in options
        )
        return "".join(buttons)

    present_modes = [m for m in MODE_ORDER if any(m in (entry.get("modes") or []) for entry in entries)]
    mode_row = ""
    if present_modes:
        mode_labels = ui.get("modes") or {}
        mode_row = (
            f'<div class="codex-filter-row" role="group" aria-label="{esc(ui["mode_filter"])}">'
            + filter_buttons("filter-mode", [(m, mode_labels.get(m, m)) for m in present_modes])
            + "</div>"
        )
    total = sum(len(rows) for rows in grouped.values())
    count_text = ui["count"].replace("{n}", str(total)).replace("{total}", str(total))
    filters = (
        f'<div class="codex-filters" data-codex-filters aria-label="{esc(ui["filter_label"])}">'
        f'<div class="codex-filter-row" role="group" aria-label="{esc(ui["faction_filter"])}">'
        + filter_buttons("filter-faction", [(key, faction_label(locale, key)) for key in order])
        + "</div>"
        f'<div class="codex-filter-row" role="group" aria-label="{esc(ui["kind_filter"])}">'
        + filter_buttons("filter-kind", [(kind, kind_label(locale, kind)) for kind in present_kinds])
        + "</div>"
        + mode_row
        + f'<label class="vh" for="codex-filter-q">{esc(ui["search"])}</label>'
        f'<input id="codex-filter-q" type="search" name="codex-q" autocomplete="off" enterkeyhint="search" '
        f'placeholder="{esc(ui["search"])}" aria-label="{esc(ui["search"])}">'
        f'<p class="codex-count" id="codex-count" data-codex-count data-template="{esc(ui["count"])}" '
        f'aria-live="polite">{esc(count_text)}</p></div>'
    )
    empty_hidden = " hidden" if total else ""
    html_body = (
        f'<p class="codex-intro">{esc(ui["intro"])}</p>'
        + filters
        + "".join(sections)
        + f'<p class="codex-empty"{empty_hidden}>{esc(ui["empty"])}</p>'
    )
    note = sources_note_html(ledger["sources"], locale) if ledger["sources"] else ""
    return html_body, note, h2s, plain_text(html_body)


def breadcrumb_group_href(locale: str, kind: str, slug: str) -> str:
    if kind in ("archive", "archive-index"):
        return f"{BASE}/{locale}/archive/"
    if slug in PVP_FACTION_SLUGS:
        return page_url(locale, "competitive")
    return page_url(locale, GROUP_HUBS.get(group_for(slug), "overview"))


def breadcrumbs_html(locale: str, crumb: str, title: str, kind: str, slug: str) -> str:
    ui = PATH_UI[locale]
    parts = [f'<a href="{page_url(locale, "index")}">{esc(ui["home"])}</a>']
    if crumb:
        parts.append(f'<a href="{breadcrumb_group_href(locale, kind, slug)}">{esc(crumb)}</a>')
    parts.append(f'<span aria-current="page">{esc(title)}</span>')
    return (
        f'<nav class="breadcrumbs" aria-label="{esc(ui["crumbs"])}">'
        + "".join(parts)
        + "</nav>"
    )


def related_html(
    locale: str,
    slug: str,
    kind: str,
    pages: dict,
    archive: dict,
    data: dict | None = None,
) -> str:
    if kind not in ("dow4", "archive"):
        return ""
    payload = data if data is not None else load_relations()
    table = payload.get(kind) or {}
    links = table.get(slug) or []
    if not links:
        return ""
    if not isinstance(links, list):
        raise SystemExit(f"relations {kind}:{slug} must be a list")
    ui = PATH_UI[locale]
    items = []
    for link in links:
        if not isinstance(link, dict) or link.get("kind") not in ("dow4", "archive") or not link.get("slug"):
            raise SystemExit(f"relations link needs kind and slug: {kind}:{slug}")
        href = linked_href(locale, str(link["kind"]), str(link["slug"]), pages, archive)
        if link["kind"] == "archive":
            title = archive[link["slug"]]["title"]
            kicker = UI[locale]["groups"]["archive"]
            tag = f' <span class="lang-tag">{esc(UI[locale]["zh_tag"])}</span>' if locale != "zh-Hant" else ""
        else:
            title = pages[locale][link["slug"]]["title"]
            kicker = UI[locale]["groups"].get(group_for(link["slug"]), "")
            tag = ""
        items.append(
            f'<a class="related-card" href="{esc(href)}">'
            f'<span class="related-group">{esc(kicker)}</span>'
            f'<span class="related-title">{esc(title)}</span>{tag}</a>'
        )
    return (
        f'<section class="related-block" aria-labelledby="related-pages">'
        f'<h2 id="related-pages">{esc(ui["related"])}</h2>'
        f'<div class="related-grid">{"".join(items)}</div></section>'
    )


def pager_html(locale: str, slug: str, pages: dict) -> str:
    if slug not in LEARNING_PATH:
        return ""
    index = LEARNING_PATH.index(slug)
    ui = PATH_UI[locale]
    parts = []
    if index:
        prev_slug = LEARNING_PATH[index - 1]
        parts.append(
            f'<a class="pager-prev" href="{page_url(locale, prev_slug)}" rel="prev">'
            f'<span class="pager-dir">{esc(ui["prev"])}</span>'
            f'<span class="pager-title">{esc(pages[locale][prev_slug]["title"])}</span></a>'
        )
    if index + 1 < len(LEARNING_PATH):
        next_slug = LEARNING_PATH[index + 1]
        parts.append(
            f'<a class="pager-next" href="{page_url(locale, next_slug)}" rel="next">'
            f'<span class="pager-dir">{esc(ui["next"])}</span>'
            f'<span class="pager-title">{esc(pages[locale][next_slug]["title"])}</span></a>'
        )
    if not parts:
        return ""
    return f'<nav class="pager" aria-label="{esc(ui["pager"])}">{"".join(parts)}</nav>'


def article_end(locale: str, slug: str, kind: str, pages: dict, archive: dict, sources_note: str) -> str:
    """Related cards sit immediately before the sources note. The pager follows that block."""
    related = related_html(locale, slug, kind, pages, archive)
    note = sources_note or ""
    pager = pager_html(locale, slug, pages)
    if note:
        return related + note + pager
    return related + pager


def codex_stamp() -> str:
    raw = str(codex_payload().get("updated") or codex_payload().get("opened") or "")
    return raw[:10] or "2026-12-01"


def official_updates_stamp() -> str:
    days: list[str] = []
    for item in load_patch_entries():
        raw = str(item.get("date") or item.get("at") or "").strip()
        day = raw[:10]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            days.append(day)
    return max(days) if days else "2026-12-01"


def attach_status_pages(pages: dict, archive: dict | None = None) -> None:
    if archive is None:
        archive = load_archive()
    stamp = codex_stamp()
    tech_stamp = tech_updated()
    updates_stamp = official_updates_stamp()
    for locale in LOCALES:
        updates_html, updates_note = render_official_updates(locale)
        from fieldnotes import fieldnotes, TEXT as duel_text
        comp_html, comp_note = render_competitive(locale)
        ledger = new_source_ledger(max([int(n) for n in re.findall(r'id="src-(\d+)"', comp_note)], default=0))
        duels = re.sub(r'<a href="(https://[^"]+)">([^<]+)</a>',
                       lambda m: m[2] + ledger_cite(ledger, m[1]), fieldnotes(locale))
        comp_html = duels + comp_html
        comp_note = extend_sources_note(comp_note, ledger["sources"], locale)
        pages[locale]["official-updates"] = {
            "title": OFFICIAL_COPY[locale]["page"],
            "updated": updates_stamp,
            "html": updates_html,
            "h2s": [],
            "plain": plain_text(updates_html),
            "sources_note": updates_note,
        }
        g = PVP_GUIDE.get(locale, PVP_GUIDE["en"])
        pages[locale]["competitive"] = {
            "title": OFFICIAL_COPY[locale]["comp"],
            "updated": "2026-12-01",
            "html": comp_html,
            "h2s": [
                ("pvp-decisions", duel_text[locale][0]),
                ("pvp-macro", g["h_macro"]),
                ("pvp-openings", g["h_openings"]),
                ("pvp-matchups", g["h_matchups"]),
                ("pvp-cost-diff", g["h_diff"]),
                ("pvp-tiers", "老手分級與爭議" if locale == "zh-Hant" else ("老手分级与争议" if locale == "zh-Hans" else "Veteran Tiers & Debates")),
                ("pvp-patches", g["h_patch"]),
            ],
            "plain": plain_text(comp_html),
            "sources_note": comp_note,
        }
        for faction_slug in PVP_FACTION_SLUGS:
            faction_html, faction_h2s, faction_title = render_pvp_faction(locale, faction_slug)
            pages[locale][faction_slug] = {
                "title": faction_title,
                "updated": "2026-12-02",
                "html": faction_html,
                "h2s": faction_h2s,
                "plain": plain_text(faction_html),
                "sources_note": "",
            }
        overview_html, overview_h2s, overview_title, overview_note = render_tech_overview(locale)
        pages[locale][TECH_OVERVIEW_SLUG] = {
            "title": overview_title,
            "updated": tech_stamp,
            "html": overview_html,
            "h2s": overview_h2s,
            "plain": plain_text(overview_html),
            "sources_note": overview_note,
        }
        for tech_slug in TECH_FACTION_SLUGS:
            tech_html, tech_h2s, tech_title, tech_note = render_tech_faction(locale, tech_slug)
            pages[locale][tech_slug] = {
                "title": tech_title,
                "updated": tech_stamp,
                "html": tech_html,
                "h2s": tech_h2s,
                "plain": plain_text(tech_html),
                "sources_note": tech_note,
            }
        codex_html, codex_note, codex_h2s, codex_plain = render_codex(locale, pages, archive)
        pages[locale]["units-codex"] = {
            "title": CODEX_UI[locale]["title"],
            "updated": stamp,
            "html": codex_html,
            "h2s": codex_h2s,
            "plain": codex_plain,
            "sources_note": codex_note,
        }


QUICK = {
    "zh-Hant": {
        "label": "先看這些",
        "cards": [
            ("gameplay-basics", "核心玩法", "資源點、佔領與基本節奏。"),
            ("factions", "派系", "各派系怎麼玩、差在哪。"),
            ("units-codex", "單位圖鑑", "指揮官、單位與機制。"),
            ("campaign", "戰役", "推薦順序與關卡安排。"),
            ("last-stand", "背水一戰", "合作生存模式。"),
            ("controls", "操作與熱鍵", "鏡頭、編隊與常用按鍵。"),
            ("official-updates", "官方更新", "Steam 公告與版本日誌。"),
            ("system-reqs", "系統需求", "官方最低與建議配置。"),
        ],
    },
    "zh-Hans": {
        "label": "先看这些",
        "cards": [
            ("gameplay-basics", "核心玩法", "资源点、占领与基本节奏。"),
            ("factions", "阵营", "各阵营怎么玩、差在哪。"),
            ("units-codex", "单位图鉴", "指挥官、单位与机制。"),
            ("campaign", "战役", "推荐顺序与关卡安排。"),
            ("last-stand", "背水一战", "合作生存模式。"),
            ("controls", "操作与热键", "镜头、编队与常用按键。"),
            ("official-updates", "官方更新", "Steam 公告与版本日志。"),
            ("system-reqs", "系统需求", "官方最低与建议配置。"),
        ],
    },
    "en": {
        "label": "Start here",
        "cards": [
            ("gameplay-basics", "How to play", "Resource points, capture, and the basic loop."),
            ("factions", "Factions", "What each faction plays like."),
            ("units-codex", "Unit codex", "Commanders, units, and mechanics."),
            ("campaign", "Campaign", "Suggested order and how missions are set up."),
            ("last-stand", "Last Stand", "The co-op survival mode."),
            ("controls", "Controls & hotkeys", "Camera, control groups, and keybindings."),
            ("official-updates", "Official updates", "Steam news and patch notes."),
            ("system-reqs", "System requirements", "Official minimum and recommended specs."),
        ],
    },
    "ja": {
        "label": "まずここから",
        "cards": [
            ("gameplay-basics", "遊び方", "資源ポイント、確保、基本の流れ。"),
            ("factions", "勢力", "各勢力の違い。"),
            ("units-codex", "ユニット図鑑", "指揮官、ユニット、仕組み。"),
            ("campaign", "キャンペーン", "推奨順とミッション構成。"),
            ("last-stand", "Last Stand", "協力サバイバル。"),
            ("controls", "操作とキー設定", "カメラ、グループ指定、主要操作。"),
            ("official-updates", "公式更新", "Steam の発表と更新ログ。"),
            ("system-reqs", "動作環境", "公式の最低・推奨スペック。"),
        ],
    },
    "ko": {
        "label": "먼저 볼 곳",
        "cards": [
            ("gameplay-basics", "플레이", "자원 지점, 점령, 기본 흐름."),
            ("factions", "진영", "진영별 차이."),
            ("units-codex", "유닛 도감", "지휘관, 유닛, 메커니즘."),
            ("campaign", "캠페인", "권장 순서와 임무 구성."),
            ("last-stand", "라스트 스탠드", "협동 생존 모드."),
            ("controls", "조작 및 단축키", "카메라, 부대 지정, 기본 조작."),
            ("official-updates", "공식 업데이트", "Steam 공지와 패치 노트."),
            ("system-reqs", "시스템 요구 사항", "공식 최소·권장 사양."),
        ],
    },
}


SEARCH_TEXT_LIMIT = 20000


def _section_inner(html: str, start: int) -> str:
    """Inner HTML of the <section> whose opening tag ends at start."""
    depth = 1
    i = start
    while i < len(html) and depth:
        nxt_open = html.find("<section", i)
        nxt_close = html.find("</section>", i)
        if nxt_close == -1:
            return html[start:]
        if nxt_open != -1 and nxt_open < nxt_close:
            depth += 1
            i = nxt_open + 8
            continue
        depth -= 1
        if depth == 0:
            return html[start:nxt_close]
        i = nxt_close + len("</section>")
    return html[start:]


def search_section_slices(html: str, h2s: list[tuple[str, str]]) -> list[tuple[str, str, str]]:
    """(anchor, heading, plain) for the lead-in and each listed section id."""
    if not html or not h2s:
        return []
    found: list[tuple[int, str, str]] = []
    for hid, title in h2s:
        match = re.search(rf'<section\b[^>]*\bid="{re.escape(hid)}"', html)
        if match:
            found.append((match.start(), hid, title))
    if not found:
        return []
    found.sort()
    slices: list[tuple[str, str, str]] = []
    intro = plain_text(html[: found[0][0]])
    if intro:
        slices.append(("", "", intro))
    for start, hid, title in found:
        open_end = html.find(">", start)
        if open_end == -1:
            continue
        piece = plain_text(_section_inner(html, open_end + 1))
        if piece:
            slices.append((hid, title, piece))
    return slices


def chunk_search_text(text: str, limit: int) -> list[str]:
    text = text.strip()
    if not text:
        return []
    if len(text) <= limit:
        return [text]
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + limit)
        if end < len(text):
            cut = text.rfind(" ", start + max(0, limit // 2), end)
            if cut == -1:
                cut = text.rfind("\n", start + max(0, limit // 2), end)
            if cut > start:
                end = cut
        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(text):
            break
        nxt = max(end - 80, start + 1)
        start = nxt if nxt > start else start + 1
    return chunks


def quick_grid(locale: str) -> str:
    spec = QUICK[locale]
    cards = "".join(
        f'<a class="quick-card" href="{page_url(locale, slug)}">'
        f'<span class="quick-label">{esc(label)}</span>'
        f'<span class="quick-desc">{esc(desc)}</span></a>'
        for slug, label, desc in spec["cards"]
    )
    return f'<nav class="quick-grid" aria-label="{esc(spec["label"])}">{cards}</nav>'


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    (DIST / "assets").mkdir()
    shutil.copy(SRC / "site.css", DIST / "assets" / "site.css")
    shutil.copy(SRC / "orbit.webp", DIST / "assets" / "orbit.webp")
    shutil.copy(SRC / "site.js", DIST / "assets" / "site.js")
    shutil.copy(SRC / "favicon.svg", DIST / "assets" / "favicon.svg")
    if (SRC / "painter").exists():
        shutil.copytree(SRC / "painter", DIST / "assets" / "painter")
    if (SRC / "icons").exists():
        shutil.copytree(SRC / "icons", DIST / "assets" / "icons")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")

    global PAGE_TITLES
    PAGE_TITLES = load_page_titles()
    pages, index_bits = load_dow4()
    archive = load_archive()
    attach_status_pages(pages, archive)
    for locale in LOCALES:
        slugs = set(pages[locale])
        if slugs != set(pages[DEFAULT]):
            missing = set(pages[DEFAULT]) ^ slugs
            raise SystemExit(f"Locale {locale} slug mismatch: {missing}")

    records: list[dict] = []
    by_locale: dict[str, list[dict]] = {loc: [] for loc in LOCALES}
    sitemap: list[str] = []
    seen_sitemap: set[str] = set()

    def remember(
        locale: str,
        title: str,
        url: str,
        headings: list[str],
        text: str,
        group: str,
        index_only: bool = False,
        sections: list[tuple[str, str, str]] | None = None,
    ) -> None:
        pieces: list[tuple[str, str, list[str], str, str]] = []
        over = len(text) > SEARCH_TEXT_LIMIT
        slices = list(sections) if over and sections else []
        if over and not slices:
            slices = [("", "", text)]
        if over and slices:
            for hid, sec_title, piece in slices:
                shown = sec_title or title
                piece_url = f"{url}#{hid}" if hid else url
                heads = [sec_title] if sec_title else list(headings)
                prefix = f"{title}\n" if shown != title else ""
                room = SEARCH_TEXT_LIMIT - len(prefix)
                if room < 1000:
                    prefix = ""
                    room = SEARCH_TEXT_LIMIT
                for chunk in chunk_search_text(piece, room):
                    pieces.append((shown, piece_url, heads, (prefix + chunk)[:SEARCH_TEXT_LIMIT], title if shown != title else ""))
        if not pieces:
            pieces.append((title, url, list(headings), text[:SEARCH_TEXT_LIMIT], ""))
        split = len(pieces) > 1
        for piece_title, piece_url, piece_heads, piece_text, page_label in pieces:
            record = {
                "locale": locale,
                "title": piece_title,
                "url": piece_url,
                "headings": piece_heads,
                "text": piece_text,
                "group": group,
            }
            if split:
                record["split"] = True
                record["cluster"] = url
            if page_label:
                record["page"] = page_label
            records.append(record)
            by_locale[locale].append(record)
            if not index_only:
                loc = abs_url(piece_url.split("#", 1)[0])
                if loc not in seen_sitemap:
                    seen_sitemap.add(loc)
                    sitemap.append(loc)

    for locale in LOCALES:
        ui = UI[locale]
        disclaimer = pages[locale]["disclaimer"]["html"]
        foot = footer(locale, disclaimer)
        top = banner(locale, disclaimer)

        # Home
        bits = index_bits[locale]
        menu = accordion(locale, "index", "home", "home", pages, index_bits, archive)
        home_body = (
            top
            + f'<div class="wrap home-wrap"><header class="hero">'
            + f'<p class="eyebrow">K R T S &nbsp; / &nbsp; {label(locale,0)}</p>'
            + f'<h1>{esc(bits["title"])}</h1>'
            + f'<div class="lede prose">{bits["intro"]}</div></header>'
            + board(locale, page_url)
            + f'<h2 class="atlas-tools">{label(locale,19)}</h2>'
            + quick_grid(locale)
            + official_panel(locale)
            + menu
            + render_updates(locale, pages, archive)
            + bits.get("sources_note", "")
            + "</div>"
            + foot
        )
        doc_title = f'{ui["wordmark"]} · {bits["title"]}'
        write(
            f"{locale}/index.html",
            shell(locale, doc_title, desc_from(bits["intro"]), abs_url(page_url(locale, "index")), home_body, "index", "home", True),
        )
        remember(locale, bits["title"], page_url(locale, "index"), [], pages[locale]["index"]["plain"], ui["groups"]["start"])

        for slug, page in pages[locale].items():
            if slug in ("index",):
                continue
            group = group_for(slug)
            side = accordion(locale, slug, "dow4", "side", pages, index_bits, archive)
            drawer = (
                f'<div id="drawer" class="drawer" hidden>'
                f'<div class="drawer-backdrop" data-close></div>'
                f'<div class="drawer-panel" role="dialog" aria-modal="true" aria-label="{esc(ui["menu"])}">'
                f'<button type="button" class="drawer-close" data-close>{esc(ui["close"])}</button>'
                + accordion(locale, slug, "dow4", "draw", pages, index_bits, archive)
                + "</div></div>"
            )
            crumb = ui["groups"].get(group, "")
            inbox_html = ""
            painter_html = ""
            page_h2s = list(page["h2s"])
            page_plain = page["plain"]
            sources_note = page.get("sources_note", "")
            search_html = page.get("html") or ""
            guide = ""
            if slug == "campaign":
                from chronicle import chronicle
                ledger = new_source_ledger(max_src_number(sources_note))
                guide = re.sub(r'<a href="(https://[^"]+)"[^>]*>(.*?)</a>',
                               lambda m: m[2] + ledger_cite(ledger, m[1]), chronicle(locale))
                sources_note = extend_sources_note(sources_note, ledger["sources"], locale)
                public = guide.partition("<details")[0]
                title = plain_text(public.split("</h2>", 1)[0]).strip()
                page_h2s.insert(0, ("chronicle-title", title))
                search_html = public + search_html
                page_plain = plain_text(public) + " " + page_plain
            if slug == "not-yet-confirmed":
                inbox_html, sources_note = render_inbox(locale, sources_note)
                if inbox_html:
                    search_html += inbox_html
                    page_h2s.append(("inbox", INBOX_UI[locale]["title"]))
                    page_plain = f"{page_plain} {plain_text(inbox_html)}".strip()
            elif slug == "army-painter":
                painter_html, sources_note, p_h2s, p_plain = render_painter_gallery(locale, sources_note)
                page_h2s.extend(p_h2s)
                page_plain = f"{page_plain} {p_plain}".strip()
                search_html += painter_html
            sections = search_section_slices(search_html, page_h2s) if len(page_plain) > SEARCH_TEXT_LIMIT else None
            article = (
                f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
                f'<article class="article-card">'
                f'{breadcrumbs_html(locale, crumb, page["title"], "dow4", slug)}'
                f'<p class="eyebrow">{esc(crumb)}</p>'
                f"<h1>{esc(page['title'])}</h1>"
                + (f'<p class="updated">{esc(ui["updated"])} {esc(page["updated"])}</p>' if page["updated"] else "")
                + toc_html(page_h2s, locale)
                + (f'<div class="prose">{guide}</div>' if guide else "")
                + (f'<details class="spoiler-gate"><summary>{label(locale,21)}</summary>' if slug == 'easter-eggs' else '')
                + f'<div class="prose">{page["html"]}</div>'
                + ('</details>' if slug == 'easter-eggs' else '')
                + inbox_html
                + painter_html
                + article_end(locale, slug, "dow4", pages, archive, sources_note)
                + "</article></div></div>"
            )
            body = top + article + foot + drawer
            write(
                f"{locale}/{slug}/index.html",
                shell(
                    locale,
                    f'{page["title"]} · {ui["wordmark"]}',
                    desc_from(page_plain),
                    abs_url(page_url(locale, slug)),
                    body,
                    slug,
                    "dow4",
                    False,
                ),
            )
            remember(
                locale,
                page["title"],
                page_url(locale, slug),
                [t for _, t in page_h2s],
                page_plain,
                ui["groups"].get(group, group),
                sections=sections,
            )

        # Archive index (full list in zh-Hant, notice + links elsewhere)
        if locale == "zh-Hant":
            lis = []
            for slug, _fn, _sp in ARCHIVE:
                lis.append(f'<li><a href="{archive_url(slug)}">{esc(archive[slug]["title"])}</a></li>')
            hub_html = (
                f'<p>{esc(ui["archive_note"])}</p><ul>{"".join(lis)}</ul>'
            )
            hub_plain = ui["archive_note"] + " " + " ".join(archive[s]["title"] for s, _, _ in ARCHIVE)
        else:
            hub_html = f'<p>{esc(ui["archive_note"])}</p>' + archive_items(locale, "", archive, ui)
            hub_plain = ui["archive_note"]
        side = accordion(locale, "archive", "archive-index", "side", pages, index_bits, archive)
        drawer = (
            f'<div id="drawer" class="drawer" hidden><div class="drawer-backdrop" data-close></div>'
            f'<div class="drawer-panel" role="dialog" aria-modal="true" aria-label="{esc(ui["menu"])}">'
            f'<button type="button" class="drawer-close" data-close>{esc(ui["close"])}</button>'
            + accordion(locale, "archive", "archive-index", "draw", pages, index_bits, archive)
            + "</div></div>"
        )
        archive_title = ui["groups"]["archive"]
        article = (
            f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
            f'<article class="article-card">'
            f'{breadcrumbs_html(locale, archive_title, archive_title, "archive-index", "archive")}'
            f'<p class="eyebrow">{esc(archive_title)}</p>'
            f'<h1>{esc(archive_title)}</h1><div class="prose">{hub_html}</div>'
            f'{article_end(locale, "archive", "archive-index", pages, archive, "")}'
            f'</article></div></div>'
        )
        write(
            f"{locale}/archive/index.html",
            shell(
                locale,
                f'{ui["groups"]["archive"]} · {ui["wordmark"]}',
                ui["archive_note"][:180],
                abs_url(f"{BASE}/{locale}/archive/"),
                top + article + foot + drawer,
                "archive",
                "archive-index",
                False,
            ),
        )
        remember(locale, ui["groups"]["archive"], f"{BASE}/{locale}/archive/", [], hub_plain, ui["groups"]["archive"])
        for entry in load_codex():
            card_title, card_heads, card_text = codex_record(entry, locale)
            remember(
                locale,
                card_title,
                page_url(locale, "units-codex") + "#unit-" + str(entry["id"]),
                card_heads,
                card_text,
                ui["groups"]["factions"],
                True,
            )

    # zh-Hant archive articles
    ui = UI["zh-Hant"]
    disclaimer = pages["zh-Hant"]["disclaimer"]["html"]
    foot = footer("zh-Hant", disclaimer)
    top = banner("zh-Hant", disclaimer)
    for slug, _fn, _sp in ARCHIVE:
        page = archive[slug]
        side = accordion("zh-Hant", slug, "archive", "side", pages, index_bits, archive)
        drawer = (
            f'<div id="drawer" class="drawer" hidden><div class="drawer-backdrop" data-close></div>'
            f'<div class="drawer-panel" role="dialog" aria-modal="true" aria-label="{esc(ui["menu"])}">'
            f'<button type="button" class="drawer-close" data-close>{esc(ui["close"])}</button>'
            + accordion("zh-Hant", slug, "archive", "draw", pages, index_bits, archive)
            + "</div></div>"
        )
        article = (
            f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
            f'<article class="article-card">'
            f'{breadcrumbs_html("zh-Hant", ui["groups"]["archive"], page["title"], "archive", slug)}'
            f'<p class="eyebrow">{esc(ui["groups"]["archive"])}</p>'
            f'<h1>{esc(page["title"])}</h1>'
            + toc_html(page["h2s"], "zh-Hant")
            + f'<div class="prose">{page["html"]}</div>'
            + article_end("zh-Hant", slug, "archive", pages, archive, page.get("sources_note", ""))
            + "</article></div></div>"
        )
        write(
            f"zh-Hant/archive/{slug}/index.html",
            shell(
                "zh-Hant",
                f'{page["title"]} · {ui["wordmark"]}',
                desc_from(page["plain"]),
                abs_url(archive_url(slug)),
                top + article + foot + drawer,
                slug,
                "archive",
                False,
            ),
        )
        remember("zh-Hant", page["title"], archive_url(slug), [t for _, t in page["h2s"]], page["plain"], ui["groups"]["archive"])

    write("assets/search-index.json", json.dumps(records, ensure_ascii=False, separators=(",", ":")))
    for loc in LOCALES:
        write(
            f"assets/search-index-{loc}.json",
            json.dumps(by_locale[loc], ensure_ascii=False, separators=(",", ":")),
        )
    urlset = "\n".join(f"  <url><loc>{esc(u)}</loc></url>" for u in sitemap)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urlset}\n</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")

    noscript = "".join(f'<li><a href="{BASE}/{loc}/">{esc(LANG_NAME[loc])}</a></li>' for loc in LOCALES)
    root_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>破曉之戰 IV 攻略網站 · Dawn of War IV</title>
<link rel="canonical" href="{ORIGIN}/">
<link rel="icon" href="{BASE}/assets/favicon.svg" type="image/svg+xml">
<script>
(function () {{
  var KEY = "dow4-guides-locale";
  var saved = "";
  try {{ saved = localStorage.getItem(KEY) || ""; }} catch (e) {{}}
  var allowed = {{"zh-Hant":1,"zh-Hans":1,"en":1,"ja":1,"ko":1}};
  function detect() {{
    var list = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ""];
    for (var i = 0; i < list.length; i++) {{
      var n = String(list[i] || "").toLowerCase();
      if (n.indexOf("zh") === 0) {{
        if (n.indexOf("hans") !== -1 || n.indexOf("cn") !== -1 || n.indexOf("sg") !== -1) return "zh-Hans";
        return "zh-Hant";
      }}
      if (n.indexOf("ja") === 0) return "ja";
      if (n.indexOf("ko") === 0) return "ko";
      if (n.indexOf("en") === 0) return "en";
    }}
    return "zh-Hant";
  }}
  var loc = allowed[saved] ? saved : detect();
  var rest = (location.search || "") + (location.hash || "");
  location.replace("{BASE}/" + loc + "/" + rest);
}})();
</script>
</head>
<body>
<p>破曉之戰 IV 攻略網站 · Dawn of War IV</p>
<ul>{noscript}</ul>
</body>
</html>
"""
    write("index.html", root_html)
    missing_bits = []
    for locale in LOCALES:
        missing_bits.append(f'<li><a href="{BASE}/{locale}/">{esc(LANG_NAME[locale])}</a> — {esc(UI[locale]["not_found"])}</li>')
    write(
        "404.html",
        shell(
            "zh-Hant",
            "404 · 破曉之戰 IV 攻略網站",
            UI["zh-Hant"]["not_found"],
            abs_url("/"),
            f'<div class="wrap"><h1>404</h1><ul>{"".join(missing_bits)}</ul></div>',
            "index",
            "home",
            True,
        ),
    )
    self_check(pages, archive)
    print(f"Built {len(records)} search records, {len(sitemap)} urls → {DIST}")


CJK_OR_SPACE = re.compile(
    "["
    r"\s"
    r"\u3000-\u303F"
    r"\uFF00-\uFFEF"
    r"\u4E00-\u9FFF"
    r"\u3400-\u4DBF"
    r"\u3040-\u30FF"
    r"\uAC00-\uD7AF"
    r"\uF900-\uFAFF"
    "]"
)
HREF_ATTR = re.compile(r"""href\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
ANCHOR_TAG = re.compile(r"<a\b[^>]*>", re.I)
ID_ATTR = re.compile(r"""\bid\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)


def page_public_url(path: Path) -> str:
    rel = path.relative_to(DIST).as_posix()
    if rel == "index.html":
        return BASE + "/"
    if rel.endswith("/index.html"):
        return BASE + "/" + rel[: -len("index.html")]
    return BASE + "/" + rel


def dist_file_for(url_path: str) -> Path | None:
    if url_path != BASE and not url_path.startswith(BASE + "/"):
        return None
    rel = unquote(url_path[len(BASE) :]).lstrip("/")
    rel = rel.split("?", 1)[0].rstrip("/")
    if ".." in Path(rel).parts:
        return None
    if rel == "":
        candidates = [DIST / "index.html"]
    else:
        candidates = [DIST / rel, DIST / rel / "index.html"]
        if not rel.endswith(".html"):
            candidates.append(DIST / f"{rel}.html")
    root = DIST.resolve()
    for cand in candidates:
        try:
            resolved = cand.resolve()
        except OSError:
            continue
        if not resolved.is_file():
            continue
        try:
            resolved.relative_to(root)
        except ValueError:
            continue
        return resolved
    return None


def html_ids(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    found = cache.get(path)
    if found is None:
        text = path.read_text(encoding="utf-8")
        found = set()
        for match in ID_ATTR.finditer(text):
            raw = match.group(1) if match.group(1) is not None else match.group(2)
            found.add(html.unescape(raw))
        cache[path] = found
    return found


def check_built_links() -> None:
    """Every <a href> in dist HTML: internal targets and anchors exist; external URLs are clean http(s)."""
    failures: list[str] = []
    checked = 0
    id_cache: dict[Path, set[str]] = {}
    for path in sorted(DIST.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        base = "https://guides.local" + page_public_url(path)
        for tag in ANCHOR_TAG.findall(text):
            match = HREF_ATTR.search(tag)
            if not match:
                continue
            raw = match.group(1) if match.group(1) is not None else match.group(2)
            href = html.unescape(raw).strip()
            checked += 1
            label = f"{path.relative_to(DIST)}:{href[:120]}"
            if not href:
                failures.append(label + ":empty")
                continue
            parsed = urlparse(href)
            if parsed.scheme in ("http", "https"):
                if CJK_OR_SPACE.search(href) or not parsed.netloc:
                    failures.append(label + ":external")
                    continue
                if not href.startswith(ORIGIN):
                    continue
                href = parsed.path or "/"
                if parsed.fragment:
                    href += "#" + parsed.fragment
                parsed = urlparse(href)
            elif parsed.scheme:
                failures.append(label + ":scheme")
                continue
            joined = urlparse(urljoin(base, href))
            target = dist_file_for(joined.path)
            if target is None:
                failures.append(label + ":missing")
                continue
            fragment = unquote(joined.fragment)
            if not fragment:
                continue
            if target.suffix.lower() not in {".html", ".htm"}:
                failures.append(label + ":anchor-file")
                continue
            if fragment not in html_ids(target, id_cache):
                failures.append(label + ":anchor")
    assert checked > 50, checked
    assert not failures, failures[:12]



def check_codex_nav(pages: dict, archive: dict) -> None:
    """Units codex, breadcrumbs, related cards, learning-path pager, and per-locale search."""
    relations = load_relations()
    for bucket in ("dow4", "archive"):
        table = relations.get(bucket) or {}
        if not isinstance(table, dict):
            raise AssertionError(bucket)
        for slug, links in table.items():
            if bucket == "dow4":
                assert slug in pages[DEFAULT], slug
            else:
                assert slug in archive, slug
            assert isinstance(links, list), (bucket, slug)
            for link in links:
                assert link.get("kind") in ("dow4", "archive"), link
                target = link.get("slug")
                if link["kind"] == "dow4":
                    assert target in pages[DEFAULT], target
                else:
                    assert target in archive, target
    entries = load_codex()
    for locale in LOCALES:
        text = (DIST / locale / "units-codex" / "index.html").read_text(encoding="utf-8")
        assert 'class="codex-filters"' in text and 'id="codex-filter-q"' in text, locale
        assert 'class="codex-grid"' in text and 'class="codex-count"' in text, locale
        assert 'class="breadcrumbs"' in text and 'class="pager"' in text, locale
        assert not article_has_bare_url(text), locale
        ids = set(re.findall(r'id="(src-\d+)"', text))
        for href in re.findall(r'href="#(src-\d+)"', text):
            assert href in ids, (locale, href)
        for entry in entries:
            assert f'id="unit-{esc(str(entry["id"]))}"' in text, (locale, entry["id"])
        factions = (DIST / locale / "factions" / "index.html").read_text(encoding="utf-8")
        assert 'class="breadcrumbs"' in factions and 'class="pager"' in factions, locale
        assert f'class="pager-prev" href="{page_url(locale, "campaign")}"' in factions, locale
        assert f'class="pager-next" href="{page_url(locale, "commanders-equipment")}"' in factions, locale
        for slug, links in (relations.get("dow4") or {}).items():
            page = (DIST / locale / slug / "index.html").read_text(encoding="utf-8")
            assert 'class="breadcrumbs"' in page, (locale, slug)
            if links:
                assert 'class="related-block"' in page, (locale, slug)
            for link in links:
                href = page_url(locale, link["slug"]) if link["kind"] == "dow4" else archive_url(link["slug"])
                assert href in page, (locale, slug, href)
        for index, slug in enumerate(LEARNING_PATH):
            page = (DIST / locale / slug / "index.html").read_text(encoding="utf-8")
            assert 'class="pager"' in page, (locale, slug)
            assert 'class="breadcrumbs"' in page, (locale, slug)
            if index:
                assert page_url(locale, LEARNING_PATH[index - 1]) in page, (locale, slug)
            if index + 1 < len(LEARNING_PATH):
                assert page_url(locale, LEARNING_PATH[index + 1]) in page, (locale, slug)
    for slug, links in (relations.get("archive") or {}).items():
        page = (DIST / "zh-Hant" / "archive" / slug / "index.html").read_text(encoding="utf-8")
        assert 'class="breadcrumbs"' in page, slug
        if links:
            assert 'class="related-block"' in page, slug
        for link in links:
            href = page_url("zh-Hant", link["slug"]) if link["kind"] == "dow4" else archive_url(link["slug"])
            assert href in page, (slug, href)
    arch = (DIST / "zh-Hant" / "archive" / "dow1" / "index.html").read_text(encoding="utf-8")
    assert 'class="breadcrumbs"' in arch
    sample = [
        {
            "id": "sample-boyz",
            "name": {"zh-Hant": "Boyz"},
            "kind": "unit",
            "faction": "orks",
            "subfaction": "Goffs",
            "badge": "third",
            "role": {"zh-Hant": "前線見 https://example.com/boyz-role 。"},
            "abilities": {"zh-Hant": ["Choppas"]},
            "counterplay": {"zh-Hant": "集火。"},
            "appearances": [{"label": {"zh-Hant": "派系頁"}, "kind": "dow4", "slug": "factions"}],
            "related_slugs": ["factions", "sample-boyz"],
            "sources": ["https://example.com/boyz-src"],
        }
    ]
    sample_html, sample_note, sample_h2s, _plain = render_codex("zh-Hant", pages, archive, sample)
    sample_page = f"<article>{sample_html}{sample_note}</article>"
    assert 'id="unit-sample-boyz"' in sample_html and 'id="orks"' in sample_html
    assert sample_h2s and sample_h2s[0][0] == "orks"
    assert "https://example.com/boyz-src" in sample_note and "https://example.com/boyz-src" not in sample_html
    assert "https://example.com/boyz-role" in sample_note and "https://example.com/boyz-role" not in sample_html
    assert not article_has_bare_url(sample_page)
    ids = set(re.findall(r'id="(src-\d+)"', sample_page))
    assert ids and all(href in ids for href in re.findall(r'href="#(src-\d+)"', sample_page))
    crumbs = breadcrumbs_html("en", "Factions", "Unit codex", "dow4", "units-codex")
    assert "Home" in crumbs and page_url("en", "factions") in crumbs and "Open guide page" == GUIDE_LINK["en"]
    assert pager_html("zh-Hant", "disclaimer", pages) == ""


def self_check(pages: dict, archive: dict) -> None:
    home = (DIST / "zh-Hant" / "index.html").read_text(encoding="utf-8")
    assert "從這裡開始" in home
    assert "玩法" in home and "戰役與劇情" in home and "派系" in home and "模式" in home and "系列檔案" in home
    assert "<details" in home and "<summary" in home
    assert "並非" in home
    for locale, needle in (
        ("zh-Hans", "并非"),
        ("en", "an official website"),
        ("ja", "公式サイトではありません"),
        ("ko", "공식 웹사이트가 아닙니다"),
    ):
        text = (DIST / locale / "index.html").read_text(encoding="utf-8")
        assert needle in text, (locale, needle)
        assert 'data-set-locale="' in text
    for locale in LOCALES:
        play = (DIST / locale / "gameplay-basics" / "index.html").read_text(encoding="utf-8")
        assert 'id="beginner"' in play and 'id="advanced"' in play
        assert "badge-official" in play and "badge-third" in play
        assert "deepsilver.com" in play
        story = (DIST / locale / "characters-story" / "index.html").read_text(encoding="utf-8")
        assert "ending-hold" in story
        assert "presse.plaion.com" in story
        assert "crafting-an-epic" in story
        ls = (DIST / locale / "last-stand" / "index.html").read_text(encoding="utf-8")
        assert "badge-official" in ls and ("badge-third" in ls or "badge-pair" in ls)
        assert "game.wiki" in ls
        ama = (DIST / locale / "developer-ama" / "index.html").read_text(encoding="utf-8")
        assert "badge-ama" in ama
        raw = (CONTENT / "dow4" / "pages" / locale / "developer-ama.md").read_text(encoding="utf-8")
        assert "**[" not in ama and "**【" not in ama
        assert raw.count("http") <= ama.count("http") + 5
    assert (DIST / "zh-Hant" / "archive" / "dow1" / "index.html").exists()
    assert "spoiler-gate" in (DIST / "zh-Hant" / "archive" / "series-characters" / "index.html").read_text(encoding="utf-8")
    en_arch = (DIST / "en" / "archive" / "index.html").read_text(encoding="utf-8")
    assert "Traditional Chinese only" in en_arch
    legend_title = PAGE_TITLES["zh-Hant"]["badge-legend"]
    assert legend_title == "資料標籤"
    assert ">badge-legend.md<" not in home
    assert f">{legend_title}<" in home
    filename_links = []
    for path in DIST.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        filename_links.extend(
            (str(path.relative_to(DIST)), hit)
            for hit in re.findall(r"<a\b[^>]*>([^<]*\.md)\s*</a>", text, flags=re.I)
        )
    assert not filename_links, filename_links[:8]
    for locale in LOCALES:
        page = (DIST / locale / "index.html").read_text(encoding="utf-8")
        title = PAGE_TITLES[locale]["badge-legend"]
        assert f">{title}<" in page, (locale, title)
        assert "badge-legend.md" not in re.findall(r"<a\b[^>]*>([^<]*)</a>", page)
        play = (DIST / locale / "gameplay-basics" / "index.html").read_text(encoding="utf-8")
        controls_title = PAGE_TITLES[locale]["controls"]
        assert f">{controls_title}<" in play, (locale, controls_title)
    particle = re.compile(r"係(?!關)|[唔嘅咗喺]|呢度|冇|睇下|佢哋|點解|咁|嚟|冇")
    # 關係 contains 係; only flag 係 that is not the second character of 關係/関係
    hits = []
    for path in list((DIST / "zh-Hant").rglob("*.html")) + list((DIST / "zh-Hans").rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        # strip tags for a rough visible-text scan, but keep line numbers from raw
        for i, line in enumerate(text.splitlines(), 1):
            visible = re.sub(r"<[^>]+>", "", line)
            if re.search(r"[唔嘅咗喺]|呢度|冇|睇下|佢哋|點解|咁|嚟", visible):
                hits.append(f"{path.relative_to(DIST)}:{i}")
            if re.search(r"(?<![關])係", visible):
                hits.append(f"{path.relative_to(DIST)}:{i}:係")
    assert not hits, hits[:12]
    banned = ("不必用", "不必解包", "打完先解鎖", "由細基地", "未解釋到", "打完一關先", "與等", "（與上）", "與 S08", "獸性", "兽性")
    for path in list((DIST / "zh-Hant").rglob("*.html")) + list((DIST / "zh-Hans").rglob("*.html")):
        visible = re.sub(r"<[^>]+>", "", path.read_text(encoding="utf-8"))
        for phrase in banned:
            assert phrase not in visible, (path, phrase)
    disc = (DIST / "zh-Hant" / "disclaimer" / "index.html").read_text(encoding="utf-8")
    assert "本站不使用官方標誌" in disc
    assert "則不必" in (DIST / "zh-Hant" / "commanders-equipment" / "index.html").read_text(encoding="utf-8")
    for locale in LOCALES:
        page = (DIST / locale / "index.html").read_text(encoding="utf-8")
        assert "KinGor RTS" in page
        assert 'href="https://www.youtube.com/@sc2nohope"' in page
        assert "mailto:" not in page
        assert "donate" not in page.lower()
    assert "raw/" not in home
    doubled = [
        str(path.relative_to(DIST))
        for pattern in ("*.html", "*.xml", "*.json")
        for path in DIST.rglob(pattern)
        if "/dow4-guides/dow4-guides" in path.read_text(encoding="utf-8")
    ]
    assert not doubled, doubled[:8]
    emoji = re.compile(
        "["
        "\U0001F000-\U0001FAFF"
        "\U00002600-\U000027BF"
        "\U0001F1E6-\U0001F1FF"
        "\u2460-\u24FF"
        "\uFE0F"
        "\u200D"
        "]"
    )
    emoji_hits = []
    for root, patterns in (
        (DIST, ("*.html", "*.css", "*.js", "*.svg", "*.json", "*.xml")),
        (CONTENT, ("*.md",)),
    ):
        for pattern in patterns:
            for path in root.rglob(pattern):
                text = path.read_text(encoding="utf-8")
                if emoji.search(text):
                    emoji_hits.append(str(path))
    assert not emoji_hits, emoji_hits[:8]
    assert "最近更新" in home
    assert "中文改為書面語" in home
    recent = home.split('id="recent-updates"')[-1].split("<nav")[0]
    assert "從這裡開始" not in recent
    assert f"{BASE}/zh-Hant/official-updates/" in recent
    assert f"{BASE}/zh-Hant/competitive/" in recent
    src_prefix = re.compile(r"(?:來源|来源|Source|出典|출처)\s*[:：]\s*https?://", re.I)
    leftover = [str(path.relative_to(DIST)) for path in DIST.rglob("*.html") if src_prefix.search(path.read_text(encoding="utf-8"))]
    assert not leftover, leftover[:8]
    cite_miss = []
    for path in DIST.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        ids = set(re.findall(r'id="(src-\d+)"', text))
        for href in re.findall(r'href="#(src-\d+)"', text):
            if href not in ids:
                cite_miss.append((str(path.relative_to(DIST)), href))
    assert not cite_miss, cite_miss[:8]
    dropped = []
    pages_root = CONTENT / "dow4" / "pages"
    for path in list(pages_root.rglob("*.md")) + list((CONTENT / "archive").glob("*.md")):
        original = path.read_text(encoding="utf-8")
        wanted = {url_key(item) for item in URL_FIND.findall(original)}
        if path.parent.name == "archive" or path.parent == CONTENT / "archive":
            built = DIST / "zh-Hant" / "archive" / path.stem / "index.html"
        elif path.stem == "index":
            built = DIST / path.parent.name / "index.html"
        else:
            built = DIST / path.parent.name / path.stem / "index.html"
        if not built.exists():
            continue
        found = {url_key(item) for item in URL_FIND.findall(html.unescape(built.read_text(encoding="utf-8")))}
        missing = sorted(wanted - found)
        if missing:
            dropped.append((str(path.relative_to(CONTENT)), missing[:4]))
    assert not dropped, dropped[:6]
    inbox = (DIST / "zh-Hant" / "not-yet-confirmed" / "index.html").read_text(encoding="utf-8")
    assert "待研究" in inbox and "待核實" in inbox and "待整理" in inbox
    pending_items = json.loads((CONTENT / "pending.json").read_text(encoding="utf-8")).get("items") or []
    empty_buckets = INBOX_UI[DEFAULT]["buckets"].keys() - {item["bucket"] for item in pending_items}
    assert inbox.count(f'<p class="inbox-empty">{esc(INBOX_UI[DEFAULT]["empty"])}</p>') == len(empty_buckets)
    newest = max(pending_items, key=lambda item: str(item["at"]), default=None)
    fav = (DIST / "assets" / "favicon.svg").read_text(encoding="utf-8")
    assert "#170304" in fav and "rx=" not in fav
    glossary = json.loads((CONTENT / "glossary.json").read_text(encoding="utf-8"))
    blob = json.dumps(glossary, ensure_ascii=False)
    for banned in ("星際戰士", "绿皮", "死灵", "港式", "台式"):
        assert banned not in blob
    ja_last = [form["official"] for term in glossary["terms"] if term["en"] == "Last Stand" for form in term["forms"] if form["locale"] == "ja"]
    assert "Last Stand" in ja_last and "最後の抵抗、スカーミッシュなど" in ja_last
    def official(term: str, loc: str) -> set[str]:
        return {
            form["official"]
            for item in glossary["terms"]
            if item["en"] == term
            for form in item["forms"]
            if form["locale"] == loc
        }
    assert official("Adeptus Mechanicus", "zh-Hant") == {"機械修會"}
    assert official("Adeptus Mechanicus", "zh-Hans") == {"机械修会"}
    assert official("factions", "zh-Hant") == {"派系"}
    assert official("factions", "zh-Hans") == {"阵营"}
    assert official("Advanced Painter", "zh-Hant") == {"進階塗裝工具"}
    assert official("Advanced Painter", "zh-Hans") == {"高级涂装工具"}
    assert "en" not in {form["locale"] for term in glossary["terms"] for form in term["forms"]}
    assert "term-glossary" not in (DIST / "en" / "index.html").read_text(encoding="utf-8")
    assert "機械修會" in (DIST / "zh-Hant" / "index.html").read_text(encoding="utf-8")
    assert "官方目前只區分繁體中文與簡體中文" in (DIST / "zh-Hant" / "badge-legend" / "index.html").read_text(encoding="utf-8")
    assert "官方目前只区分繁体中文与简体中文" in (DIST / "zh-Hans" / "badge-legend" / "index.html").read_text(encoding="utf-8")
    css = (DIST / "assets" / "site.css").read_text(encoding="utf-8")
    assert "rgba(230, 201, 138" not in css
    idx = json.loads((DIST / "assets" / "search-index.json").read_text(encoding="utf-8"))
    assert len(idx) > 80
    for loc in LOCALES:
        loc_idx = json.loads((DIST / "assets" / f"search-index-{loc}.json").read_text(encoding="utf-8"))
        assert loc_idx, loc
        assert all(row.get("locale") == loc for row in loc_idx), loc
        assert all(str(row.get("url") or "").startswith(f"{BASE}/{loc}/") for row in loc_idx), loc
        if loc == "zh-Hant":
            assert any("/archive/" in str(row.get("url") or "") and not str(row.get("url")).rstrip("/").endswith("/archive") for row in loc_idx)
        else:
            assert all("/zh-Hant/archive/" not in str(row.get("url") or "") for row in loc_idx), loc
        for entry in load_codex():
            anchor = "#unit-" + str(entry["id"])
            assert any(str(row.get("url") or "").endswith(anchor) for row in loc_idx), (loc, entry["id"])
    source_line = re.compile(
        r"(?<![A-Za-z])(?:來源|来源|Sources?|出典|출처)\s*(?:（[^）]{0,16}）|\([^)]{0,16}\))?\s*[:：]",
        re.I,
    )
    prose_hits = []
    for path in DIST.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        prose = re.sub(r'<section class="sources-note"[\s\S]*?</section>', "", text)
        if source_line.search(prose):
            prose_hits.append(str(path.relative_to(DIST)))
        if '</a><a class="cite"' in text:
            prose_hits.append(str(path.relative_to(DIST)) + ":glued")
    assert not prose_hits, prose_hits[:8]
    req = (DIST / "zh-Hant" / "system-reqs" / "index.html").read_text(encoding="utf-8")
    # Steam's published minimum string is "RadeonRX" with no space. Leave it.
    assert "RadeonRX 5700" in req and "Radeon RX 5700" not in req
    has_patch = any(item.get("kind") == "patch" for item in load_patch_entries())
    home_zh = (DIST / "zh-Hant" / "index.html").read_text(encoding="utf-8")
    assert "最新官方動態" in home_zh
    assert ("更新說明" if has_patch else "官方公告") in home_zh
    assert "目前尚未核實到官方遊戲更新說明" not in home_zh
    assert "這是其他官方公告，不是遊戲更新說明" not in home_zh
    assert home_zh.find("最新官方動態") < home_zh.find("最近更新")
    assert "並非官方網站" in home_zh.split('<footer class="site-footer"')[0]
    assert "僅供查閱與交流" in home_zh
    assert "位置: 全頁" not in home_zh and "位置：全頁" not in home_zh
    for locale in LOCALES:
        page = (DIST / locale / "index.html").read_text(encoding="utf-8")
        marks = (
            'class="hero"',
            'class="quick-grid"',
            'class="official-panel"',
            'class="codex"',
            'class="updates-fold"',
        )
        positions = [page.find(mark) for mark in marks]
        assert all(pos >= 0 for pos in positions), (locale, list(zip(marks, positions)))
        assert positions == sorted(positions), (locale, positions)
        assert 'class="updates-fold" open' not in page
        grid = page.split('class="quick-grid"', 1)[1].split('class="official-panel"', 1)[0]
        for slug in ("gameplay-basics", "factions", "units-codex", "campaign", "last-stand", "official-updates", "system-reqs"):
            assert f"{BASE}/{locale}/{slug}/" in grid, (locale, slug)
    assert home_zh.find('class="quick-grid"') < home_zh.find('id="recent-updates"')
    assert home_zh.find('class="codex"') < home_zh.find('id="recent-updates"')
    assert 'class="chart"' in home_zh
    assert 'class="chart"' not in (DIST / "zh-Hant" / "commanders-equipment" / "index.html").read_text(encoding="utf-8")
    assert (DIST / "zh-Hant" / "official-updates" / "index.html").exists()
    assert (DIST / "assets" / "painter" / "necrons-starfleet-navy-destroyer.jpg").exists()
    for loc in LOCALES:
        painter_html = (DIST / loc / "army-painter" / "index.html").read_text(encoding="utf-8")
        assert "x-iIN8" in painter_html and "sqrUq8" in painter_html, loc
        assert "featured-schemes" in painter_html and "community-codes" in painter_html, loc
    assert (DIST / "zh-Hant" / "competitive" / "index.html").exists()
    comp = (DIST / "zh-Hant" / "competitive" / "index.html").read_text(encoding="utf-8")
    article = comp.split("<article", 1)[-1]
    assert article.count("暫未有實裝的單位平衡改動記錄") == 0
    assert "Space Marine Terminators" in article and "Ork Meganobz" in article
    assert "unchanged" in article
    assert "通用 PVP 營運與熱鍵心法" in comp
    assert "12 組陣營對位起步表" in comp
    assert "四派系 PvP 專頁" in comp
    for faction_slug in PVP_FACTION_SLUGS:
        assert f"{BASE}/zh-Hant/{faction_slug}/" in comp
        faction_page = (DIST / "zh-Hant" / faction_slug / "index.html").read_text(encoding="utf-8")
        assert 'class="pvp-switch"' in faction_page
        assert 'aria-current="page"' in faction_page
        assert f"{BASE}/zh-Hant/competitive/" in faction_page
        assert 'id="pvp-identity"' in faction_page and 'id="pvp-build"' in faction_page
    tech_home = (DIST / "zh-Hant" / TECH_OVERVIEW_SLUG / "index.html").read_text(encoding="utf-8")
    assert 'class="pvp-switch"' in tech_home and 'class="pvp-portal-grid"' in tech_home
    assert 'id="tech-compare"' in tech_home and 'id="tech-factions"' in tech_home
    assert 'class="tech-table-wrap"' in tech_home and 'class="sources-note"' in tech_home
    assert 'class="rts-track ' in tech_home and 'class="rts-track-id"' in tech_home
    assert '<a class="rts-track"' not in tech_home
    assert not article_has_bare_url(tech_home)
    for tech_slug in TECH_FACTION_SLUGS:
        assert f"{BASE}/zh-Hant/{tech_slug}/" in tech_home
        tech_page = (DIST / "zh-Hant" / tech_slug / "index.html").read_text(encoding="utf-8")
        assert 'class="tech-flow ' in tech_page and 'class="tech-step"' in tech_page
        assert "rts-tree-board" in tech_page and "rts-legend" in tech_page
        assert 'class="tech-table-wrap"' in tech_page
        assert 'class="pvp-switch"' in tech_page and 'aria-current="page"' in tech_page
        assert 'id="tech-tree"' in tech_page and 'id="tech-buildings"' in tech_page
        assert 'id="tech-research"' in tech_page and 'id="tech-notes"' in tech_page
        assert f"{BASE}/zh-Hant/{TECH_OVERVIEW_SLUG}/" in tech_page
        assert "/assets/icons/pvp/crest_" in tech_page
        assert 'class="sources-note"' in tech_page
        assert not article_has_bare_url(tech_page)
    for loc in LOCALES:
        side = (DIST / loc / "controls" / "index.html").read_text(encoding="utf-8")
        play = (DIST / loc / "gameplay-basics" / "index.html").read_text(encoding="utf-8")
        for faction_slug in PVP_FACTION_SLUGS:
            assert f"{BASE}/{loc}/{faction_slug}/" in side, (loc, faction_slug)
            assert f"{BASE}/{loc}/{faction_slug}/" in play, (loc, faction_slug)
        assert f"{BASE}/{loc}/{TECH_OVERVIEW_SLUG}/" in side, loc
        for tech_slug in TECH_FACTION_SLUGS:
            assert f"{BASE}/{loc}/{tech_slug}/" in side, (loc, tech_slug)
        sitemap = (DIST / "sitemap.xml").read_text(encoding="utf-8")
        assert f"{ORIGIN}/{loc}/pvp-space-marines/" in sitemap
        assert f"{ORIGIN}/{loc}/{TECH_OVERVIEW_SLUG}/" in sitemap
        assert f"{ORIGIN}/{loc}/tech-space-marines/" in sitemap
        loc_idx = json.loads((DIST / "assets" / f"search-index-{loc}.json").read_text(encoding="utf-8"))
        urls = {row.get("url") for row in loc_idx}
        assert f"{BASE}/{loc}/pvp-adeptus-mechanicus/" in urls
        assert f"{BASE}/{loc}/{TECH_OVERVIEW_SLUG}/" in urls
        assert f"{BASE}/{loc}/tech-adeptus-mechanicus/" in urls
        tech_tail = {
            "zh-Hant": "回到總覽",
            "zh-Hans": "回到总览",
            "en": "Back to overview",
            "ja": "概要に戻る",
            "ko": "개요로",
        }[loc]
        tech_row = next(
            (row for row in loc_idx if row.get("url") == f"{BASE}/{loc}/tech-adeptus-mechanicus/"),
            None,
        )
        assert tech_row and tech_tail in tech_row.get("text", ""), (loc, tech_tail)
        assert len(tech_row.get("text", "")) < 20000, loc
        assert not tech_row.get("split"), loc
        achievements = (DIST / loc / "achievements-database" / "index.html").read_text(encoding="utf-8")
        folds = re.findall(r'<details class="spoil">(.*?)</details>', achievements, re.S)
        assert len(folds) == 2 and all("</section>" not in fold for fold in folds), loc
        assert folds[0].count("<table>") == 5 and "<code>c00m01</code>" in folds[0], loc
        assert folds[1].count("<ul>") == 4 and "<code>droppod</code>" in folds[1], loc
        ach_hit = next(
            (
                row for row in loc_idx
                if "achievements-database" in str(row.get("url") or "")
                and "ancient_gates" in str(row.get("text") or "")
            ),
            None,
        )
        assert ach_hit and "#" in str(ach_hit.get("url") or ""), (loc, None if not ach_hit else ach_hit.get("url"))
        assert ach_hit.get("cluster"), loc
        assert len(ach_hit.get("text") or "") <= 20000, loc
        assert any(str(row.get("url") or "").endswith("#astra-militarum") for row in loc_idx), loc
        claim = newest["claim"] if newest else INBOX_UI[loc]["empty"]
        if isinstance(claim, dict):
            claim = claim.get(loc) or claim.get(DEFAULT)
        # Inline URLs become numbered citations in the search text.
        snippet = " ".join(max(URL_FIND.split(str(claim or "")), key=len).split())[:24]
        assert snippet and any(
            snippet in str(row.get("text") or "") and "not-yet-confirmed" in str(row.get("url") or "")
            for row in loc_idx
        ), (loc, snippet)
        for warn_slug in ("system-reqs", "campaign", "controls", "last-stand"):
            warn_html = (DIST / loc / warn_slug / "index.html").read_text(encoding="utf-8")
            assert "badge-mixed" in warn_html, (loc, warn_slug)
    updates_page = (DIST / "zh-Hant" / "official-updates" / "index.html").read_text(encoding="utf-8")
    if has_patch:
        assert "更新說明" in updates_page
        assert "目前暫無遊戲平衡或版本更新日誌" not in updates_page
    else:
        assert "目前暫無遊戲平衡或版本更新日誌，以下為近期 Steam 官方公告：" in updates_page
    for loc in ("zh-Hant", "zh-Hans"):
        page = (DIST / loc).rglob("*.html")
        colloquial = []
        for path in page:
            text = path.read_text(encoding="utf-8")
            if re.search(r"[嘅咗冇唔]|(?<!關)係|讲的系|講的系|这些系|這些系", text):
                colloquial.append(str(path.relative_to(DIST)))
        assert not colloquial, colloquial[:8]
    forbidden = (
        "/workspace",
        "raw/fandom",
        "METHOD-6h",
        "ISteamNews",
        "PullPush",
        "本輪打開",
        "打開時",
        "已打開來源",
        "核實方法",
        "建站說明",
        "研究庫索引",
        "全部頁面（原清單）",
        "收件匣",
        "SOURCES.md",
        "SITE-IA",
        "api/appdetails",
        "appids=",
        "準備解說",
        "解說必讀",
        "解說用",
        "解說資料",
        "本包",
        "研究筆記",
        "研究笔记",
        "研究ノート",
        "연구 노트",
        "research notes",
        "機器翻譯",
        "机器翻译",
        "機械翻訳",
        "기계 번역",
        "打開 Steam",
        "文本抽出",
        "文字擷取",
        "未完整抽出",
        "網站與解說",
        "解說必讀",
        "優先補",
        "薄–中",
        "解說",
        ".md",
        "根目錄",
        "打開官方",
        "打開來源",
        "未入機",
        "尚未另對照",
        "不要自行",
        "不要擅自",
        "選邊",
        "已交叉核實",
        "好耐",
        "執到",
        "文中話",
        "未經在遊戲內",
        "进游戏核对",
        "遊戲內核對",
        "已核實攻略",
        "細項尚未核對",
        "lore 核對",
        "仍然不要把",
        "as_of",
        "打開商店頁",
        "打開商店",
        "未逐一打開",
        "未獨立核實",
        "有列先寫",
        "各關頁面 頁",
        "本代理人",
        "本代理",
        "升成官方",
        "不要升成",
        "自行截",
        "截到遊戲",
        "去核對",
        "未抄",
        "摘到",
        "未核實的逐關",
        "不要當成",
        "不要当成",
        "截到",
        "已下載",
        "未全文翻譫",
        "未全文翻譯",
        "只作名字",
        "残してください",
        "Keep that",
        "두세요",
        "남기세요",
        "據 Wikipedia 表整理",
        "本頁沒有該評",
        "不要用",
        "keep that",
        "Keep that",
        "照合してください",
        "Opened official",
        "社區，待核",
        "并注日期与 URL",
        "並註日期與 URL",
        "為什麼算新",
        "講的系",
        "这些系",
        "appid=",
        "gid=",
    )
    leaked = []
    index_files = [DIST / "assets" / f"search-index-{loc}.json" for loc in LOCALES]
    assert all(path.is_file() for path in index_files), [path.name for path in index_files if not path.is_file()]
    for path in list(DIST.rglob("*.html")) + list(DIST.rglob("*.xml")) + list(DIST.rglob("*.json")) + index_files:
        text = path.read_text(encoding="utf-8")
        for needle in forbidden:
            if needle in text:
                leaked.append(f"{path.relative_to(DIST)}:{needle}")
    assert not leaked, leaked[:12]
    bare_urls = [str(path.relative_to(DIST)) for path in DIST.rglob("*.html") if article_has_bare_url(path.read_text(encoding="utf-8"))]
    assert not bare_urls, bare_urls[:8]
    dead = []
    for path in list(DIST.rglob("*.html")) + list(DIST.rglob("*.xml")) + list(DIST.rglob("*.json")):
        text = path.read_text(encoding="utf-8")
        for needle in ("/sources/", "/site-notes/", "/research-index/"):
            if needle in text:
                dead.append(f"{path.relative_to(DIST)}:{needle}")
    assert not dead, dead[:8]
    assert not (DIST / "dow4" / "manifest.json").exists()
    assert "manifest.json" not in "\n".join(str(p.relative_to(DIST)) for p in DIST.rglob("*"))
    published = "\n".join(
        path.read_text(encoding="utf-8")
        for path in list(DIST.rglob("*.html")) + list(DIST.rglob("*.json"))
    )
    assert "尚未確認（網站要有明確狀態" not in published
    assert "dow4-guides/dow4-guides" not in published
    bad_href = re.compile(
        r"https?://[^\"\\\s]*[\u3000-\u303F\uFF00-\uFFEF\u4E00-\u9FFF\u3400-\u4DBF\u3040-\u30FF\uAC00-\uD7AF]"
    )
    dirty_hrefs = []
    for path in list(DIST.rglob("*.html")) + list(DIST.rglob("*.json")):
        text = html.unescape(path.read_text(encoding="utf-8"))
        for href in re.findall(r'href="(https?://[^"]*)"', text):
            if bad_href.search(href):
                dirty_hrefs.append(f"{path.relative_to(DIST)}:{href[:80]}")
    assert not dirty_hrefs, dirty_hrefs[:6]
    soul = (DIST / "zh-Hant" / "archive" / "soulstorm" / "index.html").read_text(encoding="utf-8")
    assert "佔領後可以跨行星移動。因為 Warp Storm" in soul
    assert "」是 Space Marine" in soul
    hot = (DIST / "zh-Hant" / "archive" / "controls-hotkeys" / "index.html").read_text(encoding="utf-8")
    assert "下表取自該 PDF 開頭「SINGLE PLAYER HOT KEYS」。排版是多欄，解讀以 PDF 原文為準。" in hot
    assert "<table" in hot and "Attack Move" in hot
    assert "Wiki 未記載連按兩次控制組數字跳鏡的行為，需於遊戲內確認。" in hot
    assert "本頁不把這個常見 RTS 習慣寫成事實" not in hot
    assert "官方核心資源循環" in (DIST / "zh-Hant" / "gameplay-basics" / "index.html").read_text(encoding="utf-8")
    assert "PC Games 報道的開發者推薦戰役順序" in (DIST / "zh-Hant" / "campaign" / "index.html").read_text(encoding="utf-8")
    assert "系列主要作品發售順序（不含決定版與 Dawn of War IV）。" in (DIST / "zh-Hant" / "archive" / "series-modes" / "index.html").read_text(encoding="utf-8")
    assert "為避免劇透，本頁暫不收錄戰役結局與 Boss 劇透。" in (DIST / "zh-Hant" / "campaign" / "index.html").read_text(encoding="utf-8")
    assert "此區為《Dawn of War》經典舊作資料存檔，並非《Dawn of War IV》內容。" in (DIST / "zh-Hant" / "archive" / "dow1" / "index.html").read_text(encoding="utf-8")
    kept_md, _md_note = lift_sources(
        "| 按鍵 | 作用 |\n|---|---|\n| A | Attack |\n\n- 這是列表。\n\n---\n\nKeep this; and that.\n",
        "zh-Hant",
    )
    assert "|---|---|" in kept_md
    assert "- 這是列表。" in kept_md
    assert "\n---\n" in f"\n{kept_md}\n"
    assert "Keep this; and that." in kept_md
    colon_kept, _colon_note = lift_sources("評測與預覽另外寫到：\n\nOrk 深訪：https://example.com/ork\n", "zh-Hant")
    assert "評測與預覽另外寫到：" in colon_kept
    assert "Ork 深訪：" in colon_kept
    forward_kept, _forward_note = lift_sources(
        "# 標題\n\n來源：https://example.com/top\n\n## 第一節\n\n不再是線性腳本關。\n",
        "zh-Hant",
    )
    assert "不再是線性腳本關。" in forward_kept
    assert "(1)" in forward_kept.split("不再是線性腳本關。", 1)[-1][:80]
    assert not re.search(r"(?m)^\(1\)$", re.sub(r"<[^>]+>", "", forward_kept))
    campaign = (DIST / "en" / "campaign" / "index.html").read_text(encoding="utf-8")
    assert "70+ epic missions. Solo, or two-player co-op." in campaign
    assert "in-engine scenes. World-map" in campaign
    controls = (DIST / "zh-Hant" / "controls" / "index.html").read_text(encoding="utf-8")
    assert "評測與預覽另外寫到：" in controls
    ama = (DIST / "zh-Hant" / "developer-ama" / "index.html").read_text(encoding="utf-8")
    assert "當時的回答：" in ama
    assert "Ork 深訪寫" in ama
    reviews_hant = (DIST / "zh-Hant" / "reviews" / "index.html").read_text(encoding="utf-8")
    # Live aggregator wording (scores, dates) must not be pinned here.
    assert "opencritic.com/game/20785" in reviews_hant
    equip = (DIST / "zh-Hant" / "archive" / "equipment" / "index.html").read_text(encoding="utf-8")
    assert re.search(
        r"完整表見原文\s*<a class=\"cite\"[^>]*>\(\d+\)</a>。數字以該頁為準",
        equip,
    ), "equipment cite lost the clause period"
    dow1 = (DIST / "zh-Hant" / "archive" / "dow1" / "index.html").read_text(encoding="utf-8")
    dow1_body = re.sub(r'<section class="sources-note"[\s\S]*?</section>', "", dow1.split("<article", 1)[-1])
    assert "核實來源" not in dow1_body
    assert "上述 Campaign overview" not in dow1_body
    for para in re.findall(r"<p>(.*?)</p>", dow1_body, flags=re.S):
        plain = re.sub(r"<[^>]+>", "", para).strip()
        assert not plain.startswith("核實"), plain[:40]
    series_reviews = (DIST / "zh-Hant" / "archive" / "series-reviews" / "index.html").read_text(encoding="utf-8")
    series_body = re.sub(
        r'<section class="sources-note"[\s\S]*?</section>',
        "",
        series_reviews.split("<article", 1)[-1],
    )
    assert "各條" not in series_body
    process_hits = []
    process_needles = ("Firecrawl", "pdftotext", "指南正文", "打開 20", "打开 20", "— 修訂 20", "— 修订 20", "– 修訂 20", "– 修订 20")
    body_needles = ("頁末", "页末", "指南 id=", "Firecrawl", "用來警示", "目錄列出同樣關卡順序")
    editor_needles = ("Games Press 要登入", "搜尋曾見", "未作為公開正本", "標：升級政策")
    index_paths = sorted((DIST / "assets").glob("search-index*.json"))
    assert {f"search-index-{loc}.json" for loc in LOCALES} <= {path.name for path in index_paths}
    for path in index_paths:
        index_text = path.read_text(encoding="utf-8")
        for needle in process_needles + editor_needles:
            if needle in index_text:
                process_hits.append(f"{path.name}:{needle}")
    for path in DIST.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if "<article" not in text:
            continue
        article = text.split("<article", 1)[-1].split("</article>", 1)[0]
        for needle in process_needles:
            if needle in article:
                process_hits.append(f"{path.relative_to(DIST)}:{needle}")
        body = re.sub(r'<section class="sources-note"[\s\S]*?</section>', "", article)
        for needle in body_needles + editor_needles:
            if needle in body:
                process_hits.append(f"{path.relative_to(DIST)}:body:{needle}")
        for para in re.findall(r"<p>.*?</p>", body, flags=re.S):
            if 'class="cite"' not in para:
                continue
            plain = re.sub(r'<a class="cite"[^>]*>\(\d+\)</a>', "", para)
            plain = re.sub(r"<[^>]+>", "", plain)
            plain = re.sub(r"[\s：:；;、，,。．()（）]", "", plain)
            if plain in {"", "香港時間", "任務例", "補充手冊", "Feral手冊", "上述PDF", "各關等", "SteamDE商店頁", "同上Campaign頁", "同上官方PDF", "StrategyWikiControls"}:
                process_hits.append(f"{path.relative_to(DIST)}:cite-only:{plain or 'cites'}")
    assert not process_hits, process_hits[:8]
    reviews = (DIST / "zh-Hant" / "archive" / "series-reviews" / "index.html").read_text(encoding="utf-8")
    for wiki in (
        "https://en.wikipedia.org/wiki/Warhammer_40,000:_Dawn_of_War",
        "https://en.wikipedia.org/wiki/Warhammer_40,000:_Dawn_of_War_–_Winter_Assault",
        "https://en.wikipedia.org/wiki/Warhammer_40,000:_Dawn_of_War_–_Dark_Crusade",
        "https://en.wikipedia.org/wiki/Warhammer_40,000:_Dawn_of_War_–_Soulstorm",
    ):
        assert wiki in reviews, wiki
    sample, sample_note = lift_sources("來源：https://en.wikipedia.org/wiki/Foo_(bar)\n", "zh-Hant")
    assert "Foo_(bar)" in sample_note
    assert "badge-pair" in badge_from_plain("公式対この AMA")
    assert "badge-ama" in badge_from_plain("公式対この AMA")
    assert section_kind("Official multiplayer AMA blog") == "official"
    assert section_kind("官方多人 AMA 網誌") == "official"
    assert section_kind("Developer AMA addendum") == "ama"
    assert section_kind("開發者 AMA 補充") == "ama"
    assert section_kind("開發者專訪") == "plain"
    assert section_kind("开发者专访") == "plain"
    assert section_kind("開発者インタビュー") == "plain"
    assert section_kind("개발자 인터뷰") == "plain"
    assert section_kind("Key developer interviews") == "plain"
    interview_titles = {
        "zh-Hant": "開發者專訪",
        "zh-Hans": "开发者专访",
        "en": "Key developer interviews",
        "ja": "開発者インタビュー",
        "ko": "개발자 인터뷰",
    }
    ama_titles = {
        "zh-Hant": "開發者 AMA 補充（官方陳述，第三方轉寫）",
        "zh-Hans": "开发者 AMA 补充（官方陈述，第三方转写）",
        "en": "Developer AMA addendum (official statements, third-party transcription)",
        "ja": "開発者 AMA 補足（公式発言、第三者の書き起こし）",
        "ko": "개발자 AMA 보완（공식 발언, 제3자 전사）",
    }
    blog_titles = {
        "zh-Hant": "官方多人 AMA 網誌",
        "zh-Hans": "官方多人 AMA 博客",
        "en": "Official multiplayer AMA blog",
        "ja": "公式サイトのマルチプレイ AMA",
        "ko": "공식 멀티플레이 AMA",
    }

    def section_class_for_h2(html: str, title: str) -> str:
        match = re.search(
            r'<section class="block block-([^"]+)" id="[^"]*">'
            r'(?:<p class="kicker">.*?</p>)?'
            rf"<h2[^>]*>{re.escape(title)}</h2>",
            html,
        )
        assert match, title
        return match.group(1)

    painter_order = ("where", "tools", "demo", "launch", "idle", "ama", "presets")

    def painter_slot(title: str) -> str | None:
        if "AMA" in title:
            return "ama"
        if re.search(r"哪裡可以用|能用在哪些|Where schemes|使えるモード|캠페인 밖", title):
            return "where"
        if re.search(r"塗裝工具|涂装工具|Painter tools|塗装ツール|도색 도구", title):
            return "tools"
        if re.search(r"展示版|Demo, save|体験版|체험판", title):
            return "demo"
        if re.search(r"上市更新|Launch changelog|発売時の更新|출시 변경", title):
            return "launch"
        if re.search(r"閒置動畫|待机动画|Idle animations|待機アニメーション|대기 애니메이션", title):
            return "idle"
        if re.search(r"29|Presets|プリセット|프리셋", title):
            return "presets"
        return None

    for loc in LOCALES:
        diaries = (DIST / loc / "dev-diaries" / "index.html").read_text(encoding="utf-8")
        assert section_class_for_h2(diaries, interview_titles[loc]) == "plain", loc
        assert section_class_for_h2(diaries, blog_titles[loc]) == "official", loc
        painter = (DIST / loc / "army-painter" / "index.html").read_text(encoding="utf-8")
        assert section_class_for_h2(painter, ama_titles[loc]) == "ama", loc
        titles = re.findall(r"<h2[^>]*>([^<]+)</h2>", painter)
        slots = [slot for title in titles if (slot := painter_slot(title))]
        assert tuple(slots) == painter_order, (loc, slots)
    assert "badge-pair" in badge_from_plain("공식 대 이 AMA")
    assert "badge-pair" in badge_from_plain("公式対第三者")
    assert "badge-pair" not in badge_from_plain("第三方（wiki，預覽版 tooltip）")
    kept_bullet, _bullet_note = lift_sources(
        "來源：https://example.com/a\n\n- 這是攻略句，見 https://example.com/b 的說明。\n",
        "zh-Hant",
    )
    assert "這是攻略句" in kept_bullet
    prose_kept, _prose_note = lift_sources("- 核實來源：每條主張下顯示 URL，不是頁腳。\n", "zh-Hant")
    assert "核實" not in prose_kept
    assert "每條主張" not in prose_kept
    # In-memory tests using sample data (leaves content/pending.json and content/unit-changes.json untouched).
    cite_re = re.compile(
        r'<a class="cite" href="#src-(\d+)" id="(cite-\d+(?:-\d+)?)" aria-label="[^"]*">\(\1\)</a>'
    )

    def unresolved(text: str) -> list[str]:
        ids = set(re.findall(r'id="(src-\d+)"', text))
        return [href for href in re.findall(r'href="#(src-\d+)"', text) if href not in ids]

    def duplicate_ids(text: str) -> list[str]:
        found = re.findall(r'\bid="([^"]+)"', text)
        return sorted({item for item in found if found.count(item) > 1})

    prior_note = lift_sources("來源：https://example.com/already-there\n", "zh-Hant")[1]
    pending_sample = {
        "items": [
            {
                "bucket": "research",
                "at": "2026-12-01T10:00:00+08:00",
                "claim": {"zh-Hant": "主張見 https://example.com/claim-inline 。"},
                "author": "tester",
                "urls": ["https://example.com/pending-a", "https://example.com/pending-b"],
                "why": "尚未有第二來源。",
            },
            {
                "bucket": "verify",
                "at": "2026-12-01T11:00:00+08:00",
                "claim": "較新的主張。",
                "urls": ["https://example.com/pending-a"],
                "why": "重複來源應共用編號。",
            },
        ]
    }
    inbox_html, inbox_note = render_inbox("zh-Hant", prior_note, pending_sample)
    inbox_page = f"<article>{inbox_html}{inbox_note}</article>"
    assert inbox_note.count('class="sources-note"') == 1
    assert "https://example.com/already-there" in inbox_note
    assert 'id="src-1"' in inbox_note and 'href="#src-2"' in inbox_html
    inbox_cites = cite_re.findall(inbox_html)
    assert len(inbox_cites) >= 4, inbox_cites
    assert inbox_html.count('href="#src-3"') == 2
    assert 'id="cite-3-2"' in inbox_html
    assert inbox_note.count('id="src-3"') == 1
    for url in (
        "https://example.com/claim-inline",
        "https://example.com/pending-a",
        "https://example.com/pending-b",
    ):
        assert url in inbox_note, url
        assert url not in inbox_html, url
    assert not article_has_bare_url(inbox_page), inbox_page
    assert not unresolved(inbox_page), unresolved(inbox_page)
    assert not duplicate_ids(inbox_page), duplicate_ids(inbox_page)
    bare_inbox, bare_note = render_inbox("zh-Hant", "", pending_sample)
    assert 'class="sources-note"' in bare_note
    assert not article_has_bare_url(f"<article>{bare_inbox}{bare_note}</article>")
    changes_sample = {
        "rows": [
            {
                "unit": "Boyz",
                "faction": "Orks",
                "patch_at": "2026-12-01",
                "verdict": "buff",
                "summary": "See https://example.com/unit-source.",
                "source": "https://example.com/unit-source",
            }
        ],
        "third_party": [
            {
                "source_name": "Example Tier",
                "url": "https://example.com/tier",
                "opened": "2026-12-01",
                "note": "Named list.",
            }
        ],
        "counters": [
            {"note": "Shoots back.", "url": "https://example.com/counter"},
        ],
    }
    comp_html, comp_note = render_competitive("zh-Hant", changes_sample)
    comp_page = f"<article>{comp_html}{comp_note}</article>"
    comp_cites = cite_re.findall(comp_html)
    assert len(comp_cites) >= 4, comp_cites
    assert 'id="cite-1"' in comp_html and 'id="cite-1-2"' in comp_html
    assert comp_note.count('id="src-1"') == 1
    assert "https://example.com/unit-source." not in comp_note
    assert re.search(r"</a>\.", comp_html)
    for url in (
        "https://example.com/unit-source",
        "https://example.com/tier",
        "https://example.com/counter",
    ):
        assert url in comp_note, url
        assert url not in comp_html, url
    assert not article_has_bare_url(comp_page), comp_page
    assert not unresolved(comp_page), unresolved(comp_page)
    assert not duplicate_ids(comp_page), duplicate_ids(comp_page)
    assert "暫未有實裝的單位平衡改動記錄" in render_competitive("zh-Hant", {"rows": []})[0]
    check_codex_nav(pages, archive)
    check_built_links()
    print("self-check ok", "archive notes", len(archive), "locales", len(pages))


if __name__ == "__main__":
    build()
