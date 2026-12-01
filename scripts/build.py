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
REF = ["reviews", "not-yet-confirmed", "badge-legend", "disclaimer"]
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
        "groups": {
            "start": "從這裡開始",
            "play": "玩法",
            "story": "戰役與劇情",
            "factions": "派系",
            "modes": "模式",
            "archive": "系列檔案",
            "reference": "參考與標籤",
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
        "groups": {
            "start": "从这里开始",
            "play": "玩法",
            "story": "战役与剧情",
            "factions": "派系",
            "modes": "模式",
            "archive": "系列档案",
            "reference": "参考与标签",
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
        "groups": {
            "start": "Start here",
            "play": "How to play",
            "story": "Campaign and story",
            "factions": "Factions",
            "modes": "Modes",
            "archive": "Series archive",
            "reference": "Reference and labels",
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
        "groups": {
            "start": "ここから始める",
            "play": "遊び方",
            "story": "キャンペーンと物語",
            "factions": "勢力",
            "modes": "モード",
            "archive": "シリーズ資料庫",
            "reference": "参照とラベル",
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
        "groups": {
            "start": "여기서 시작",
            "play": "플레이",
            "story": "캠페인과 이야기",
            "factions": "진영",
            "modes": "모드",
            "archive": "시리즈 자료",
            "reference": "참고와 라벨",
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
    """Absolute URL for a site path that already includes BASE.

    ORIGIN is the project-Pages root (https://kinfxhk.github.io/dow4-guides).
    page_url() also starts with /dow4-guides, so do not concatenate them.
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
    return doc.replace("<table", '<div class="table-wrap"><table').replace("</table>", "</table></div>")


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


def load_dow4() -> tuple[dict, dict]:
    pages: dict[str, dict] = {loc: {} for loc in LOCALES}
    index_bits: dict[str, dict] = {}
    for locale in LOCALES:
        folder = CONTENT / "dow4" / "pages" / locale
        slugs = sorted(p.stem for p in folder.glob("*.md"))
        for slug in slugs:
            meta, body = parse_front((folder / f"{slug}.md").read_text(encoding="utf-8"))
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
            }
    return pages, index_bits


def load_archive() -> dict[str, dict]:
    found: dict[str, dict] = {}
    for slug, filename, spoil in ARCHIVE:
        text = (CONTENT / "archive" / filename).read_text(encoding="utf-8")
        title = first_h1(text) or slug
        article, h2s = render_article(text, "zh-Hant")
        ui = UI["zh-Hant"]
        banners = f'<p class="callout">{esc(ui["archive_banner"])}</p>'
        if slug == "research-index":
            banners += f'<p class="callout">{esc(ui["research_banner"])}</p>'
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


def accordion(locale: str, current: str, kind: str, prefix: str, pages: dict, index_bits: dict, archive: dict) -> str:
    ui = UI[locale]
    bits = index_bits[locale]
    panels: list[tuple[str, str]] = []

    start = (
        f'<p class="acc-source">{esc(bits["start_title"])}</p>'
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
  <a class="brand" href="{page_url(locale, "index")}">
    <span class="mark" aria-hidden="true"></span>
    <span class="brand-text"><span class="wordmark">{esc(ui["wordmark"])}</span><span class="brand-sub">Dawn of War IV</span></span>
  </a>
  <a class="unofficial-chip" href="{chip}">{esc(ui["chip"])}</a>
  <a class="credit-mini" href="{YOUTUBE}" target="_blank" rel="noopener noreferrer">KinGor RTS</a>
  {langs(locale, current, kind)}
  {menu_btn}
  <div class="search">
    <label class="vh" for="q">{esc(ui["search"])}</label>
    <input id="q" type="search" name="q" autocomplete="off" enterkeyhint="search" placeholder="{esc(ui["search"])}" aria-label="{esc(ui["search"])}" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="search-results">
    <ul id="search-results" class="search-results" role="listbox" hidden></ul>
  </div>
</header>
<main id="content">
{body}
</main>
</div>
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
        f'<p class="credit">{esc(ui["credit"])}'
        f'<a href="{YOUTUBE}" target="_blank" rel="noopener noreferrer">@sc2nohope</a></p>'
        f'<p class="foot-small">{esc(ui["footer_note"])}</p></footer>'
    )


def banner(locale: str, disclaimer_html: str) -> str:
    ui = UI[locale]
    para = first_paragraph(disclaimer_html)
    return (
        f'<div class="banner" role="note"><div class="prose">{para} '
        f'<a class="more" href="{page_url(locale, "disclaimer")}">{esc(ui["more"])}</a></div></div>'
    )


def write(rel: str, text: str) -> None:
    path = DIST / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def desc_from(text: str) -> str:
    flat = plain_text(text)
    return flat[:180]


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
            + menu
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
                + f'<div class="prose">{page["html"]}</div></article></div></div>'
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
            + f'<div class="prose">{page["html"]}</div></article></div></div>'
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
        article_html, h2s = render_article(filename.read_text(encoding="utf-8"), "zh-Hant")
        title = first_h1(filename.read_text(encoding="utf-8")) or doc_title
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
            + f'<div class="prose">{article_html}</div></article></div></div>'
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
    doubled = [
        str(path.relative_to(DIST))
        for pattern in ("*.html", "*.xml", "*.json")
        for path in DIST.rglob(pattern)
        if "/dow4-guides/dow4-guides" in path.read_text(encoding="utf-8")
    ]
    assert not doubled, doubled[:8]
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
    idx = json.loads((DIST / "assets" / "search-index.json").read_text(encoding="utf-8"))
    assert len(idx) > 80
    print("self-check ok", "archive notes", len(archive), "locales", len(pages))


if __name__ == "__main__":
    build()
