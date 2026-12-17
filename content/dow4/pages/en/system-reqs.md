---
locale: en
slug: system-reqs
title: System requirements
updated: 2026-12-18
---

# System requirements

> Labels: **Official** / **Third-party** / **Unconfirmed**. See [Source labels](badge-legend.md). See the [Unofficial fan-guide disclaimer](disclaimer.md).

**[Official]** Steam lists Windows only. There is no official Mac or Linux support. The game will also be on NVIDIA GeForce NOW.

## What Steam lists

An empty recommended cell means Steam did not publish a separate figure.

| Item | Minimum | Recommended |
|---|---|---|
| System | 64-bit OS | |
| Operating system | Windows 11 | Windows 11 |
| CPU | Intel Core i5-10600K or AMD Ryzen 5 2600X | Intel Core i7-12700 or AMD Ryzen 5 7600X |
| RAM | 16 GB | 32 GB |
| GPU | Nvidia GeForce GTX 1660, AMD RadeonRX 5700 | Nvidia GeForce RTX 3060 Ti, AMD Radeon RX 9060 8GB |
| Storage | 125 GB | 125 GB |

Source: https://store.steampowered.com/app/2272360/Warhammer_40000_Dawn_of_War_IV/

## Official clarifications

Deep Silver's "Prepare Your Systems" post:

- The game **can** run on Windows 10. Microsoft has ended official Windows 10 support, so the published requirements list Windows 11. Neither Windows 10 nor Linux is officially supported, and later updates are not guaranteed to keep working there. Running the Closed Beta is not a promise of lasting compatibility.
- The 125 GB figure leaves room for updates and DLC. The install was then about 100 GB, including around 25 GB of cutscenes.
- 16 GB remains the minimum. 32 GB is the recommendation if you want smoother play with other programs open. 24 GB can also run the game, depending on what else is using memory.

Source: https://www.deepsilver.com/games/dawn-of-war-iv/news/prepare-your-systems-for-warhammer-40-000-dawn-of-war-iv

## Day 1 Patch: 32:9

**[Official]** The Day 1 Patch added experimental support for 32:9 ultrawide monitors. The note calls it experimental, not finished resolution support.

Sources: https://store.steampowered.com/news/app/2272360/view/1851095567573026
https://www.deepsilver.com/games/dawn-of-war-iv/news/day-1-patch

## Community launch-troubleshooting reports (Third-party / Unconfirmed)

**[Third-party / Unconfirmed]** Multiple players on Steam Discussions report that launching *Dawn of War IV* on Windows 11 with Smart App Control enabled fails with Steam error `0x11C7` (Windows Event Viewer logs Code Integrity Event ID 3077/3089 blocking `DawnOfWar4.exe`). Not yet listed in official known issues or patch notes.

Source: https://steamcommunity.com/app/2272360/discussions/0/573808248245775141/

**[Third-party / Unconfirmed]** Several players on a GTX 1080 Ti or other GTX 10-series card report that the game freezes, the audio loops, and it then stops responding or crashes to desktop when Necron units or their VFX appear. Archangel, on version 1.0.4 (2026_11_delivery_day1), says the game otherwise holds 60 fps and crashes only on scripted Necron events; the Player.log ends with repeated `d3d11: failed to create buffer` (`0x887A0005`). Lower presets, verifying files, and turning off Smart App Control did not help, and Hardûn reported the same. In a separate thread, Commander (GTX 1080 Ti) says the crash came only against Necrons, around wave 4 or 5. Titan of helldriver issues says an AdMech match finished, while Necrons, Last Stand Necron waves, or a Chronomancer crashed the game, and about 60% of the Ork campaign did not. TMiR says that on a 10-series card, 8 of 10 tests crashed within about 5 seconds of finishing a tech. Commenter Seren writes that placing DXVK 2.4.1's `d3d11.dll` and `dxgi.dll` in the game folder stopped the Necron freeze for them. Commander marked that reply as the answer but wrote that they were not sure whether it was that step or turning off V-Sync. The official minimum GPU is a GTX 1660; 10-series cards are not in the published minimum. PLAION Player Support's Hotfix Update 1.0.6 says it fixed crashes when fighting alongside or against Necrons, but it names no graphics card and does not mention the 10-series. This site has not checked it in-game, does not treat that note as a fix for 10-series cards, and does not treat third-party DLLs as an official fix. On 2026-12-12, nattie, in the same thread, writes that their PC is a GTX 1060 3GB, an Intel Core i5-14600KF, and 32GB of RAM, and that the client string reads 1.0.7+7087.119646.2026-12-10T12-45-40 (2026_12_delivery_patch1), DX11. nattie says the freeze and crash to desktop when Necron units or their VFX appear was still happening after Hotfix 1.0.6 and Patch 1, and was first seen on 1.0.5. At the same time Windows logs an NVIDIA driver reset (nvlddmkm event 153), and the Player.log ends with the same `d3d11: failed to create buffer` (`0x887A0005`) after spawning Necron_Scarabs_Random and Disintegration_Unit_Base. nattie says all 14 crashes were in the Necron campaign. The same day, djentleman writes that a GTX 1060 6GB, an i7-8700K, and 32GB of RAM crash in campaign missions that include Necron units, but does not restate that version string. The 1.0.7 string is the player's own wording. Official Patch 1 has no version number and does not name the 10-series or this error code. 1.0.7 is not treated as an official version name, and the thread's steps that copy DLLs are not treated as a fix.

Sources: https://steamcommunity.com/app/2272360/discussions/0/573808248245972084/
https://steamcommunity.com/app/2272360/discussions/0/573808248245855766/
https://playersupport.plaion.com/en/support/solutions/articles/10000027194-hotfix-update-1-0-6

**[Third-party / Unconfirmed]** On 2026-12-10, Steam player H.R.A.W. says their PC is a GTX 1070, Intel Core i5-6500, and 16GB of RAM. Matches without Necrons, such as Space Marines versus Orks, finish stably. Campaign, Skirmish, and multiplayer freeze or crash once Necrons are on the map. The author narrows the trigger to buildings and units they name as Canoptek-Fertigung, Animationsgalerie, Konvergenz der Herrschaft, Energie-Tegel, Kanoptech-Spinne, Nekromant, Necron-Krieger, and Skarabäen, and says avoiding those lets a match last longer or finish without a crash. They write that neither Hotfix 1.0.5 nor the 8 December Steam update fully stopped it. Dropping the resolution to the minimum and using windowed mode still crashed on those triggers. Commenter KodeMonkey only points out that the CPU and graphics card are below the published minimum (GTX 1660). The author replies that 3v3 matches with other factions can be finished, while a simple 1v1 of Necrons versus Space Marines can crash within a few minutes, sometimes while they are still in their base and before a large fight starts. This site has not checked it in-game. Avoiding those buildings or units is not written as a fix, and 1.0.6 is not marked as a 10-series fix.

Source: https://steamcommunity.com/app/2272360/discussions/0/574934781721168548/

## Patch 2 (2026-12-18)

**[Official]** The Steam community announcement at 2026-12-18 00:14:27 (Hong Kong time) publishes Patch 2. The title prints no version number. Deep Silver's US English news page 1 now lists Patch 2. The card prints 12/17/2026 and no clock. The document title is Dawn of War IV (US) - Patch 2. The body prints no version number. This site has not checked it in-game. The stability line only says it fixed Necron teleportation shaders that could crash the game on certain graphics cards. It names no card, no error code, and it does not use the words d3d11: failed to create buffer or 0x887A0005. The 10-series and GTX 1060 reports above are not marked fixed.

Sources: https://store.steampowered.com/news/app/2272360/view/1852363463730472
https://www.deepsilver.com/games/dawn-of-war-iv/news/patch-2
