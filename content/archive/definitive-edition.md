# Dawn of War — Definitive Edition

本輪打開時間：2026-12-01 上午（香港時間）。

## 這是什麼、有沒有這個版本？

有。Relic Entertainment 開發與發行。Steam 商店頁：**Release Date: Aug 14, 2025**。內容是原版 Dawn of War **合計全部資料片**，並有畫面、鏡頭、路徑尋找、64-bit 平台與整合 Mod Manager。

Fandom 專頁 infobox 亦寫 **14th August, 2025**，並寫 2025-05-22 在 Warhammer Skulls 2025 宣布。但同一頁正文仍留住「The game will release in late 2025」的舊句，明顯過時。

**發行日衝突**：Wikipedia DoW 條目寫 Definitive Edition 於 **August 15, 2025** 發行。Steam 商店與 Fandom infobox 寫 **August 14, 2025**。解說建議：「2025 年 8 月中發行；Steam 商店頁標 8 月 14 日，Wikipedia 寫 8 月 15 日，來源不完全一致。」

來源：

- https://store.steampowered.com/app/3556750/Warhammer_40000_Dawn_of_War__Definitive_Edition/ — 打開 2026-12-01 香港時間
- https://dow.fandom.com/wiki/Warhammer_40,000:_Dawn_of_War_-_Definitive_Edition — 修訂 2025-08-20
- https://en.wikipedia.org/wiki/Warhammer_40,000:_Dawn_of_War — 已打開 API wikitext

## 內容範圍（商店頁與 Fandom DE 頁一致）

四個完整戰役：

1. Tartarus（原版 Blood Ravens）
2. Winter Assault（Lorn V；Order＝禁衛軍＋Eldar，Disorder＝Orks＋Chaos，搶 Titan）
3. Dark Crusade（Kronus 非線性；七族）
4. Soulstorm（Kaurava 非線性；九族，含 Dark Eldar 與 Sisters of Battle）

九族全部可玩。多人 2–8，組隊或混戰，多模式多地圖。

## 技術與品質更新（商店頁）

- 圖像式照明、單位貼圖升級；世界光、反射、更細陰影、表面光澤、自發光；強調保留經典手感
- 單位貼圖至少放大至原來解析度四倍
- 宣布後聽到玩家想改善 pathfinding，其後已加入相關更新
- 64-bit，整合 Mod Manager，聲稱相容二十多年社區模組
- 改善遊戲鏡頭，現代系統同 4K、更大描繪距離、寬螢幕 HUD
- 最低需求例子（商店頁）：Windows 10 64-bit、約 Intel i5 6th-gen 或 Ryzen 4 核 3GHz 等級、8 GB RAM、GTX 950／R9 370 等級、DirectX 9.0c、25 GB 空間

Steam 用戶評（as_of 本輪打開商店頁）：英文 87% of 7,102 Very Positive；近 30 日 93% of 353 Very Positive。

## 操作

見 `controls-hotkeys.md`：Relic 由 2.1.0 起提供 Classic／Grid（QWERTY、AZERTY、QWERTZ）／Modern 五個預設，並以 Shift+WASD 作為第二組鏡頭平移（方向鍵仍然可用）。

## 與 Anniversary Edition 的關係

Wikipedia：2024-09-19 Steam／GOG 以 Anniversary Edition 取代 Master Collection，原版持有者免費升級。DE 與 Anniversary 的價錢／升級折扣，本輪在商店頁未完整摘錄（搜尋曾見新聞稿數字，但 Games Press 要登入、新聞頁未作為已打開正本）。標：升級政策細節未能由本輪已打開頁完整核實。

## 後續補充（2026-12-01 10:40 香港時間）

為什麼算新：第一輪只核實了發行範圍與 Relic Help 熱鍵頁，2.1.0 只見二手轉載，未打開官方補丁原文。本輪用 Steam 官方新聞 API（ISteamNews/GetNewsForApp，appid 3556750）打開由發行至 2.10.3 的社區公告正文。截至這次查詢，最新一則官方公告是 2026-09-17 的 2.10.3 Hot Fix。

完整條目以 Steam 官方新聞 API 正文為準（本輪已打開）。2.1.0 另有可讀商店新聞頁 https://store.steampowered.com/news/app/3556750/view/498330460301034045 。其餘補丁的 announcements/detail 深鏈接本輪用 curl 核對時會被轉去活動列表，故不當單獨穩定 URL；請用公告標題＋日期在 https://store.steampowered.com/news/app/3556750 查找，或看 raw/steam-news/ 備份。

### 官方確認：2.1.0（2025-08-27）

來源：官方正文由 Steam ISteamNews API（appid 3556750，gid 1809235871559418）打開；可讀商店頁 https://store.steampowered.com/news/app/3556750/view/498330460301034045

這條補上第一輪「未打開官方 patch 原文」的缺口，並與 Relic Help（Updated Aug 28, 2025）一致。解說／操作有關要點：

- 鏡頭第二組平移在所有鍵位套裝設為 Shift+WASD（AZERTY grid 則為對應的 Shift+ZQSD）；方向鍵仍然可用。
- 鍵位 lua 會複製到使用者 Profile/Profile 目錄，方便不必解包就改。
- 新增 AZERTY 與 QWERTZ 版 Gridkeys，任何地區玩家都可選。
- 修重疊熱鍵（例如 Ecclesiarchal Chapel、Haemonculus’ Laboratory、Techpriests）。
- Gridkeys：近戰姿態改去 F、戰鬥姿態去 F1；Dark Eldar 全局技能改去 Alt+鍵，讓出 Shift+WASD；選項選單改去 Escape。
- Automatch 預設關閉 Resource Sharing；Fortress（3 人圖）移出 Automatch 圖池。
- 修取消建造時退回過多資源的 exploit。
- 戰役：Winter Assault Order 第 2 關，防止隱藏 Chaos 單位在玩家打 Eldar 段時觸發失敗；與關 Field Command 未設集結點就不出兵。
- 修任務對白可能不觸發或跳行。
- 模組：相容基於 Dark Crusade／Soulstorm、.module 含 DXP2 類子模組的線性戰役模組（公告舉例 Ultimate Apocalypse 等）。

當時公告列了一批「目標 9 月修」的已知問題（例如 Automatch 不正確載入 Gridkeys、戰略點在 shroud 不可見、Dark Eldar Raider 卸載等）。其後補丁是否逐項修完，要用後續公告對，不要把 8 月底這張已知問題表當成 2026 年 12 月仍然全部存在。

### 2.2.0（2025-09-10）——戰役腳本／裝備，錄影前值得知

來源：官方正文由 Steam ISteamNews API（appid 3556750，gid 1810503566389376，標題 2.2.0 Update Patch Notes）打開；公告列表 https://store.steampowered.com/news/app/3556750 ；備份 raw/steam-news/2025-09-10_2.2.0_Update_Patch_Notes.txt

- Dark Crusade 與 Soulstorm 戰役：Honour Guard 若在腳本任務中加入小隊，不再被算作損失。
- Dawn of War（Tartarus）第 1 關：修敵人從起重機裡刷新的地形。
- Tartarus 第 2 關：修目標可能不正確清除、令關卡完不到。
- Winter Assault Order 第 2 關：再修可能要完成所有子目標先完關的腳本；再修擋住部隊離開 Field Command 的地形。
- Winter Assault：修錯誤 impassable 地形令 Squiggoth 卡住；修 Disorder 第 4 關天空旋轉。
- Dark Crusade：修禁衛軍 Governor Raiment 這件 wargear，令人口上限可以正確超過 20。
- Soulstorm：更新 Tau 與 Space Marine stronghold 任務對白，避免缺英文對白。

### 其後版本（摘要，詳見原文）

API 顯示往後還有 2.3.x 至 2.10.x 一連串更新（含多人平衡與熱修）。本輪把全文存底，解說筆記只摘與戰役／操作最直接相關、以及版本定位：

- 2.10.0（2026-08-11）：官方正文由 Steam ISteamNews API（appid 3556750，gid 1840310314354657，標題 2.10.0 Update Patch Notes）打開；公告列表 https://store.steampowered.com/news/app/3556750 ；備份 raw/steam-news/ ——公告寫「滿一年支援」，往後更新節奏可能放慢，等多人 meta 穩定，並繼續熱修與平衡。內文大量多人種族數值調整（本輪未逐條譯入；若要說明 2026 年中後的對戰，應對這篇與之後熱修，不要只用經典 1.x 印象）。
- 一週年公告（2026-08-14）：官方正文由 Steam ISteamNews API（appid 3556750，gid 1840944183780278，標題 One Year Anniversary）打開；公告列表 https://store.steampowered.com/news/app/3556750 ；備份 raw/steam-news/ ——官方感謝玩家，並寫達到 750,000 份銷量。發行滿一年這日與 Steam 商店標的 2025-08-14 一致，可作為「商店頁 8 月 14 日」說法的旁證；Wikipedia 8 月 15 日衝突仍然存在，不要說已經解決。
- 2.10.3 Hot Fix（2026-09-17）：官方正文由 Steam ISteamNews API（appid 3556750，gid 1844115010492677，標題 2.10.3 Hot Fix）打開；公告列表 https://store.steampowered.com/news/app/3556750 ；備份 raw/steam-news/ ——修外交選單向盟友進貢 Requisition／Power 時失效；修 Windows Smart App Control 會擋未簽名 DLL；Winter Assault Disorder 第 4 關開場過場可能致命 scar error；Soulstorm Tau Stronghold 任務期間可能致命 scar error。

截至 2026-12-01 這次 API 查詢，未見到 2.10.3 之後的更新公告。
