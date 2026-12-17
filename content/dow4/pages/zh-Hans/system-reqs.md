---
locale: zh-Hans
slug: system-reqs
title: 系统需求
updated: 2026-12-18
---

# 系统需求

> 标签：**官方**／**第三方**／**尚未确认**。定义见 [资料标签](badge-legend.md)。站点说明见 [非官方粉丝攻略声明](disclaimer.md)。

**【官方】** Steam 只标 Windows。没有 Mac／Linux 官方支持。游戏另将登上 NVIDIA GeForce NOW。

## Steam 列出的需求

建议栏留空的项目，Steam 没有另写数字。

| 项目 | 最低 | 建议 |
|---|---|---|
| 系统 | 64 位系统 | |
| 操作系统 | Windows 11 | Windows 11 |
| CPU | Intel Core i5-10600K 或 AMD Ryzen 5 2600X | Intel Core i7-12700 或 AMD Ryzen 5 7600X |
| RAM | 16 GB | 32 GB |
| GPU | Nvidia GeForce GTX 1660, AMD RadeonRX 5700 | Nvidia GeForce RTX 3060 Ti, AMD Radeon RX 9060 8GB |
| 存储 | 125 GB | 125 GB |

来源：https://store.steampowered.com/app/2272360/Warhammer_40000_Dawn_of_War_IV/

## 官方补充

Deep Silver「Prepare Your Systems」：

- 游戏**可以**在 Windows 10 运行。Microsoft 已结束 Win10 正式支持，所以公开需求列 Windows 11。Win10 和 Linux **都非正式支持**，之后的更新不保证能继续跑。Closed Beta 能跑，不代表之后一直兼容。
- 125 GB 是为更新和 DLC 预留。当时安装约 100 GB，其中过场约 25 GB。
- 16 GB 仍是最低。32 GB 是为更顺和后台程序预留。24 GB 也能跑，要看后台程序占多少。

来源：https://www.deepsilver.com/games/dawn-of-war-iv/news/prepare-your-systems-for-warhammer-40-000-dawn-of-war-iv

## Day 1 Patch：32:9

**【官方】** Day 1 Patch 新增 32:9 超宽屏幕的实验性支持。公告把它标成 experimental，不是已完成的正式分辨率支持。

来源：https://store.steampowered.com/news/app/2272360/view/1851095567573026
https://www.deepsilver.com/games/dawn-of-war-iv/news/day-1-patch

## 社区回报与启动疑难（第三方／尚未确认）

**【第三方／尚未确认】** Steam 讨论区多名玩家回报，在启用 Windows 11「Smart App Control（智能应用控制）」的电脑启动《Dawn of War IV》时，会出现 Steam 错误 `0x11C7`（事件查看器记录 Code Integrity Event ID 3077／3089 封锁 `DawnOfWar4.exe`）。官方目前尚未将此项列入已知问题或发布修正签名，仅属社区回报备忘。

来源：https://steamcommunity.com/app/2272360/discussions/0/573808248245775141/

**【第三方／尚未确认】** 另有多名使用 GTX 1080 Ti 或 10 系显卡的玩家回报，Necrons 单位或特效出现时，游戏会冻结、音效卡住，然后无响应或崩溃到桌面。Archangel 在版本 1.0.4（2026_11_delivery_day1）写到平常可维持 60 帧，只在脚本 Necron 事件崩溃，Player.log 末段重复 `d3d11: failed to create buffer`（`0x887A0005`）；降低画质、验证档案、关闭 Smart App Control 都没有用，Hardûn 回复同样情况。另一讨论里，Commander（GTX 1080 Ti）称只在对上 Necrons、约第 4 至 5 波崩溃；Titan of helldriver issues 称对 AdMech 能打完，对 Necrons、Last Stand 的 Necron 波次或 Chronomancer 则崩溃，兽人战役约六成没有这问题；TMiR 称用 10 系卡时，10 次有 8 次在做完一项科技后约 5 秒内崩溃。留言者 Seren 写把 DXVK 2.4.1 的 `d3d11.dll` 与 `dxgi.dll` 放进游戏目录后，自己的 Necron 冻结消失；Commander 把该则标成解答，但写到不确定是这个做法还是关闭 V-Sync 才停下来。官方最低 GPU 是 GTX 1660，10 系不在公开最低需求内。PLAION 玩家支持的 Hotfix Update 1.0.6 写，已修正与 Necrons 并肩或对战时可能崩溃的问题，但没有写显卡型号，也没有写 10 系。本站未实机复核，不把这则当成 10 系已修复，亦不把第三方 DLL 当成官方修法。2026-12-12，同一帖的 nattie 写，自己是 GTX 1060 3GB、Intel Core i5-14600KF、32GB，客户端字符串写成 1.0.7+7087.119646.2026-12-10T12-45-40（2026_12_delivery_patch1）、DX11。nattie 称 Hotfix 1.0.6 同 Patch 1 之后，Necron 单位或特效出现时仍然冻结并崩溃到桌面，第一次见到是 1.0.5；同时 Windows 记录 NVIDIA 驱动重设（nvlddmkm event 153），Player.log 在生成 Necron_Scarabs_Random 同 Disintegration_Unit_Base 之后，以同一个 `d3d11: failed to create buffer`（`0x887A0005`）结束，并称 14 次崩溃都在 Necron 战役。同日 djentleman 写自己是 GTX 1060 6GB、i7-8700K、32GB，有 Necron 单位的战役任务会崩溃，但没有重写这串版本字。这串 1.0.7 是玩家自己写的。官方 Patch 1 没有版本号，也没有写 10 系或这个错误码。不把 1.0.7 当成官方版本名，亦不把帖内复制 DLL 的步骤当成解法。

来源：https://steamcommunity.com/app/2272360/discussions/0/573808248245972084/
https://steamcommunity.com/app/2272360/discussions/0/573808248245855766/
https://playersupport.plaion.com/en/support/solutions/articles/10000027194-hotfix-update-1-0-6

**【第三方／尚未确认】** 2026-12-10，Steam 玩家 H.R.A.W. 称自己用 GTX 1070、Intel Core i5-6500、16GB 内存。没有 Necrons 的对局，例如星际战士对兽人，可以稳定打完；战役、遭遇战或多人一旦 Necrons 在场，就会冻结或崩溃。作者把触发收窄到自己所写的 Canoptek-Fertigung、Animationsgalerie、Konvergenz der Herrschaft、Energie-Tegel，以及 Kanoptech-Spinne、Nekromant、Necron-Krieger、Skarabäen，并称刻意避开后对局可以更久，甚至不崩溃。作者写 Hotfix 1.0.5 同 12 月 8 日的 Steam 更新都没有完全止住。把分辨率降到最低、改窗口模式仍然会在那些触发上崩溃。留言者 KodeMonkey 只指出这部电脑的处理器同显卡低于公开最低需求（GTX 1660）。作者其后回复，其他阵营的 3v3 可以打完，简单的 1v1、Necrons 对星际战士却可能几分钟内崩溃，甚至人还在基地、大规模战斗未开始也会。本站未实机复核。不把避开那些建筑或单位写成解法，亦不把 1.0.6 标成 10 系已修复。

来源：https://steamcommunity.com/app/2272360/discussions/0/574934781721168548/

## Patch 2（2026-12-18）

**【官方】** Steam 社区公告于 2026-12-18 00:14:27（香港时间）发布 Patch 2。标题没有版本号。Deep Silver 美国英文新闻第 1 页现有 Patch 2，卡片日期印 12/17/2026，没有钟点。文件标题是 Dawn of War IV (US) - Patch 2。正文没有版本号。本站未实机复核。稳定项只写：修正 Necron 传送着色器在某些显卡上可能令游戏崩溃。没有卡型号，没有错误代码，也没有写 d3d11: failed to create buffer 或 0x887A0005。上方 10 系与 GTX 1060 的回报不标成已修复。

来源：https://store.steampowered.com/news/app/2272360/view/1852363463730472
https://www.deepsilver.com/games/dawn-of-war-iv/news/patch-2
