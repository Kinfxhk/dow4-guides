"""Five route families; resolve links through the site's existing URL function."""
import os
import re
from html import escape

ROUTES = (
    ('competitive', 'skirmish-multiplayer', 'pvp-space-marines','pvp-orks','pvp-necrons','pvp-adeptus-mechanicus'),
    ('campaign','commanders-equipment','achievements-database'),
    ('characters-story','factions','archive'),
    ('official-updates','dev-diaries','developer-ama'),
    ('easter-eggs','not-yet-confirmed','badge-legend'),
)
TEXT = {
'zh-Hant':'戰地檔案|PvP 對戰|單機戰役|人物與故事|官方消息|彩蛋追蹤|遭遇戰|星際戰士|獸人|死靈|機械神教|指揮官裝備|成就清單|派系背景|歷代檔案|開發日誌|開發者問答|待證實線索|查證標籤|常用工具與入門|匿名效能與流量統計：Cloudflare（不使用 Cookie）|顯示章節線索，可能涉及劇透',
'zh-Hans':'战地档案|PvP 对战|单人战役|人物与故事|官方消息|彩蛋追踪|遭遇战|星际战士|兽人|死灵|机械神教|指挥官装备|成就清单|派系背景|历代档案|开发日志|开发者问答|待证实线索|查证标签|常用工具与入门|匿名性能与流量统计：Cloudflare（不使用 Cookie）|显示章节线索，可能涉及剧透',
'en':'Field archive|PvP tactics|Solo campaign|Characters & lore|Official news|Easter eggs|Skirmish|Space Marines|Orks|Necrons|Adeptus Mechanicus|Commander gear|Achievements|Factions|Series archive|Dev diaries|Developer AMA|Open leads|Evidence labels|Tools & essentials|Cookie-free traffic and performance metrics by Cloudflare|Reveal chapter clues · possible spoilers',
'ja':'戦地記録|PvP 戦術|キャンペーン|人物と物語|公式情報|隠し要素|スカーミッシュ|スペースマリーン|オルク|ネクロン|アデプトゥス・メカニカス|司令官装備|実績一覧|勢力|旧作資料|開発日誌|開発者 Q&A|未確認情報|情報の確度|ツールと基礎|Cookie を使わないアクセス・性能解析：Cloudflare|章別の手掛かりを表示（ネタバレ注意）',
'ko':'전장 기록|PvP 전술|싱글 캠페인|인물과 이야기|공식 소식|이스터 에그|소규모 전투|스페이스 마린|오크|네크론|아뎁투스 메카니쿠스|지휘관 장비|도전 과제|진영|전작 자료|개발 일지|개발자 문답|미확인 정보|출처 등급|도구 및 기초|쿠키 없는 트래픽 및 성능 통계: Cloudflare|챕터별 단서 보기 · 스포일러 주의',
}

def label(lang, index):
    return escape(TEXT[lang].split('|')[index])

def board(lang, url, current='index'):
    home = current == 'index'
    i = 6
    out = ''
    for n, (slug, *children) in enumerate(ROUTES, 1):
        state = ' aria-current="page"' if current == slug else ''
        lead = f'<a class="sector" href="{url(lang,slug)}"{state}><small>0{n}</small>{label(lang,n)}</a>'
        if home:
            links = ''.join(f'<a href="{url(lang,key)}">{label(lang,i+j)}</a>' for j,key in enumerate(children))
            out += f'<div class="operation">{lead}<div>{links}</div></div>'
            i += len(children)
        else:
            out += lead
    if not home:
        return f'<nav class="compass" aria-label="{label(lang,0)}">{out}</nav>'
    assert i == 19
    return f'<nav class="operations" aria-label="{label(lang,0)}">{out}</nav>'

def metrics(lang):
    code = os.environ.get('CF_WEB_ANALYTICS_TOKEN','').strip()
    if not code:
        return ''
    if not re.fullmatch('[a-fA-F0-9]{32}',code):
        raise ValueError('Expected a public Cloudflare Web Analytics site tag')
    return f"""<aside class="metric-note"><a href="https://www.cloudflare.com/web-analytics/">{label(lang,20)}</a></aside>
<script>
if (location.hostname === 'kinfxhk.github.io' && location.pathname.startsWith('/dow4-guides/') && !navigator.globalPrivacyControl && navigator.doNotTrack !== '1' && !navigator.webdriver) {{
 const tag = document.createElement('script');
 tag.src = 'https://static.cloudflareinsights.com/beacon.min.js';
 tag.dataset.cfBeacon = JSON.stringify({{token:'{code}',spa:false}});
 tag.referrerPolicy = 'no-referrer';
 document.head.appendChild(tag);
}}
</script>"""
