# Dawn of War IV 內容包索引

主產品：**Warhammer 40,000: Dawn of War IV**（Steam App 2272360）。寫給 KINFX 錄 YouTube 與 GitHub Pages 攻略網。作者筆記用香港繁中；面向讀者頁有五語等價版本（zh-Hant／zh-Hans／en／ja／ko）。

- 研究日：2026-12-01（香港時間）
- 硬性標籤：每條主張標 **官方**（Games Workshop／Warhammer Community／Black Library／KING Art／Deep Silver／Steam 店頁／遊戲內或官方說明書）或 **第三方**（具名預覽、評測、wiki、Reddit、X、粉絲站等）或 **尚未確認**。官方與官方、官方與第三方衝突要並列附 URL，不要擅自選定「正確」版本。局外 lore 與本作成遊故事要分開。五語與 `SITE-IA.md` 用同一套徽章。定義見 `pages/{locale}/badge-legend.md`。
- 規則：只引用已打開原文；未公布的內容標「尚未確認」，不造假 walkthrough。不把第三方複述升成官方。
- 結構：主要題目先新手入門、再進階／深度遊玩。
- 舊作檔案庫：`/workspace/dow40k-research/`（DoW1／WA／DC／SS／DE、DoW2／CR／Retribution／Last Stand、DoW3）本輪**未改寫**，擬作網站次級「系列檔案」。見 `SITE-IA.md`。
- 活站外觀約束（本輪只記在 IA，未做視覺實作）：開放授權字體；不用官方 logo、Aquila、官方字體或未經授權 key art／截圖做品牌。五語都有非官方粉絲攻略聲明。

## 先讀

| 檔案 | 用途 |
|---|---|
| `notes/AUTHOR-PACK.md` | 繁中作者筆記（初稿 claim → URL） |
| `notes/GAMEPLAY-STORY-EXPAND.md` | 官方深訪 S41–S48 與社區資源頁補充 |
| `SOURCES.md` | 本輪已打開來源表（S01–S49） |
| `SITE-IA.md` | 攻略網資訊架構、徽章、新手路徑、法律／字體約束 |
| `pages/zh-Hant/` | 網站可攝取的繁中頁（其餘語系在 `pages/{locale}/`） |
| `content/manifest.json`、`content/pages.json` | 攝取清單與五語正文 |

## 五語頁面（slug）

`disclaimer`, `badge-legend`, `overview`, `release-editions`, `system-reqs`, `gameplay-basics`, `controls`, `characters-story`, `campaign`, `factions`, `commanders-equipment`, `last-stand`, `skirmish-multiplayer`, `army-painter`, `reviews`, `not-yet-confirmed`, `developer-ama`。每語另有 `index.md`（含新手路徑）。

## 截至本輪：已紮實（官方）／第三方／缺失

**紮實（官方，可寫進主文並標官方）：** 開發發行、Steam 平台與 App ID、12 月 3 日上市／11 月 30 日 Commander Edition 早解鎖／11 月 27 日預載、2026-08-12 改期原因、版本內容（Prologue／Aftermath／OST／Year One 免費更新項目）、四派系加 Dark Angels 子派系、70+ 任務、單人／兩人戰役合作、John French、Kronus 重返（官方故事文「約 200 年後 Dark Crusade」**同** PLAION 行銷「數十年後」並列，兩邊都是官方）、具名主角與指揮官（Cyrus、Jonah Orion、Gorgutz、Guzcutta、Astoran、Ezrael、Lion El'Jonson 的可玩範圍、**Potentia Delta-9**、**Sek-Ix-23**、**Chronomancer Thothmek**、**Ahmnok**）、官方深訪機制（Waaagh! 槽、Noosphere／Void Shield／Auger Vision、Power Matrix／Resurrection Galleries／Tomb Pylons、Drop Pod／Thunderhawk Relay、Infiltrators／Eliminators 等）、Last Stand 3 人 20 波最多 4 companion 與分數三要素、上市 5 位 LS Commander 的結構（未點真名）、Skirmish 與 1v1／2v2／3v3、30 張多人地圖、官方 Battlefield Reports（含 Maelstrom「收集並摧毀出現的目標」）、Painter Demo、系統需求與 Win10／Linux 澄清、Steam 語系、即時價（會變）、Steam 評價顯示（Very Positive，84%／1,255，as_of 當天）。

**第三方（具名預覽／評測／社區；可引用但要標第三方，不要升成官方）：** 開發者建議順序 Orks → AdMech → Necrons → SM（PC Games）、「遊戲建議由 Orks 開始」（GamesRadar+，評測所見，未用官方頁或本代理人遊戲內截圖核對）、兩關 Astra Militarum 序章、40+ 分鐘過場、任務類型短名（Annihilation、Maelstrom 等，以評測為準，且 Maelstrom 評測「先佔」與官方「收集並摧毀」並列）、Skip Mission、暫停不能下令、自動技能、B 鍵建造、PC Gamer 93、GamesRadar+ 定性評與 OpenCritic 所列 4.5／5、PC Games 定性評與技術批評、效能觀察、allthings.how 熱鍵表、game.wiki／dow4.wiki 任務表與 Last Stand 整理、Potentia-Delta-9 連字號拼法與 Rad-Bombardment。

**尚未確認（網站要有明確狀態，不要當成官方攻略）：** 完整官方任務表與每線關數／總時數、最優路線、Last Stand 五位真名與經在遊戲內核對的波次／地圖、Manufactorum／Hive City 例子（未在已打開官方正文找到）、Aftermath 第五派系名稱、Prologue 歸來人物、Crusade 是否已在早解鎖／12 月 3 日基礎版內（較新官方列入 Year One 免費更新；較舊官方專文寫規則並用過時上市日）、官方完整熱鍵說明書、完整單位克制表與開局 build order、已確認彩蛋清單（玩家回報已按章節放在 `easter-eggs`，未核實也可查，不是已確認清單）、全球精確解鎖鐘點、桌面 lore 時間線與本作成遊「200 年／數十年」是否一致（未另開 GW 正本核對）。Nulpherus-1、Lieutenant Dansk、Commander Cassius 仍只見於第三方。

**官方陳述、第三方轉寫（S50–S51，2025 年末 Discord AMA）：** 兩場官方 Discord AMA，由 `--Karma` 轉寫到 r/dawnofwar，本包從 PullPush 投稿正文讀取（不用帖下留言；官方 reddit.com API 從此電腦為 403／429）。含 Lion／Guilliman、約 50／70 關、合作同一軍隊、經濟／護甲／潛行／獸性、2–4 名 MP 指揮官等。發言屬官方，載體屬第三方。較後官方頁若用字不同，必須並列。

**重要衝突（並列，不要擅自選定）：** 見 `SOURCES.md`——官方「約 200 年」vs 官方「數十年」；Crusade 較早專文 vs 較新 Year One 免費更新表述；Last Stand 官方「最多 4 companion」vs 第三方所指預告片 3 欄；官方 Maelstrom「收集並摧毀」vs 評測「先佔」；官方 Potentia Delta-9（空格）vs 第三方 Potentia-Delta-9（連字號）；官方 FAQ 無土耳其文 vs Steam 列出 Turkish。
