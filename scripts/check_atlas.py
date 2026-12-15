"""Fail deployment before replacing a working guide with broken navigation."""
from pathlib import Path
from xml.etree import ElementTree
from urllib.parse import urlsplit
from atlas import ROUTES, TEXT, metrics

root = Path(__file__).resolve().parents[1] / 'dist'
urls = [x.text for x in ElementTree.parse(root/'sitemap.xml').findall('.//{*}loc')]
assert len(urls) == len(set(urls)) and len(urls) >= 185
assert (root/'assets/orbit.webp').stat().st_size > 0
for lang in TEXT:
    home = (root/lang/'index.html').read_text()
    assert home.count('class="operation"') == len(ROUTES)
    for family in ROUTES:
        for slug in family:
            assert f'href="/dow4-guides/{lang}/{slug}/"' in home
            assert (root/lang/slug/'index.html').is_file(), (lang, slug)
    assert '<details class="spoiler-gate">' in (root/lang/'easter-eggs/index.html').read_text()
for url in urls:
    u = urlsplit(url)
    assert u.hostname == 'kinfxhk.github.io' and u.path.startswith('/dow4-guides/')
    page = (root/u.path.removeprefix('/dow4-guides/')/'index.html').read_text()
    assert page.count('cloudflareinsights.com/beacon.min.js') == int(bool(metrics('en'))), url
print('Atlas:',len(urls),'pages;',len(TEXT),'locales; analytics:',bool(metrics('en')))
