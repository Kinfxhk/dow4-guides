# Dawn of War — Definitive Edition

## 這是什麼、有沒有這個版本？

有。Relic Entertainment 開發與發行。Steam 商店頁：**Release Date: Aug 14, 2025**。內容是原版 Dawn of War **包含全部資料片**，並有畫面、鏡頭、路徑尋找、64-bit 平台與整合 Mod Manager。

Fandom 專頁 infobox 亦寫 **14th August, 2025**，並寫 2025-05-22 在 Warhammer Skulls 2025 宣布。但同一頁正文仍留住「The game will release in late 2025」的舊句，明顯過時。

**發行日衝突**：Wikipedia DoW 條目寫 Definitive Edition 於 **August 15, 2025** 發行。Steam 商店與 Fandom infobox 寫 **August 14, 2025**。解說建議：「2025 年 8 月中發行；Steam 商店頁標 8 月 14 日，Wikipedia 寫 8 月 15 日，來源不完全一致。」

來源：

- https://store.steampowered.com/app/3556750/Warhammer_40000_Dawn_of_War__Definitive_Edition/ — 打開 2026-12-01 香港時間
- https://dow.fandom.com/wiki/Warhammer_40,000:_Dawn_of_War_-_Definitive_Edition — 修訂 2025-08-20
- https://en.wikipedia.org/wiki/Warhammer_40,000:_Dawn_of_War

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

Steam 用戶評（as_of 打開商店頁）：英文 87% of 7,102 Very Positive；近 30 日 93% of 353 Very Positive。

## 操作

見 `controls-hotkeys.md`：Relic 由 2.1.0 起提供 Classic／Grid（QWERTY、AZERTY、QWERTZ）／Modern 五個預設，並以 Shift+WASD 作為第二組鏡頭平移（方向鍵仍然可用）。

## 與 Anniversary Edition 的關係

Wikipedia：2024-09-19 Steam／GOG 以 Anniversary Edition 取代 Master Collection，原版持有者免費升級。DE 與 Anniversary 的價錢／升級折扣，在商店頁未完整摘錄（搜尋曾見新聞稿數字，但 Games Press 要登入、新聞頁未作為已打開正本）。標：升級政策細節未能由已打開頁完整核實。

## 後續補充（2026-12-01 10:40 香港時間）

來源：https://store.steampowered.com/news/app/3556750/view/498330460301034045 https://store.steampowered.com/news/app/3556750

### 官方確認：2.1.0（2025-08-27）

來源：https://store.steampowered.com/news/app/3556750/view/498330460301034045

與 Relic Help（Updated Aug 28, 2025）一致。操作要點：

- 鏡頭第二組平移在所有鍵位套裝設為 Shift+WASD（AZERTY grid 則為對應的 Shift+ZQSD）；方向鍵仍然可用。
- 鍵位 lua 會複製到使用者 Profile/Profile 目錄，無需解包即可修改。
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

來源：https://store.steampowered.com/news/app/3556750

- Dark Crusade 與 Soulstorm 戰役：Honour Guard 若在腳本任務中加入小隊，不再被算作損失。
- Dawn of War（Tartarus）第 1 關：修敵人從起重機裡刷新的地形。
- Tartarus 第 2 關：修目標可能不正確清除、令關卡完不到。
- Winter Assault Order 第 2 關：再修可能要完成所有子目標先完關的腳本；再修擋住部隊離開 Field Command 的地形。
- Winter Assault：修錯誤 impassable 地形令 Squiggoth 卡住；修 Disorder 第 4 關天空旋轉。
- Dark Crusade：修禁衛軍 Governor Raiment 這件 wargear，令人口上限可以正確超過 20。
- Soulstorm：更新 Tau 與 Space Marine stronghold 任務對白，避免缺英文對白。

### 其後版本（摘要，詳見原文）

其後還有 2.3.x 至 2.10.x 一連串更新（含多人平衡與熱修）。這裡只記與戰役和操作直接相關的版本：

來源：https://store.steampowered.com/news/app/3556750
來源：https://store.steampowered.com/news/app/3556750
來源：https://store.steampowered.com/news/app/3556750

截至 2026-12-01，未見到 2.10.3 之後的更新公告。
