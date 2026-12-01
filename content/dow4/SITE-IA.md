# 攻略網資訊架構建議（DoW IV 為主，可教新手亦夠深度）

草擬／更新：2026-12-01（香港時間）。供 GitHub Pages 使用，不是最終視覺設計。

## 原則

- **主產品是 Warhammer 40,000: Dawn of War IV。** 首頁、主導覽、搜尋預設與 SEO 都先服務 DoW IV。
- 網站要讓**完全沒有玩過 RTS／40K** 的人由零學識玩與理解故事，但同一頁要有清楚標籤的**進階／深度**區塊，給硬核玩家查對策、分支與模式細節。
- 每個主要題目一律兩層：先「新手入門」（是什麼、為什麼重要、點起步），再「進階／深度遊玩」（官方對策、單位組合、分支筆記、Last Stand／PvP 深度）。未有可靠資料就留「尚未確認」，**不要造假最優路線或 build order**。
- **舊作是次級「系列檔案」。** 可稍後重用 `/workspace/dow40k-research/` 已有筆記。本輪**不改寫**那批舊檔。
- 每條主張都要有可見徽章，三選一（五語用同一套意思，見下方「資料徽章」）：`Official`／`Third-party`／`Unconfirmed`。不要把第三方對 lore 或機制的轉述升格成官方。
- 語系：`zh-Hant`（預設）、`zh-Hans`、`en`、`ja`、`ko`。五語等價。專有名詞保留官方英文；已核實的 Steam／官方譯名先用（例如繁中「機械修會」「背水一戰」）。
- 劇情頁預設避結局；推薦順序與關係可寫，結局另開並預設摺疊。
- 來源：每條關鍵主張下顯示 URL。只摘要，不大段抄原文。

## 資料徽章（活站必須用；五語標籤固定）

每條主張只准歸入以下三類之一。第三方即使「與官方意思差不多」，都不能標成 Official。優先打開官方原文；搜尋摘要與二手複述不算官方。

| Badge (site key) | zh-Hant | zh-Hans | en | ja | ko | 准用來源 |
|---|---|---|---|---|---|---|
| Official | 官方 | 官方 | Official | 公式 | 공식 | Games Workshop、Warhammer Community、Black Library 官方文本、KING Art、Deep Silver、PLAION 新聞稿、Steam 商店／API、遊戲內或官方說明書（須已打開該頁／該畫面） |
| Third-party | 第三方 | 第三方 | Third-party | 第三者 | 제3자 | 媒體預覽或評測（如 PC Games、GamesRadar+、TechRadar、OpenCritic）、wiki 與粉絲站（dow4.wiki、game.wiki、dawnofwar4db.com、Fandom、Lexicanum catalogue、allthings.how 等）、Reddit、X |
| Unconfirmed | 尚未確認 | 尚未确认 | Unconfirmed | 未確認 | 미확인 | 未在已打開來源出現、在遊戲內未核、或只有不完整／過時線索 |

可選副標（不取代主徽章）：例如 Third-party 下面註「press preview」「review」「wiki」「Reddit」。社區 wiki 若未在遊戲內核對，主徽章用 Third-party，並加 Unconfirmed 或在句中寫「第三方，尚未在遊戲內核對」。

### 衝突與 lore 差異（不可默默選擇「正確版」）

- 官方與官方衝突：兩說並列，各附 URL，例如「約 200 年」（官方故事文）對「數十年後」（官方行銷／Warhammer Community）。
- 官方與第三方衝突：兩說並列，各附 URL，不要只留一邊或把第三方寫成官方。
- 局外 Warhammer lore 與本作成遊故事不同：要分開標「官方 lore」（須來自已打開的 GW／Warhammer Community／Black Library 文本）同「本作成遊官方故事」（KING Art／Deep Silver 已打開頁）。未打開 GW 正本就不要用粉絲 wiki 充當官方 lore。
- 較新官方可註明其日期，但仍要保留較舊官方原文，讓讀者自己看時程（例如 Crusade 較早專文 vs 較新 Year One 免費更新表述）。

## 新手學習路徑（首頁要寫出）

建議網站用「從這裡開始」模組，而不是一開就丟單位表：

1. **概覽**：這款遊戲是什麼、現在賣哪個版本、四個派系一覽。
2. **系統需求與發行**：先確認部機與買哪個版本。
3. **如何玩（核心規則）**：資源點、佔領、掩體、升級小隊、撤退／自動技能——未懂這一步就不要跳到對戰。
4. **劇情入門（無結局）**：為什麼在 Kronus、四條戰役如何砌成一場戰爭、**第三方**建議順序（不要升成官方強制路線）、劇透警告。
5. **派系入門**：選哪個起步（預覽／評測多建議 Orks 學系統）、每個派系「為什麼重要、開局做乜」。
6. **操作**：已確認的概念；完整熱鍵表若只有社區來源要標明。
7. 之後再進入 **戰役詳情、Last Stand、Skirmish／多人、Painter**；每頁底部或側欄再連去進階區塊。

硬核玩家可跳過第 3–5 步，直接用主導覽入「進階／深度」錨點（例如 `#advanced`）。

## 主導覽（DoW IV）

1. 概覽（首頁，含新手路徑）
2. 發行與版本
3. 系統需求
4. **如何玩（核心規則）** ← 新手必讀，不要藏在派系頁最底
5. 操作與熱鍵
6. 人物與劇情關係（預設無結局；有劇透警告）
7. 戰役（結構、推薦順序、分支筆記）
8. 派系（每派：新手打法 → 進階對策／單位組合）
9. 指揮官與裝備
10. Last Stand（背水一戰）
11. Skirmish 與多人
12. Army Painter
13. 評測與玩家評價
14. 尚未確認／待補

輔助：來源頁、狀態說明、語系切換、劇透開關。

## 單一題目頁的建議骨架

```
標題 + 資料狀態列
新手入門
  這是什麼
  為什麼重要
  怎樣開始（第一步）
進階／深度遊玩
  官方或已核實的對策、單位組合、模式細節
  預覽／評測補充（標明）
  社區整理（標明，待在遊戲內核對）
尚未確認
來源 URL
```

戰役／劇情頁另加：「推薦遊玩順序」同「本頁不含結局」。分支與任務名單若只有社區來源，放在進階區並加狀態標。

## 次級導覽（系列檔案）

路徑前綴 `/archive/` 或低權重下拉：Dawn of War（Tartarus）、Winter Assault、Dark Crusade、Soulstorm、Definitive Edition、Dawn of War II、Chaos Rising、Retribution（含經典 Last Stand）、Dawn of War III。不要與 DoW IV 主頁混成同一層關卡列表。

## 內容來源對應

| 站頁 | 本包檔案 |
|---|---|
| 各語系頁面 | `pages/{zh-Hant,zh-Hans,en,ja,ko}/*.md` |
| 攝取用 | `content/manifest.json`、`content/pages.json` |
| 作者研究筆記（繁中） | `notes/AUTHOR-PACK.md`、`notes/GAMEPLAY-STORY-EXPAND.md` |
| 來源表 | `SOURCES.md` |

## 發布前注意

- 2026-12-01 仍是 Commander Edition 早解鎖、標準版未到 12 月 3 日。Steam 可同時顯示 coming soon 與大量評價。
- 社區 wiki 已有任務表與 Last Stand 波次：只可作「社區整理、待在遊戲內核對」。
- Crusade Mode：較新官方列入 Year One 免費更新；不要寫成上市必有。
- 完整熱鍵表、最優 build order、完整單位克制表：官方尚未以手冊形式公開完整版；只引用已打開官方深訪／網站對策，其餘標尚未確認。


## 視覺與法律約束（建站時必須遵守；本輪不做視覺實作）

活站外觀可以用 **Warhammer 40,000 啟發** 的 grimdark／哥德氛圍與適度動態效果，但**不可以侵權，亦不可以扮成官方站**。

准許：
- 只用**開放授權字體**（例如 OFL／SIL、Apache、MIT 等可核實授權的字體）。不用任何 Games Workshop、Relic、KING Art、Deep Silver／PLAION 的官方或品牌字體。
- 原創或已獲授權的裝飾、紋理、排版。氛圍可以「像 40K 的黑暗哥德」，但視覺語言必須是本站自有。

禁止用作品牌／識別：
- Games Workshop、Relic Entertainment、KING Art、Deep Silver、PLAION 的標誌
- Aquila（雙頭鷹）及其他受保護徽章
- 官方字體
- 未經授權擷取的官方 key art、商店圖、截圖當 logo、favicon、英雄圖或品牌底圖

截圖若用於教學說明，須另跟合理使用／評論例外與各自授權，**不可以當品牌資產**。本文件只記約束，不在這裡設計配色或動效。

## 非官方粉絲攻略免責（五語都要有）

每個語系頁面（至少頁腳，建議首頁頂部亦見）必須放等價免責，用檔 `pages/{locale}/disclaimer.md`。不要省略任何一語。大意：本站是獨立粉絲攻略，與上述公司沒有隸屬或認可關係；專有名稱屬權利人；僅作評論、教學、資訊用途。


## 開發者 AMA 來源標籤

兩場官方 Discord AMA（2025-10-02、2025-12-11 香港時間）以 **官方陳述、第三方 Reddit 轉寫官方 Discord AMA** 標示。發言者是具名 KING Art／Deep Silver 職員；載體是 Reddit 用戶 `--Karma` 的轉寫（本包讀 PullPush 投稿正文，不用其他留言）。頁面 slug：`developer-ama`。2025 年末「當時」答案若與較後官方頁衝突，必須並列附日期與 URL。
