# 操作與熱鍵（Controls / Hotkeys）

本輪打開時間：2026-12-01 上午（香港時間）。經典鍵位以**官方說明書 PDF** 同 **StrategyWiki Controls** 為準（兩者幾乎一致）。Definitive Edition 改鍵以 **Relic Help** 為準。DoW2 以 **Sega/Relic 熱鍵 PDF** 同 **Feral 手冊** 為準。

社區改鍵（AutoHotkey 等）只當「有人這樣做」的紀錄，不當官方建議；涉及多人時，已見社群自己提醒可能觸發反作弊——本輪未打開官方反作弊政策原文，故只轉述已見討論，不作保證。

---

## Dawn of War 1 系（原版／資料片／DE 的 Classic 預設）

### 滑鼠與控制組（Control groups）

StrategyWiki：

- 左鍵選擇單位；拖框選擇一組。
- **Ctrl + 1–0**：把現在的選擇指定到該熱鍵組。
- **再按 1–0**：再選那一組。

官方 Soulstorm 說明書封面熱鍵表**無單獨列出** Ctrl+1–0 這句（至少在本輪抽出的 HOT KEYS 頁未見）。控制組這一條以 StrategyWiki 為準。Wiki **沒有寫**「連按兩次該數字會跳鏡」——不要自行補這個常見 RTS 習慣，除非之後打開官方或遊戲內說明證實。

來源：https://strategywiki.org/wiki/Warhammer_40,000:_Dawn_of_War/Controls — 打開 2026-12-01 香港時間

### 鏡頭（Camera）

官方說明書與 StrategyWiki 一致：

| 按鍵 | 作用 |
|---|---|
| Backspace | Default Camera（預設鏡頭） |
| 按住 Alt + 移動滑鼠 | 旋轉鏡頭 |
| 滑鼠中鍵滾輪 | 拉近／拉遠 |
| 方向鍵，或游標移去螢幕邊緣 | 平移鏡頭 |

來源：官方 PDF https://cdn.akamai.steamstatic.com/steam/apps/9450/manuals/DOW1SS_ESD_MANUAL_UK.pdf （頁首 HOT KEYS；打開 2026-12-01 香港時間）；StrategyWiki 同上。

### 單位指令（Unit Commands）

| 按鍵 | 作用 |
|---|---|
| Q | Stop（停止） |
| V | Move（移動） |
| A | Attack Move（攻擊移動） |
| Z | Attack Melee（近戰攻擊） |
| B | Build（建造） |
| T | Attach/Detach（指揮官掛入／離開小隊） |
| G | Attack Ground（攻擊地面） |
| Delete | Scuttle（自毀） |
| N | Unload（卸載） |
| R | Reinforce（補充隊員） |
| L | Leader（加小隊長） |
| E | Repair（修理） |

### 交戰姿態（Engagement Stances）

| 按鍵 | 作用 |
|---|---|
| F1 | Hold Area |
| F2 | Stand Ground |
| F3 | Burn Down |
| F4 | Cease Fire |
| F5 | Attack |

### 武器姿態（Weapon Stances）

| 按鍵 | 作用 |
|---|---|
| F6 | Assault Stance（近戰姿態） |
| F7 | Ranged Stance（遠程姿態） |

### 全局

| 按鍵 | 作用 |
|---|---|
| Ctrl+P | Ping |
| Ctrl+E | 切換 ping 類型 |
| 按住 Shift | 指令佇列（Command Queue） |
| Pause | 暫停遊戲 |
| F10 | 暫停選單 |
| F11 | 目標選單 |
| F12 | 外交選單 |
| Enter | 同盟聊天 |
| Shift+Enter 或 Ctrl+Enter | 全體聊天 |
| Space | 循環事件佇列 |
| , | 循環空閒戰鬥單位 |
| . | 循環建造者 |
| Ctrl+R | 循環研究 |
| Ctrl+O | Overwatch 開／暫停 |
| Ctrl+K | 取消 Overwatch |

### 多重選擇

| 按鍵 | 作用 |
|---|---|
| Ctrl+Tab | 聚焦主要選擇 |
| Tab | 下一個主要選擇 |
| Shift+Tab | 上一個主要選擇 |
| 按住 Ctrl + 點單位 | 從選擇中移除 |

官方說明書與 StrategyWiki 上述表格一致。說明書後面還有好長的各族生產／升級熱鍵（例如部分 SM 升級），解說「起兵快捷鍵」時應直接看 PDF，不要憑記憶背成套。

來源：同上官方 PDF；StrategyWiki Controls。

### 解說時常用提醒（有來源）

- 攻略文經常叫你「infiltrate scouts／skull probes」、「dance」近戰單位、「切換 Whirlwind 的 cease fire」：對應熱鍵包括姿態 F1–F5、潛行是單位技能（不在上表全局鍵）、Attack Move 是 A。
- Fandom Under Siege 明確寫 Dreadnought 要設成攻擊姿態（F1、F3 或 F5）再放出去。來源：https://dow.fandom.com/wiki/Dawn_of_War/Under_Siege

---

## Definitive Edition：預設、改鍵、鏡頭

Relic 官方 Help（Staff，更新 2025-08-28）：

由 **2.1.0 更新**開始，五個熱鍵預設檔會複製到每個玩家 Profile 資料夾，通常是：

`C:\Users\[username]\AppData\Roaming\Relic Entertainment\Dawn of War\Profiles\Profile1`

（可用 `%AppData%/Relic Entertainment/Dawn of War/Profiles/Profile1`；AppData 預設隱藏。）

五個檔：

| 檔案 | 預設 |
|---|---|
| `keydefaults.lua` | Classic hotkeys（經典） |
| `keydefaults_grid.lua` | Gridkeys，QWERTTY 鍵盤 |
| `keydefaults_grid_azerty.lua` | Gridkeys，AZERTY |
| `keydefaults_grid_qwertz.lua` | Gridkeys，QWERTZ |
| `keydefaults_modern.lua` | Modern hotkeys（現代） |

自訂方法（官方建議另存新檔，不要直接改預設檔以免日後更新被蓋）：

1. 複製最接近你想要的檔（官方話其他條件相同時 `keydefaults_grid.lua` 最乾淨）。
2. 改名例如 `custom_keys.lua`，必須是 `.lua`。
3. 改 `bindings_locstring` 做選單顯示名（例如 `"Custom"`），`bindings_version` 可設 `1.0` 方便自己追蹤，再改裡面的綁定。
4. 下次啟動後，Options／Gameplay 下拉選單會出現這個項目。

**鏡頭綁定（官方示例，支援雙綁定）**：

```
camera_bindings =
{
camera_panleft = "Left,Shift+A",
camera_panright = "Right,Shift+D",
camera_panup = "Up,Shift+W",
camera_pandown = "Down,Shift+S",
camera_rotate = "Alt",
camera_defaultcam = "Backspace",
}
```

官方明確寫：

- **只有鏡頭控制支援雙綁定**（例如方向鍵＋Shift+WASD）；其他綁定不支援雙綁定。
- 舊自訂檔如果缺 `camera_bindings` 段，選單看到個名但會報錯，並回退到上一項（Modern）。
- 可以將 lua 放進 Profile 底下的模組／戰役子資料夾（DoWDE、W40K、WXP、DXP2、DXP3 分別對應 DE／原版／Winter Assault／Dark Crusade／Soulstorm），只對該模組生效。
- 載入順序靠 `bindings_version`：同名檔取**版本號較高**；版本相同則優先模組資料夾，然後 Profile，最後遊戲封包。所以直接改預設檔名而不改名，將來官方更新較新版本之後，你的改動可能不會被載入。

來源：https://help.relic.com/hc/en-us/articles/44152746678803-Customizing-Hotkeys-in-Warhammer-40-000-Dawn-of-War-Definitive-Edition — Relic Staff，更新 2025-08-28 — 打開 2026-12-01 香港時間

Steam 商店頁亦寫 DE 有「improved gameplay camera」、支援 4K、HUD 為寬螢幕優化。來源：https://store.steampowered.com/app/3556750/Warhammer_40000_Dawn_of_War__Definitive_Edition/

### 社區常見改鍵（未當官方）

搜尋可見有人用 AutoHotkey 把 WASD 映射成方向鍵，並建議改用 Grid 預設以免與 Attack Move（經典 A）衝突；亦有人提醒多人模式可能有反作弊疑慮。本輪**未把這些 Reddit／指南全文當已核實操作教程**，亦未打開官方反作弊說明。解說可以講：「DE 官方已提供 Shift+WASD 作為第二組鏡頭鍵；完整 WASD 單鍵鏡頭要自己改 lua 或用第三方工具，官方文件只保證 Shift+WASD 與方向鍵。」

---

## Dawn of War II（單機熱鍵）

來源：https://segaretro.org/images/8/8c/DoWII_Steam_hotkeys.pdf — 打開 2026-12-01 香港時間（pdftotext）。下表取自該 PDF 開頭「SINGLE PLAYER HOT KEYS」。排版是多欄，解讀以 PDF 原文為準。

**全局／單位（PDF 左欄）**：

| 按鍵 | 作用 |
|---|---|
| A | Attack Move |
| X | Fall Back（撤退） |
| E | Repair |
| R | Reinforce（註：PDF 標 MP Only） |
| G | Attack Ground |
| Z | Attack Melee |
| S | Stop |
| U | Exit All（PDF 標 MP Only） |
| Escape | 取消選擇單位／建築 |
| F10 | 遊戲內選項 |
| Ctrl+A | Select All |
| F1 | Select HQ |

與 DoW1 重要分別（解說好用）：**撤退是 X**、**停止是 S**（不是 Q）、有 **Fall Back** 這個戰役核心指令。

PDF 其餘大部分是各英雄／wargear／戰略能力熱鍵（例如 Thaddeus Assault Jump 為 Q，Frag Grenade 為 G 等）。完整表好長，錄某英雄前請直接對 PDF，不要憑記憶。

Feral 手冊有獨立章節：Camera Controls（移動、聚焦、縮放、角度）、Unit Selection、Hotkeys、Using your Units。本輪已打開手冊頁面，細項鍵位以 PDF 與手冊畫面為準；若要逐字抄 Extra 鏡頭鍵，下一輪可再擷取手冊該節全文。

來源：上述 PDF；https://www.feralinteractive.com/en/manuals/dawnofwar2/latest/linux/

---

## Last Stand

操作沿用 DoW2 戰役／多人機制（wiki.gg Introduction）。每人只控制一個英雄，熱鍵即該英雄技能／wargear 鍵，見 DoW2 PDF 與各 LS wargear 頁。無獨立「LS 專用鍵位表」在本輪已打開來源裡面（Feral 有 LS 模式說明，但不是另一套鍵盤）。

來源：https://dawnofwar2.wiki.gg/wiki/The_Last_Stand/Introduction

## 後續補充（2026-12-01 10:40 香港時間）

為什麼算新：官方 2.1.0 補丁正文已打開（先前只得 Relic Help 與二手轉載）。

來源：Steam 官方 2.1.0 公告 官方正文由 Steam ISteamNews API（appid 3556750，gid 1809235871559418）打開；可讀商店頁 https://store.steampowered.com/news/app/3556750/view/498330460301034045 （2025-08-27）；並見 Relic Help https://help.relic.com/hc/en-us/articles/44152746678803-Customizing-Hotkeys-in-Warhammer-40-000-Dawn-of-War-Definitive-Edition

- 官方公告確認：所有鍵位套裝的第二組鏡頭平移是 Shift+WASD（AZERTY grid 為 Shift+ZQSD）；方向鍵仍然可用。
- 鍵位檔會複製到使用者 Profile 目錄，方便改鍵。新增任何地區都可選的 AZERTY／QWERTZ Gridkeys。
- 修若干重疊熱鍵（公告舉：Ecclesiarchal Chapel、Haemonculus’ Laboratory、Techpriests）。
- Gridkeys 調整：近戰姿態 F、戰鬥姿態 F1；Dark Eldar 全局技能改 Alt+鍵以讓出 Shift+WASD；選項選單改 Escape。
- 2.1.0 當時已知：Gridkeys 在 Automatch 可能載入不正確（列在「目標 9 月修」）。之後有無完全修好要以後續補丁為準，本輪未逐條追蹤這一項到 2.10.3。
