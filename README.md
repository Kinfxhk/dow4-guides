# 破曉之戰 IV 攻略網站 · Dawn of War IV Guide

Unofficial fan guide for **Warhammer 40,000: Dawn of War IV**, with a smaller Traditional Chinese archive of the older games. Five locales share the same page slugs: `zh-Hant` (default), `zh-Hans`, `en`, `ja`, `ko`.

Live site (after GitHub Pages deploys from `main`): <https://kinfxhk.github.io/dow4-guides/>

This is not a Games Workshop, Relic, KING Art, Deep Silver, or PLAION site. The pages do not use those companies’ logos, the Aquila, official fonts, or key art.

## Update the guide

Do not edit `dist/`. Change the markdown, then rebuild.

1. Dawn of War IV pages live in `content/dow4/pages/{locale}/`. Each locale has the same filenames. Edit all five when a fact changes, and keep each claim’s badge (`Official` / `Third-party` / `Unconfirmed`, or the AMA composite label). If two sources disagree, leave both, with URLs.
2. Wording rules and the badge table are in `content/dow4/SITE-IA.md`. The URL list is `content/dow4/SOURCES.md`.
3. Classic-series notes are Traditional Chinese only, in `content/archive/`. Do not machine-translate them. Other locales only say that the archive is in Traditional Chinese.
4. Do not publish anything from a `raw/` dump. Do not add walkthroughs, mission lists, build orders, hotkeys, or endings that are not already in these notes.
5. Rebuild and check:

```bash
pip install -r requirements.txt
python scripts/build.py
python scripts/serve.py
# http://127.0.0.1:8765/dow4-guides/
```

`scripts/build.py` fails if a locale is missing a slug the others have.

GitHub Actions (`.github/workflows/pages.yml`) builds `dist/` and deploys Pages when that workflow is on `main`. Pull requests to `main` run the build check in `.github/workflows/ci.yml` (`workflow_dispatch` can run it too). Project Pages need the site base `/dow4-guides/`.

## What the first ship leaves out

- `raw/` wiki and transcript dumps. They are source material, not pages, and they are long copyrighted copies.
- Classic per-mission walkthroughs and stronghold blow-by-blows (`dow1-tartarus/missions/`, `winter-assault/missions/`, `soulstorm/strongholds.md`, and similar). The archive starts with campaign overviews, mode notes, characters, reviews, Definitive Edition, classic hotkeys, and equipment rules.
- Dawn of War IV author scratch notes (`notes/`). The locale pages already supersede them.
- Invented Dawn of War IV mission walkthroughs, optimal build orders, a full official hotkey manual, and endings. The pack marks those missing or withholds them on purpose. Story pages keep an endings block collapsed and empty.

## Fonts

Libre Baskerville, Barlow, Barlow Condensed, Source Serif 4, and Noto Sans / Noto Serif (TC, SC, JP, KR) via Google Fonts. These are the OFL faces loaded by `src/site.css` and `scripts/build.py`. All are SIL Open Font License. No publisher fonts. Pull requests to `main` are checked by `.github/workflows/ci.yml`.
