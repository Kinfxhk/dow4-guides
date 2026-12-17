---
locale: zh-Hant
slug: system-reqs
title: 系統需求
updated: 2026-12-18
---

# 系統需求

> 標籤：**官方**／**第三方**／**尚未確認**。定義見 [資料標籤](badge-legend.md)。站點說明見 [非官方粉絲攻略聲明](disclaimer.md)。

**【官方】** Steam 只標 Windows。沒有 Mac／Linux 官方支援。遊戲另將登上 NVIDIA GeForce NOW。

## Steam 列出的需求

建議欄留空的項目，Steam 沒有另寫數字。

| 項目 | 最低 | 建議 |
|---|---|---|
| 系統 | 64 位元系統 | |
| 作業系統 | Windows 11 | Windows 11 |
| CPU | Intel Core i5-10600K 或 AMD Ryzen 5 2600X | Intel Core i7-12700 或 AMD Ryzen 5 7600X |
| RAM | 16 GB | 32 GB |
| GPU | Nvidia GeForce GTX 1660, AMD RadeonRX 5700 | Nvidia GeForce RTX 3060 Ti, AMD Radeon RX 9060 8GB |
| 儲存 | 125 GB | 125 GB |

來源：https://store.steampowered.com/app/2272360/Warhammer_40000_Dawn_of_War_IV/

## 官方補充

Deep Silver「Prepare Your Systems」：

- 遊戲**可以**在 Windows 10 運行。Microsoft 已結束 Win10 正式支援，所以公開需求列 Windows 11。Win10 與 Linux **都非正式支援**，之後的更新不保證能繼續跑。Closed Beta 能跑，不代表之後一直相容。
- 125 GB 是為更新與 DLC 預留。當時安裝約 100 GB，其中過場約 25 GB。
- 16 GB 仍是最低。32 GB 是為更順與背景程式預留。24 GB 也能跑，要看背景程式佔多少。

來源：https://www.deepsilver.com/games/dawn-of-war-iv/news/prepare-your-systems-for-warhammer-40-000-dawn-of-war-iv

## Day 1 Patch：32:9

**【官方】** Day 1 Patch 新增 32:9 超寬螢幕的實驗性支援。公告把它標成 experimental，不是已完成的正式解析度支援。

來源：https://store.steampowered.com/news/app/2272360/view/1851095567573026
https://www.deepsilver.com/games/dawn-of-war-iv/news/day-1-patch

## 社群回報與啟動疑難（第三方／尚未確認）

**【第三方／尚未確認】** Steam 討論區多名玩家回報，在啟用 Windows 11「Smart App Control（智慧型應用程式控制）」的電腦啟動《Dawn of War IV》時，會出現 Steam 錯誤 `0x11C7`（事件檢視器記錄 Code Integrity Event ID 3077／3089 封鎖 `DawnOfWar4.exe`）。官方目前尚未將此項列入已知問題或發布修正簽章，僅屬社群回報備忘。

來源：https://steamcommunity.com/app/2272360/discussions/0/573808248245775141/

**【第三方／尚未確認】** 另有多名使用 GTX 1080 Ti 或 10 系顯卡的玩家回報，Necrons 單位或特效出現時，遊戲會凍結、音效卡住，然後無回應或崩潰到桌面。Archangel 在版本 1.0.4（2026_11_delivery_day1）寫到平常可維持 60 幀，只在腳本 Necron 事件崩潰，Player.log 末段重複 `d3d11: failed to create buffer`（`0x887A0005`）；降低畫質、驗證檔案、關閉 Smart App Control 都沒有用，Hardûn 回覆同樣情況。另一討論裡，Commander（GTX 1080 Ti）稱只在對上 Necrons、約第 4 至 5 波崩潰；Titan of helldriver issues 稱對 AdMech 能打完，對 Necrons、Last Stand 的 Necron 波次或 Chronomancer 則崩潰，獸人戰役約六成沒有這問題；TMiR 稱用 10 系卡時，10 次有 8 次在做完一項科技後約 5 秒內崩潰。留言者 Seren 寫把 DXVK 2.4.1 的 `d3d11.dll` 與 `dxgi.dll` 放進遊戲目錄後，自己的 Necron 凍結消失；Commander 把該則標成解答，但寫到不確定是這個做法還是關閉 V-Sync 才停下來。官方最低 GPU 是 GTX 1660，10 系不在公開最低需求內。PLAION 玩家支援的 Hotfix Update 1.0.6 寫，已修正與 Necrons 並肩或對戰時可能崩潰的問題，但沒有寫顯示卡型號，也沒有寫 10 系。本站未實機覆核，不把這則當成 10 系已修復，亦不把第三方 DLL 當成官方修法。2026-12-12，同一帖的 nattie 寫，自己是 GTX 1060 3GB、Intel Core i5-14600KF、32GB，客戶端字串寫成 1.0.7+7087.119646.2026-12-10T12-45-40（2026_12_delivery_patch1）、DX11。nattie 稱 Hotfix 1.0.6 同 Patch 1 之後，Necron 單位或特效出現時仍然凍結並崩潰到桌面，第一次見到是 1.0.5；同時 Windows 記錄 NVIDIA 驅動重設（nvlddmkm event 153），Player.log 在生成 Necron_Scarabs_Random 同 Disintegration_Unit_Base 之後，以同一個 `d3d11: failed to create buffer`（`0x887A0005`）結束，並稱 14 次崩潰都在 Necron 戰役。同日 djentleman 寫自己是 GTX 1060 6GB、i7-8700K、32GB，有 Necron 單位的戰役任務會崩潰，但沒有重寫這串版本字。這串 1.0.7 是玩家自己寫的。官方 Patch 1 沒有版本號，也沒有寫 10 系或這個錯誤碼。不把 1.0.7 當成官方版本名，亦不把帖內複製 DLL 的步驟當成解法。

來源：https://steamcommunity.com/app/2272360/discussions/0/573808248245972084/
https://steamcommunity.com/app/2272360/discussions/0/573808248245855766/
https://playersupport.plaion.com/en/support/solutions/articles/10000027194-hotfix-update-1-0-6

**【第三方／尚未確認】** 2026-12-10，Steam 玩家 H.R.A.W. 稱自己用 GTX 1070、Intel Core i5-6500、16GB 記憶體。沒有 Necrons 的對局，例如太空陸戰隊對獸人，可以穩定打完；戰役、遭遇戰或多人一旦 Necrons 在場，就會凍結或崩潰。作者把觸發收窄到自己所寫的 Canoptek-Fertigung、Animationsgalerie、Konvergenz der Herrschaft、Energie-Tegel，以及 Kanoptech-Spinne、Nekromant、Necron-Krieger、Skarabäen，並稱刻意避開後對局可以更久，甚至不崩潰。作者寫 Hotfix 1.0.5 同 12 月 8 日的 Steam 更新都沒有完全止住。把解析度降到最低、改視窗模式仍然會在那些觸發上崩潰。留言者 KodeMonkey 只指出這部電腦的處理器同顯示卡低於公開最低需求（GTX 1660）。作者其後回覆，其他派系的 3v3 可以打完，簡單的 1v1、Necrons 對太空陸戰隊卻可能幾分鐘內崩潰，甚至人還在基地、大規模戰鬥未開始也會。本站未實機覆核。不把避開那些建築或單位寫成解法，亦不把 1.0.6 標成 10 系已修復。

來源：https://steamcommunity.com/app/2272360/discussions/0/574934781721168548/

## Patch 2（2026-12-18）

**【官方】** Steam 社區公告於 2026-12-18 00:14:27（香港時間）發布 Patch 2。標題沒有版本號。Deep Silver 美國英文新聞第 1 頁現有 Patch 2，卡片日期印 12/17/2026，沒有鐘點。文件標題是 Dawn of War IV (US) - Patch 2。正文沒有版本號。本站未實機覆核。穩定項只寫：修正 Necron 傳送著色器在某些顯示卡上可能令遊戲崩潰。沒有卡型號，沒有錯誤代碼，也沒有寫 d3d11: failed to create buffer 或 0x887A0005。上方 10 系與 GTX 1060 的回報不標成已修復。

來源：https://store.steampowered.com/news/app/2272360/view/1852363463730472
https://www.deepsilver.com/games/dawn-of-war-iv/news/patch-2
