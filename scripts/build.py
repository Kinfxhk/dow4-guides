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
from pathlib import Path
from urllib.parse import urlparse

import markdown

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
DIST = ROOT / "dist"
SRC = ROOT / "src"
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

PLAY = ["gameplay-basics", "controls"]
STORY = ["characters-story", "campaign", "developer-ama"]
FACTIONS = ["factions", "commanders-equipment"]
MODES = ["last-stand", "skirmish-multiplayer", "army-painter"]
REF = ["official-updates", "competitive", "reviews", "not-yet-confirmed", "badge-legend", "disclaimer"]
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
    "characters-story",
    "last-stand",
    "skirmish-multiplayer",
    "developer-ama",
}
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
    ("research-index", "research-index.md", False),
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
        "wordmark": "戰錄",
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
            "play": "玩法",
            "story": "戰役與劇情",
            "factions": "派系",
            "modes": "模式",
            "archive": "系列檔案",
            "reference": "參考與標籤",
            "site": "網站",
        },
        "all_pages": "全部頁面（原清單）",
        "archive_note": "舊作筆記目前只以繁體中文收錄，沒有改寫，也沒有機器翻譯未核對的遊戲內容。",
        "archive_banner": "這是舊作研究筆記，不是 Dawn of War IV 主欄。主張維持筆記原文與其中的來源 URL。",
        "research_banner": "這份索引屬於舊作研究庫。Dawn of War IV 以本站主欄為準；索引裡若寫當時未核對 DoW IV，不要蓋過主欄。",
        "spoiler_summary": "舊作情節（含可能的結局）— 預設摺起",
        "ending_summary": "結局與 Boss 劇透",
        "ending_body": "本頁預設摺起結局。來源正文寫明不收錄結局，亦不收錄社交媒體上流傳的結局或 Boss 劇透。此區沒有另加結局。",
        "sources_stub": "來源表目前只有繁體中文，連結到研究時打開的 URL，沒有另譯。",
        "notes_stub": "建站說明（資訊架構）目前只有繁體中文。",
        "open_zh": "打開繁中原文",
        "zh_tag": "繁中",
        "footer_note": "獨立粉絲攻略，供查閱與準備解說。不是官方網站。",
        "not_found": "這頁不在戰錄裡。",
    },
    "zh-Hans": {
        "wordmark": "战录",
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
        "archive_note": "系列档案目前只有繁体中文研究笔记。这里不机器翻译未核对的游戏内容。",
        "archive_banner": "这是繁体中文旧作研究笔记，不是 Dawn of War IV 主栏。",
        "research_banner": "这份索引属于旧作研究库。Dawn of War IV 以本站主栏为准。",
        "spoiler_summary": "旧作情节（含可能的结局）— 默认折叠",
        "ending_summary": "结局与 Boss 剧透",
        "ending_body": "本页默认折起结局。来源正文写明不收录结局，也不收录社交媒体上流传的结局或 Boss 剧透。此区没有另加结局。",
        "sources_stub": "来源表目前只有繁体中文，链到研究时打开的 URL，没有另译。",
        "notes_stub": "建站说明（信息架构）目前只有繁体中文。",
        "open_zh": "打开繁中原文",
        "zh_tag": "繁中",
        "footer_note": "独立粉丝攻略，供查阅和准备解说。不是官方网站。",
        "not_found": "这一页不在战录里。",
    },
    "en": {
        "wordmark": "War Ledger",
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
            "play": "How to play",
            "story": "Campaign and story",
            "factions": "Factions",
            "modes": "Modes",
            "archive": "Series archive",
            "reference": "Reference and labels",
            "site": "Site",
        },
        "all_pages": "All pages (source list)",
        "archive_note": "The classic-series archive is currently Traditional Chinese research notes only. Those game facts are not machine-translated.",
        "archive_banner": "Traditional Chinese research note from the classic-series archive, not a Dawn of War IV page.",
        "research_banner": "This index belongs to the classic-series research set. Dawn of War IV lives in the main guide.",
        "spoiler_summary": "Classic-series plot (may include endings) — collapsed",
        "ending_summary": "Endings and boss spoilers",
        "ending_body": "Endings stay collapsed. The source page says it does not include endings or boss spoilers circulating on social media. Nothing was added here.",
        "sources_stub": "The source table is currently Traditional Chinese. It links the URLs opened while researching and is not translated here.",
        "notes_stub": "The site-structure notes are currently Traditional Chinese.",
        "open_zh": "Open the Traditional Chinese original",
        "zh_tag": "繁中",
        "footer_note": "An independent fan guide for lookup and commentary prep. Not an official site.",
        "not_found": "That page is not in the ledger.",
    },
    "ja": {
        "wordmark": "戦録",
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
            "play": "遊び方",
            "story": "キャンペーンと物語",
            "factions": "勢力",
            "modes": "モード",
            "archive": "シリーズ資料庫",
            "reference": "参照とラベル",
            "site": "サイト",
        },
        "all_pages": "全ページ（元の一覧）",
        "archive_note": "シリーズ資料庫は現在、繁体字中国語の調査ノートのみです。未照合のゲーム内容は機械翻訳していません。",
        "archive_banner": "これは繁体字中国語の旧作調査ノートであり、Dawn of War IV の主ページではありません。",
        "research_banner": "この索引は旧作の調査庫です。Dawn of War IV は主ガイドを見てください。",
        "spoiler_summary": "旧作の筋（結末を含む場合あり）— 折りたたみ",
        "ending_summary": "結末とボスのネタバレ",
        "ending_body": "結末は折りたたんだままです。元ページは結末も、SNS 上の結末やボスネタバレも載せていないと書いています。ここにも追加していません。",
        "sources_stub": "出典表は現在、繁体字中国語のみです。調査時に開いた URL へのリンクで、ここでは翻訳していません。",
        "notes_stub": "サイト構成メモは現在、繁体字中国語のみです。",
        "open_zh": "繁体字の原文を開く",
        "zh_tag": "繁中",
        "footer_note": "調べものと解説の下準備のための、独立したファンガイドです。公式サイトではありません。",
        "not_found": "そのページは戦録にありません。",
    },
    "ko": {
        "wordmark": "전록",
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
        "archive_note": "시리즈 자료는 현재 번체 중국어 연구 노트만 있습니다. 대조하지 않은 게임 내용은 기계 번역하지 않았습니다.",
        "archive_banner": "번체 중국어 구작 연구 노트이며, Dawn of War IV 본문이 아닙니다.",
        "research_banner": "이 색인은 구작 연구 목록입니다. Dawn of War IV 는 본 가이드를 보세요.",
        "spoiler_summary": "구작 줄거리（결말이 있을 수 있음）— 접힘",
        "ending_summary": "결말과 보스 스포일러",
        "ending_body": "결말은 접어 둡니다. 원문은 결말을 싣지 않으며, 소셜 미디어에 도는 결말이나 보스 스포일러도 싣지 않는다고 적습니다. 여기에도 더하지 않았습니다.",
        "sources_stub": "출처표는 현재 번체 중국어만 있습니다. 조사할 때 연 URL 로 이어지며, 여기서 번역하지 않았습니다.",
        "notes_stub": "사이트 구성 메모는 현재 번체 중국어만 있습니다.",
        "open_zh": "번체 원문 열기",
        "zh_tag": "繁中",
        "footer_note": "찾아보고 해설을 준비하는 독립 팬 가이드입니다. 공식 사이트가 아닙니다.",
        "not_found": "그 페이지는 전록에 없습니다.",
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
    if re.search(r"\bvs\.?\b|對|对|対|대", plain, re.I):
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
        parts = re.split(r"\s*(?:vs\.?|對|对|対|대)\s*", plain, maxsplit=1, flags=re.I)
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
        url = match.group(0)
        trim = ""
        while url and url[-1] in ".,;:，。、":
            trim = url[-1] + trim
            url = url[:-1]
        return f"[{url}]({url}){trim}"

    return re.sub(r"(?<![\(\"\[])https?://[^\s<>\])]+", repl, text)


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
    if path.endswith("SOURCES.md"):
        return f"{BASE}/zh-Hant/sources/{suffix}"
    if path.endswith("SITE-IA.md"):
        return f"{BASE}/zh-Hant/site-notes/{suffix}"
    if path.endswith(".md"):
        slug = path.split("/")[-1][:-3]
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
        return f'href="{esc(resolve(html.unescape(match.group(1)), locale))}"'

    return re.sub(r'href="([^"]+)"', repl, doc)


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
HOST_LABELS = {
    "store.steampowered.com": "Steam",
    "api.steampowered.com": "Steam API",
    "cdn.akamai.steamstatic.com": "Steam manual",
    "www.deepsilver.com": "Deep Silver",
    "deepsilver.com": "Deep Silver",
    "presse.plaion.com": "PLAION",
    "press.plaion.com": "PLAION",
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
}
SRC_LABEL = re.compile(
    r"^(?P<pre>.{0,24}?)(?P<label>來源|来源|Sources?|出典|출처)"
    r"\s*(?:（[^）\n]{0,16}）|\([^)\n]{0,16}\))?\s*[:：]\s*(?P<rest>.*)$",
    re.I,
)
URL_FIND = re.compile(r"https?://[A-Za-z0-9\-._~:/?#\[\]@!$&'*+,;=%]+")


def clean_url(url: str) -> str:
    return url.rstrip(".,;:，。、)")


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


def is_bare_url_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.startswith(("|", "#", ">", "```")):
        return False
    body = stripped[2:].strip() if stripped.startswith("- ") else stripped
    if not body.startswith(("http://", "https://")):
        return False
    return bool(line_urls(body))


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


def lift_sources(body: str, locale: str) -> tuple[str, str]:
    """Move source lines out of the prose and into a bottom note."""
    lines = body.splitlines()
    kept: list[str] = []
    sources: list[dict] = []
    by_key: dict[str, int] = {}
    cite_counts: dict[int, int] = {}
    last_numbers: list[int] = []
    page_methods: list[str] = []
    inline_source = re.compile(
        r"^(?P<before>.+?)(?<![A-Za-z])(?P<label>來源|来源|Sources?|出典|출처)"
        r"\s*(?:（[^）\n]{0,16}）|\([^)\n]{0,16}\))?\s*[:：]\s*(?P<rest>\S.*)$",
        re.I,
    )
    index = 0
    while index < len(lines):
        line = lines[index]
        inline = inline_source.match(line.strip()) if not source_line_match(line) else None
        if inline and inline.group("before").strip():
            kept.append(inline.group("before").rstrip())
            line = f'{inline.group("label")}：{inline.group("rest")}'
        if not (source_line_match(line) or is_bare_url_line(line)):
            kept.append(line)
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
                if look < len(lines) and (
                    is_bare_url_line(lines[look]) or (lines[look].strip().startswith("- ") and line_urls(lines[look]))
                ):
                    block.append(nxt)
                    index += 1
                    continue
                break
            if is_bare_url_line(nxt) or (nxt.strip().startswith("- ") and line_urls(nxt)):
                block.append(nxt)
                index += 1
                continue
            break
        block_text = "\n".join(block)
        urls = line_urls(block_text)
        note = clean_source_note(block_text)
        if not urls and re.search(r"同上|上述", note) and last_numbers:
            marks = " ".join(
                cite_html(number, sources[number - 1]["label"], next_cite_id(number, cite_counts))
                for number in last_numbers
            )
            _attach_cites(kept, " " + marks)
            if note and note not in page_methods:
                page_methods.append(note)
            continue
        if not urls:
            number = len(sources) + 1
            sources.append(
                {
                    "n": number,
                    "url": "",
                    "label": note[:36] or SRC_UI[locale]["heading"],
                    "when": opened_time(block_text),
                    "note": note,
                }
            )
            cite_counts[number] = 0
            _attach_cites(kept, " " + cite_html(number, sources[-1]["label"], next_cite_id(number, cite_counts)))
            last_numbers = [number]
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
        _attach_cites(kept, " " + " ".join(pieces))
        last_numbers = numbers
    ui = SRC_UI[locale]
    items = []
    for source in sources:
        when = source["when"]
        method = source["note"]
        if when and when in method:
            when = ""
        when_html = f'<span class="src-when">{esc(source["when"])}</span>' if when else ""
        method_html = f'<span class="src-method">{esc(method)}</span>' if method else ""
        url_html = ""
        if source["url"]:
            url_html = (
                f'<a class="src-url" href="{esc(source["url"])}" target="_blank" rel="noopener noreferrer">'
                f'{esc(source["url"])}</a> '
            )
        items.append(
            f'<li id="src-{source["n"]}">'
            f'<a class="src-back" href="#cite-{source["n"]}" aria-label="{esc(source["label"])}">({source["n"]})</a> '
            f'<span class="src-label">{esc(source["label"])}</span> '
            f"{url_html}{when_html}{method_html}"
            f"</li>"
        )
    listing = f'<ol class="src-list">{"".join(items)}</ol>' if items else ""
    if page_methods:
        method_block = "<ul>" + "".join(f"<li>{esc(item)}</li>" for item in page_methods) + "</ul>"
    else:
        method_block = (
            f'<p>{esc(ui["standing"])} '
            f'<a href="{page_url(locale, "badge-legend")}">{esc(ui["legend"])}</a></p>'
        )
    note = (
        f'<section class="sources-note" aria-labelledby="page-sources">'
        f'<h2 id="page-sources">{esc(ui["heading"])}</h2>'
        f"{listing}"
        f'<h3>{esc(ui["method"])}</h3>'
        f"{method_block}"
        f"</section>"
    )
    return "\n".join(kept).strip() + "\n", note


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


def section_kind(title: str) -> str:
    if re.search(r"新手|初心|초보|beginner|for new players|入門|入门", title, re.I):
        return "beginner"
    if re.search(r"進階|进阶|advanced|hardcore|上級|深入|고급|하드코어", title, re.I):
        return "advanced"
    if "AMA" in title or any(word in title for word in ("開發者", "开发者", "開発者", "개발자")):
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


def chart_row(steps: list[str]) -> str:
    items = []
    for index, step in enumerate(steps):
        arrow = '<span class="chart-arrow" aria-hidden="true"></span>' if index < len(steps) - 1 else ""
        items.append(f'<li><span class="chart-box">{step}</span>{arrow}</li>')
    return f'<ol class="chart">{"".join(items)}</ol>'


def flow_block(title: str, steps: list[str], caption: str) -> str:
    return (
        f'<div class="flow-wrap"><p class="flow-title">{esc(title)}</p>'
        f"{chart_row(steps)}<p class=\"flow-note\">{caption}</p></div>"
    )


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
    notes = {
        "zh-Hant": "與下面的編號清單相同。",
        "zh-Hans": "与下面的编号清单相同。",
        "en": "The same order as the numbered list below.",
        "ja": "下の番号リストと同じ順です。",
        "ko": "아래 번호 목록과 같은 순서입니다.",
    }
    return flow_block(titles[locale], steps, esc(notes[locale]))


def claim_flow(locale: str) -> str:
    labels = {
        "zh-Hant": ("如何讀一條主張", "官方", "第三方", "尚未確認", "待研究", "待核實", "待整理", "收件匣三項不是官方或第三方。定義見本頁。"),
        "zh-Hans": ("如何读一条主张", "官方", "第三方", "尚未确认", "待研究", "待核实", "待整理", "收件匣三项不是官方或第三方。定义见本页。"),
        "en": ("How to read a claim", "Official", "Third-party", "Unconfirmed", "To research", "To verify", "To file", "The inbox three are not Official or Third-party. Defined on this page."),
        "ja": ("主張の読み方", "公式", "第三者", "未確認", "調査待ち", "照合待ち", "整理待ち", "受信箱の三つは公式でも第三者でもありません。定義はこのページにあります。"),
        "ko": ("주장을 읽는 법", "공식", "제3자", "미확인", "조사 대기", "확인 대기", "정리 대기", "보관함의 셋은 공식도 제3자도 아닙니다. 정의는 이 페이지에 있습니다."),
    }
    title, official, third, unconfirmed, research, verify, organize, note = labels[locale]
    claim_steps = {
        "zh-Hant": [f"已打開官方頁 → {official}", f"媒體、wiki、Reddit 或 X → {third}", f"未在已打開來源，或未在遊戲內核對 → {unconfirmed}"],
        "zh-Hans": [f"已打开官方页 → {official}", f"媒体、wiki、Reddit 或 X → {third}", f"未在已打开来源，或未进游戏核对 → {unconfirmed}"],
        "en": [f"Opened official page → {official}", f"Press, wiki, Reddit, or X → {third}", f"Not in an opened source, or not checked in-game → {unconfirmed}"],
        "ja": [f"公式ページを開いた → {official}", f"媒体、wiki、Reddit、X → {third}", f"開いた出典にない、またはゲーム内未照合 → {unconfirmed}"],
        "ko": [f"공식 페이지를 열음 → {official}", f"언론, 위키, Reddit, X → {third}", f"연 출처에 없거나 게임 안 미대조 → {unconfirmed}"],
    }[locale]
    inbox_steps = {
        "zh-Hant": [f"有線索，尚未調查 → {research}", f"已打開來源，尚未確認 → {verify}", f"有用，尚未寫進章節 → {organize}"],
        "zh-Hans": [f"有线索，尚未调查 → {research}", f"已打开来源，尚未确认 → {verify}", f"有用，尚未写进章节 → {organize}"],
        "en": [f"A lead, not yet investigated → {research}", f"Source opened, not confirmed → {verify}", f"Useful, not yet filed → {organize}"],
        "ja": [f"手がかりがあり未調査 → {research}", f"出典は開いたが未確認 → {verify}", f"有用だが節に未記載 → {organize}"],
        "ko": [f"단서가 있으나 미조사 → {research}", f"출처는 열었으나 미확인 → {verify}", f"유용하지만 절에 없음 → {organize}"],
    }[locale]
    inbox_label = {
        "zh-Hant": "收件匣（不是已核實的正文）",
        "zh-Hans": "收件匣（不是已核实的正文）",
        "en": "Inbox (not verified guide text)",
        "ja": "受信箱（確認済み本文ではない）",
        "ko": "보관함（확인된 본문 아님）",
    }[locale]
    return (
        f'<div class="flow-wrap"><p class="flow-title">{esc(title)}</p>'
        f"{chart_row([esc(step) for step in claim_steps])}"
        f'<p class="flow-title">{esc(inbox_label)}</p>'
        f"{chart_row([esc(step) for step in inbox_steps])}"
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
        "zh-Hant": "官方。本頁已寫勝利靠這三步。這不是建造順序。",
        "zh-Hans": "官方。本页已写胜利靠这三步。这不是建造顺序。",
        "en": "Official. This page already says victory comes from these three steps. This is not a build order.",
        "ja": "公式。このページにある三段階です。建設順ではありません。",
        "ko": "공식. 이 페이지에 적힌 세 단계입니다. 건설 순서가 아닙니다.",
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
        "zh-Hant": "第三方。PC Games 寫開發者建議此順序，並寫可按任意順序。不是官方強制路線。序章是教學兩關。",
        "zh-Hans": "第三方。PC Games 写开发者建议此顺序，并写可按任意顺序。不是官方强制路线。序章是教学两关。",
        "en": "Third-party. PC Games reports this developer-suggested order and says any order is allowed. Not an official mandate. The prologue is two teaching missions.",
        "ja": "第三者。PC Games がこの開発者推奨順と、任意の順でよいと書いています。公式の強制ルートではありません。序章は導入の2関です。",
        "ko": "제3자. PC Games가 이 개발자 권장 순서와, 아무 순서로도 가능하다고 적습니다. 공식 필수 루트가 아닙니다. 프롤로그는 학습용 두 임무입니다.",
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
        f'<p class="flow-note">{esc("順序依本頁總覽表。年份只標本頁已寫的 2004。Definitive Edition 與 Dawn of War IV 不在這張表。")}</p></div>'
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
        if slug == "research-index":
            banners += f'<p class="callout">{esc(ui["research_banner"])}</p>'
        if slug == "series-modes":
            banners += series_flow()
        if spoil:
            article = (
                f'<details class="spoiler-gate"><summary>{esc(ui["spoiler_summary"])}</summary>'
                f'<div class="prose">{article}</div></details>'
            )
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
    if slug in ("sources", "site-notes"):
        return "reference"
    return "reference"


def is_open(gid: str, current: str, kind: str) -> bool:
    if gid == "start":
        return True
    if kind == "home":
        return False
    if kind == "archive" and gid == "archive":
        return True
    if kind == "archive-index" and gid == "archive":
        return True
    if gid == "reference" and current in ("sources", "site-notes", *REF):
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
    return f'<a href="{url}"{current_attr}{klass}>{esc(title)}</a>' + sublink_block(locale, slug, pages)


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


def format_hk(at: str, locale: str) -> str:
    date, _, rest = at.partition("T")
    clock = rest[:5]
    return f"{date} {clock} {UI[locale]['hk_time']}"


def update_target(entry: dict, locale: str, pages: dict, archive: dict, ui: dict) -> tuple[str, str]:
    """Return (href, title). href may be empty for a site-chrome note."""
    kind = entry.get("kind") or "dow4"
    slug = entry.get("slug") or ""
    if kind == "archive" and slug:
        title = archive[slug]["title"]
        return archive_url(slug), title
    if slug == "sources":
        return f"{BASE}/zh-Hant/sources/", ui["sources_label"]
    if slug == "site-notes":
        return f"{BASE}/zh-Hant/site-notes/", ui["site_notes_label"]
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
                scope = entry.get("scope") or "page"
                if scope == "section" and entry.get("section_id"):
                    section = entry.get("section") or {}
                    if isinstance(section, dict):
                        section_label = section.get(locale) or section.get(DEFAULT) or ""
                    else:
                        section_label = str(section)
                    where = esc(section_label)
                    if href:
                        where = f'<a href="{href}#{esc(entry["section_id"])}">{where}</a>'
                else:
                    where = esc(ui["whole_page"])
                note = ""
                if entry.get("note_key") == "first":
                    note = esc(ui["first_publish"])
                elif isinstance(entry.get("note"), dict):
                    note = esc(entry["note"].get(locale) or entry["note"].get(DEFAULT) or "")
                elif isinstance(entry.get("note"), str):
                    note = esc(entry["note"])
                note_html = f'<span class="update-note">{note}</span>' if note else ""
                page_bit = f'<span class="update-page">{page_html}</span>' if page_html else ""
                where_html = f'<span class="update-where">{esc(ui["where"])}: {where}</span>' if page_html else ""
                items.append(
                    "<li>"
                    f'<span class="update-body">{page_bit}'
                    f"{where_html}"
                    f"{note_html}</span>"
                    "</li>"
                )
            chunks.append(
                f'<h4 class="update-when"><time datetime="{esc(at)}">{esc(format_hk(at, locale))}</time></h4>'
                f'<ul class="update-list">{"".join(items)}</ul>'
            )
        blocks.append(
            f'<section class="update-group">'
            f'<h3>{icon(key)}<span>{esc(ui["groups"][key])}</span></h3>'
            + "".join(chunks)
            + "</section>"
        )
    return (
        f'<section class="updates" aria-labelledby="recent-updates">'
        f'<h2 id="recent-updates">{esc(ui["updates_title"])}</h2>'
        + "".join(blocks)
        + "</section>"
    )


INBOX_UI = {
    "zh-Hant": {
        "title": "待核實收件匣",
        "lead": "此匣與攻略正文分開。每一條都是來源裡的主張，不是已核實的事實。沒有來源 URL 的材料不收。",
        "empty": "目前沒有項目。",
        "buckets": {
            "research": ("待研究", "inbox-research", "有線索，尚未調查。"),
            "verify": ("待核實", "inbox-verify", "已記下主張並打開來源，尚未經官方或第二個獨立來源確認。"),
            "organize": ("待整理", "inbox-organize", "材料有用，尚未寫進對應的攻略節。"),
        },
    },
    "zh-Hans": {
        "title": "待核实收件匣",
        "lead": "此匣与攻略正文分开。每一条都是来源里的主张，不是已核实的事实。没有来源 URL 的材料不收。",
        "empty": "目前没有项目。",
        "buckets": {
            "research": ("待研究", "inbox-research", "有线索，尚未调查。"),
            "verify": ("待核实", "inbox-verify", "已记下主张并打开来源，尚未经官方或第二个独立来源确认。"),
            "organize": ("待整理", "inbox-organize", "材料有用，尚未写进对应的攻略节。"),
        },
    },
    "en": {
        "title": "Inbox",
        "lead": "This inbox is separate from the guide. Each row is a claim from a source, not a confirmed fact. Items without a source URL are not listed.",
        "empty": "No items.",
        "buckets": {
            "research": ("To research", "inbox-research", "A lead exists and has not been investigated."),
            "verify": ("To verify", "inbox-verify", "The claim is recorded and the source was opened, and it is not confirmed by an official source or a second independent source."),
            "organize": ("To file", "inbox-organize", "The material is useful and is not yet written into the right section."),
        },
    },
    "ja": {
        "title": "受信箱",
        "lead": "この受信箱は攻略本文とは別です。各行は出典上の主張であり、確認済みの事実ではありません。出典 URL のない材料は載せません。",
        "empty": "項目はありません。",
        "buckets": {
            "research": ("調査待ち", "inbox-research", "手がかりがあり、まだ調べていません。"),
            "verify": ("照合待ち", "inbox-verify", "主張を記録し出典を開きましたが、公式か別の独立出典では確認していません。"),
            "organize": ("整理待ち", "inbox-organize", "有用ですが、対応する節にまだ書いていません。"),
        },
    },
    "ko": {
        "title": "보관함",
        "lead": "이 함은 공략 본문과 따로입니다. 각 줄은 출처의 주장이며, 확인된 사실이 아닙니다. 출처 URL이 없는 자료는 올리지 않습니다.",
        "empty": "항목이 없습니다.",
        "buckets": {
            "research": ("조사 대기", "inbox-research", "단서가 있으나 아직 조사하지 않았습니다."),
            "verify": ("확인 대기", "inbox-verify", "주장을 적고 출처를 열었으나, 공식이나 다른 독립 출처로 확인하지 않았습니다."),
            "organize": ("정리 대기", "inbox-organize", "유용하지만 해당 절에 아직 쓰지 않았습니다."),
        },
    },
}


def render_inbox(locale: str) -> str:
    ui = INBOX_UI[locale]
    data = json.loads((CONTENT / "pending.json").read_text(encoding="utf-8"))
    items = data.get("items") or []
    if not isinstance(items, list):
        raise SystemExit("content/pending.json items must be a list")
    def field(value: object) -> str:
        if isinstance(value, dict):
            return str(value.get(locale) or value.get(DEFAULT) or "")
        return str(value or "")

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
                urls = "".join(
                    f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(url)}</a> '
                    for url in row["urls"]
                )
                author = f'<span>{esc(field(row.get("author")))}</span>' if row.get("author") else ""
                lis.append(
                    "<li>"
                    f'<time datetime="{esc(row["at"])}">{esc(format_hk(row["at"], locale))}</time> '
                    f'<span>{esc(field(row.get("claim")))}</span> '
                    f"{author}{urls}"
                    f'<span>{esc(field(row.get("why")))}</span>'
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
    return (
        f'<section class="inbox" id="inbox" aria-labelledby="inbox-title">'
        f'<h2 id="inbox-title">{esc(ui["title"])}</h2>'
        f'<p>{esc(ui["lead"])}</p>'
        + "".join(blocks)
        + "</section>"
    )


def accordion(locale: str, current: str, kind: str, prefix: str, pages: dict, index_bits: dict, archive: dict) -> str:
    ui = UI[locale]
    bits = index_bits[locale]
    panels: list[tuple[str, str]] = []

    start_chart = reading_flow(bits["start_html"], locale) if prefix == "home" else ""
    start = (
        f'<p class="acc-source">{esc(bits["start_title"])}</p>'
        f"{start_chart}"
        f'<div class="prose">{bits["start_html"]}</div>'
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
    ref_links += (
        f'<li><a href="{BASE}/zh-Hant/sources/">{esc(ui["sources_label"])}</a>'
        + (f' <span class="lang-tag">{esc(ui["zh_tag"])}</span>' if locale != "zh-Hant" else "")
        + "</li>"
        f'<li><a href="{BASE}/zh-Hant/site-notes/">{esc(ui["site_notes_label"])}</a>'
        + (f' <span class="lang-tag">{esc(ui["zh_tag"])}</span>' if locale != "zh-Hant" else "")
        + "</li>"
    )
    nested = (
        f'<details class="acc"><summary><span class="acc-title">{esc(ui["all_pages"])}</span>'
        f'<span class="acc-chev" aria-hidden="true"></span></summary>'
        f'<div class="acc-panel prose">{bits["list_html"]}</div></details>'
        f'<div class="prose">{bits["sources_html"]}</div>'
    )
    panels.append(("reference", f'<ul class="menu-list">{ref_links}</ul>{nested}'))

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
        elif kind in ("sources", "site-notes"):
            href = f"{BASE}/{loc}/{current}/"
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
    elif kind in ("sources", "site-notes"):
        for loc in LOCALES:
            tags.append(f'<link rel="alternate" hreflang="{loc}" href="{abs_url(f"{BASE}/{loc}/{current}/")}">')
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
        forms = [form for form in entry["forms"] if form["locale"] == locale]
        distinct = [form for form in forms if form["official"].casefold() != entry["en"].casefold()]
        mark = bool(distinct) or len(forms) > 1
        terms.append({"en": entry["en"], "mark": mark, "forms": forms if mark else []})
    if not any(term["mark"] for term in terms):
        return ""
    labels = {
        "zh-Hant": {"close": "關閉", "official": "官方", "english": "英文", "hk": "香港時間"},
        "zh-Hans": {"close": "关闭", "official": "官方", "english": "英文", "hk": "香港时间"},
        "ja": {"close": "閉じる", "official": "公式", "english": "英語", "hk": "香港時間"},
        "ko": {"close": "닫기", "official": "공식", "english": "영어", "hk": "홍콩 시간"},
    }
    payload = dict(labels[locale])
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
    <span class="brand-text"><span class="wordmark">{esc(ui["wordmark"])}</span><span class="brand-sub">Dawn of War IV</span></span>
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
<main id="content">
{body}
</main>
</div>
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
        f'<a href="{page_url(locale, "badge-legend")}">{esc(UI[locale]["groups"]["reference"])}</a>'
        f'<a href="{BASE}/zh-Hant/sources/">{esc(ui["sources_label"])}</a></p>'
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
        "kicker": "最新官方更新",
        "no_patch": "目前尚未核實到官方遊戲更新說明。",
        "not_patch": "這是其他官方公告，不是遊戲更新說明。",
        "page": "官方更新說明",
        "comp": "競技：單位強度與克制",
        "announce": "其他官方公告",
        "patch_word": "更新說明",
        "empty_patch": "目前尚未核實到官方遊戲更新說明。下面只列已打開的官方公告。",
        "empty_units": "尚未有已核實資料。",
        "unit_cols": ("單位", "派系", "最近官方更新", "判定", "原文要旨", "來源"),
        "third": "第三方強度／梯隊",
        "third_note": "這一欄不是本站的排名。必須有具名來源與日期。目前沒有。",
        "counter": "克制",
        "counter_note": "克制只在有來源時記入。目前沒有。",
        "newer": "較新的在前。",
    },
    "zh-Hans": {
        "kicker": "最新官方更新",
        "no_patch": "目前尚未核实到官方游戏更新说明。",
        "not_patch": "这是其他官方公告，不是游戏更新说明。",
        "page": "官方更新说明",
        "comp": "竞技：单位强度与克制",
        "announce": "其他官方公告",
        "patch_word": "更新说明",
        "empty_patch": "目前尚未核实到官方游戏更新说明。下面只列已打开的官方公告。",
        "empty_units": "尚未有已核实资料。",
        "unit_cols": ("单位", "阵营", "最近官方更新", "判定", "原文要旨", "来源"),
        "third": "第三方强度／梯队",
        "third_note": "这一栏不是本站的排名。必须有具名来源与日期。目前没有。",
        "counter": "克制",
        "counter_note": "克制只在有来源时记入。目前没有。",
        "newer": "较新的在前。",
    },
    "en": {
        "kicker": "Latest official update",
        "no_patch": "No official game update note has been verified yet.",
        "not_patch": "This is another official announcement, not a game update note.",
        "page": "Official update notes",
        "comp": "Competitive: unit strength and counters",
        "announce": "Other official announcement",
        "patch_word": "Update note",
        "empty_patch": "No official game update note has been verified yet. The list below is opened official announcements only.",
        "empty_units": "No verified data yet.",
        "unit_cols": ("Unit", "Faction", "Latest official update", "Reading", "What the note says", "Source"),
        "third": "Third-party strength / tier",
        "third_note": "This column is not this site’s ranking. It needs a named source and a date. There is none yet.",
        "counter": "Counters",
        "counter_note": "A counter is recorded only with a source. There is none yet.",
        "newer": "Newer first.",
    },
    "ja": {
        "kicker": "最新の公式更新",
        "no_patch": "公式のゲーム更新説明は、まだ確認できていません。",
        "not_patch": "これは他の公式告知であり、ゲーム更新説明ではありません。",
        "page": "公式更新説明",
        "comp": "対戦：ユニットの強さと相性",
        "announce": "その他の公式告知",
        "patch_word": "更新説明",
        "empty_patch": "公式のゲーム更新説明は、まだ確認できていません。下は開いた公式告知だけです。",
        "empty_units": "確認できた資料はまだありません。",
        "unit_cols": ("ユニット", "勢力", "最近の公式更新", "判定", "原文の要旨", "出典"),
        "third": "第三者の強度／ティア",
        "third_note": "この欄は本サイトの順位ではありません。記名出典と日付が必要です。今はありません。",
        "counter": "相性",
        "counter_note": "相性は出典があるときだけ記します。今はありません。",
        "newer": "新しい順。",
    },
    "ko": {
        "kicker": "최신 공식 업데이트",
        "no_patch": "공식 게임 업데이트 설명은 아직 확인하지 못했습니다.",
        "not_patch": "이것은 다른 공식 공지이며, 게임 업데이트 설명이 아닙니다.",
        "page": "공식 업데이트 설명",
        "comp": "경쟁: 유닛 강도와 상성",
        "announce": "다른 공식 공지",
        "patch_word": "업데이트 설명",
        "empty_patch": "공식 게임 업데이트 설명은 아직 확인하지 못했습니다. 아래는 연 공식 공지만입니다.",
        "empty_units": "확인된 자료가 아직 없습니다.",
        "unit_cols": ("유닛", "진영", "최근 공식 업데이트", "판정", "원문 요지", "출처"),
        "third": "제3자 강도／티어",
        "third_note": "이 칸은 이 사이트의 순위가 아닙니다. 이름이 있는 출처와 날짜가 필요합니다. 지금은 없습니다.",
        "counter": "상성",
        "counter_note": "상성은 출처가 있을 때만 적습니다. 지금은 없습니다.",
        "newer": "최근 것이 앞입니다.",
    },
}


def steam_news_url(gid: str) -> str:
    return f"https://store.steampowered.com/news/app/2272360/view/{gid}"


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
            f'<section class="official-panel"><p class="eyebrow">{esc(copy["kicker"])}</p>'
            f'<p>{esc(copy["no_patch"])}</p></section>'
        )
    when = format_hk(shown["at"], locale)
    status = "" if patches else f'<p>{esc(copy["no_patch"])}</p>'
    kind_line = "" if shown.get("kind") == "patch" else f'<p>{esc(copy["not_patch"])}</p>'
    return (
        f'<section class="official-panel" aria-labelledby="official-now">'
        f'<p class="eyebrow" id="official-now">{esc(copy["kicker"])}</p>'
        f"{status}"
        f'<p class="official-when"><time datetime="{esc(shown["at"])}">{esc(when)}</time></p>'
        f'<h2>{esc(shown["title"])}</h2>'
        f"{kind_line}"
        f'<p><a href="{steam_news_url(shown["gid"])}">Steam</a> '
        f'<a href="{page_url(locale, "official-updates")}">{esc(copy["page"])}</a></p>'
        f"</section>"
    )


def render_official_updates(locale: str) -> tuple[str, str]:
    copy = OFFICIAL_COPY[locale]
    lines = [copy["empty_patch"], "", copy["newer"], ""]
    for item in load_patch_entries():
        kind = copy["patch_word"] if item.get("kind") == "patch" else copy["announce"]
        lines.append(f'- {format_hk(item["at"], locale)}。{item["title"]}。{kind}。')
        lines.append(f'  來源：{steam_news_url(item["gid"])}')
        lines.append("")
    body, note = lift_sources("\n".join(lines), locale)
    return render_md(body, locale), note


def render_competitive(locale: str) -> tuple[str, str]:
    copy = OFFICIAL_COPY[locale]
    heads = "".join(f"<th>{esc(name)}</th>" for name in copy["unit_cols"])
    span = len(copy["unit_cols"])
    table = (
        f'<div class="table-wrap"><table><thead><tr>{heads}</tr></thead>'
        f'<tbody><tr><td colspan="{span}">{esc(copy["empty_units"])}</td></tr></tbody></table></div>'
    )
    changes = json.loads((CONTENT / "unit-changes.json").read_text(encoding="utf-8"))
    rows = changes.get("rows") or []
    if rows:
        body_rows = []
        for row in rows:
            body_rows.append(
                "<tr>"
                + "".join(
                    f"<td>{esc(str(row.get(key, '')))}</td>"
                    for key in ("unit", "faction", "patch_at", "verdict", "summary", "source")
                )
                + "</tr>"
            )
        table = (
            f'<div class="table-wrap"><table><thead><tr>{heads}</tr></thead>'
            f"<tbody>{''.join(body_rows)}</tbody></table></div>"
        )
    html_body = (
        f"<p>{esc(copy['empty_units'])}</p>{table}"
        f"<h2>{esc(copy['third'])}</h2><p>{esc(copy['third_note'])}</p>"
        f"<h2>{esc(copy['counter'])}</h2><p>{esc(copy['counter_note'])}</p>"
    )
    _body, note = lift_sources("", locale)
    return html_body, note


def attach_status_pages(pages: dict) -> None:
    for locale in LOCALES:
        updates_html, updates_note = render_official_updates(locale)
        comp_html, comp_note = render_competitive(locale)
        pages[locale]["official-updates"] = {
            "title": OFFICIAL_COPY[locale]["page"],
            "updated": "2026-12-01",
            "html": updates_html,
            "h2s": [],
            "plain": plain_text(updates_html),
            "sources_note": updates_note,
        }
        pages[locale]["competitive"] = {
            "title": OFFICIAL_COPY[locale]["comp"],
            "updated": "2026-12-01",
            "html": comp_html,
            "h2s": [],
            "plain": plain_text(comp_html),
            "sources_note": comp_note,
        }


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    (DIST / "assets").mkdir()
    shutil.copy(SRC / "site.css", DIST / "assets" / "site.css")
    shutil.copy(SRC / "site.js", DIST / "assets" / "site.js")
    shutil.copy(SRC / "favicon.svg", DIST / "assets" / "favicon.svg")
    (DIST / ".nojekyll").write_text("", encoding="utf-8")

    global PAGE_TITLES
    PAGE_TITLES = load_page_titles()
    pages, index_bits = load_dow4()
    archive = load_archive()
    attach_status_pages(pages)
    for locale in LOCALES:
        slugs = set(pages[locale])
        if slugs != set(pages[DEFAULT]):
            missing = set(pages[DEFAULT]) ^ slugs
            raise SystemExit(f"Locale {locale} slug mismatch: {missing}")

    records: list[dict] = []
    sitemap: list[str] = []

    def remember(locale: str, title: str, url: str, headings: list[str], text: str, group: str) -> None:
        records.append(
            {
                "locale": locale,
                "title": title,
                "url": url,
                "headings": headings,
                "text": text[:12000],
                "group": group,
            }
        )
        sitemap.append(abs_url(url))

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
            + f'<p class="eyebrow">{esc(ui["wordmark"])}</p>'
            + f'<h1>{esc(bits["title"])}</h1>'
            + f'<div class="lede prose">{bits["intro"]}</div></header>'
            + official_panel(locale)
            + render_updates(locale, pages, archive)
            + menu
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
            article = (
                f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
                f'<article class="article-card">'
                f'<p class="eyebrow">{esc(crumb)}</p>'
                f"<h1>{esc(page['title'])}</h1>"
                + (f'<p class="updated">{esc(ui["updated"])} {esc(page["updated"])}</p>' if page["updated"] else "")
                + toc_html(page["h2s"], locale)
                + f'<div class="prose">{page["html"]}</div>'
                + (render_inbox(locale) if slug == "not-yet-confirmed" else "")
                + page.get("sources_note", "")
                + "</article></div></div>"
            )
            body = top + article + foot + drawer
            write(
                f"{locale}/{slug}/index.html",
                shell(
                    locale,
                    f'{page["title"]} · {ui["wordmark"]}',
                    desc_from(page["plain"]),
                    abs_url(page_url(locale, slug)),
                    body,
                    slug,
                    "dow4",
                    False,
                ),
            )
            remember(locale, page["title"], page_url(locale, slug), [t for _, t in page["h2s"]], page["plain"], ui["groups"].get(group, group))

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
        article = (
            f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
            f'<article class="article-card"><p class="eyebrow">{esc(ui["groups"]["archive"])}</p>'
            f'<h1>{esc(ui["groups"]["archive"])}</h1><div class="prose">{hub_html}</div></article></div></div>'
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

        for stub_slug, stub_key, target in (
            ("sources", "sources_stub", f"{BASE}/zh-Hant/sources/"),
            ("site-notes", "notes_stub", f"{BASE}/zh-Hant/site-notes/"),
        ):
            if locale == "zh-Hant":
                continue
            stub = (
                f'<p>{esc(ui[stub_key])}</p><p><a href="{target}">{esc(ui["open_zh"])}</a></p>'
            )
            side = accordion(locale, stub_slug, stub_slug, "side", pages, index_bits, archive)
            drawer = (
                f'<div id="drawer" class="drawer" hidden><div class="drawer-backdrop" data-close></div>'
                f'<div class="drawer-panel" role="dialog" aria-modal="true">'
                f'<button type="button" class="drawer-close" data-close>{esc(ui["close"])}</button>'
                + accordion(locale, stub_slug, stub_slug, "draw", pages, index_bits, archive)
                + "</div></div>"
            )
            article = (
                f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
                f'<article class="article-card"><h1>{esc(stub_slug)}</h1><div class="prose">{stub}</div></article></div></div>'
            )
            write(
                f"{locale}/{stub_slug}/index.html",
                shell(locale, f'{stub_slug} · {ui["wordmark"]}', ui[stub_key][:180], abs_url(f"{BASE}/{locale}/{stub_slug}/"), top + article + foot + drawer, stub_slug, stub_slug, False),
            )

    # zh-Hant archive articles + reference docs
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
            f'<article class="article-card"><p class="eyebrow">{esc(ui["groups"]["archive"])}</p>'
            f'<h1>{esc(page["title"])}</h1>'
            + toc_html(page["h2s"], "zh-Hant")
            + f'<div class="prose">{page["html"]}</div>'
            + page.get("sources_note", "")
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

    for slug, filename, doc_title in (
        ("sources", CONTENT / "dow4" / "SOURCES.md", "SOURCES"),
        ("site-notes", CONTENT / "dow4" / "SITE-IA.md", "SITE-IA"),
    ):
        raw_doc, sources_note = lift_sources(filename.read_text(encoding="utf-8"), "zh-Hant")
        article_html, h2s = render_article(raw_doc, "zh-Hant")
        title = first_h1(raw_doc) or doc_title
        side = accordion("zh-Hant", slug, slug, "side", pages, index_bits, archive)
        drawer = (
            f'<div id="drawer" class="drawer" hidden><div class="drawer-backdrop" data-close></div>'
            f'<div class="drawer-panel" role="dialog" aria-modal="true">'
            f'<button type="button" class="drawer-close" data-close>{esc(ui["close"])}</button>'
            + accordion("zh-Hant", slug, slug, "draw", pages, index_bits, archive)
            + "</div></div>"
        )
        article = (
            f'<div class="wrap"><div class="layout"><aside class="sidebar">{side}</aside>'
            f'<article class="article-card"><h1>{esc(title)}</h1>'
            + toc_html(h2s, "zh-Hant")
            + f'<div class="prose">{article_html}</div>'
            + sources_note
            + "</article></div></div>"
        )
        write(
            f"zh-Hant/{slug}/index.html",
            shell("zh-Hant", f"{title} · {ui['wordmark']}", desc_from(article_html), abs_url(f"{BASE}/zh-Hant/{slug}/"), top + article + foot + drawer, slug, slug, False),
        )
        remember("zh-Hant", title, f"{BASE}/zh-Hant/{slug}/", [t for _, t in h2s], plain_text(article_html), ui["groups"]["reference"])

    write("assets/search-index.json", json.dumps(records, ensure_ascii=False, separators=(",", ":")))
    urlset = "\n".join(f"  <url><loc>{esc(u)}</loc></url>" for u in sitemap)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urlset}\n</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")

    noscript = "".join(f'<li><a href="{BASE}/{loc}/">{esc(LANG_NAME[loc])}</a></li>' for loc in LOCALES)
    root_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>War Ledger · Dawn of War IV</title>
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
<p>War Ledger · Dawn of War IV</p>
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
            "404 · 戰錄",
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
    assert "not machine-translated" in en_arch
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
    banned = ("不必用", "不必解包", "打完先解鎖", "由細基地", "未解釋到", "打完一關先", "與等", "（與上）", "與 S08")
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
    assert "從這裡開始" not in home.split('id="recent-updates"')[-1].split("<nav")[0]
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
    assert "目前沒有項目" in inbox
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
    assert "RadeonRX 5700" in req and "Radeon RX 5700" not in req
    home_zh = (DIST / "zh-Hant" / "index.html").read_text(encoding="utf-8")
    assert "目前尚未核實到官方遊戲更新說明" in home_zh
    assert home_zh.find("最新官方更新") < home_zh.find("最近更新")
    assert "並非官方網站" in home_zh.split('<footer class="site-footer"')[0]
    assert 'class="chart"' in home_zh
    assert 'class="chart"' not in (DIST / "zh-Hant" / "commanders-equipment" / "index.html").read_text(encoding="utf-8")
    assert (DIST / "zh-Hant" / "official-updates" / "index.html").exists()
    assert (DIST / "zh-Hant" / "competitive" / "index.html").exists()
    assert "尚未有已核實資料" in (DIST / "zh-Hant" / "competitive" / "index.html").read_text(encoding="utf-8")
    print("self-check ok", "archive notes", len(archive), "locales", len(pages))


if __name__ == "__main__":
    build()
