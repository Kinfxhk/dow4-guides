---
locale: ja
slug: system-reqs
title: 動作環境
updated: 2026-12-18
---

# 動作環境

> ラベル：**公式**／**第三者**／**未確認**。定義は [資料ラベル](badge-legend.md)。免責は [非公式ファンガイドに関する免責](disclaimer.md)。

**【公式】** Steam は Windows のみです。Mac／Linux の公式対応はありません。NVIDIA GeForce NOW でも提供されます。

## Steam に記載された要件

推奨欄が空なのは、Steam が別の数値を書いていない項目です。

| 項目 | 最低 | 推奨 |
|---|---|---|
| システム | 64ビット OS | |
| OS | Windows 11 | Windows 11 |
| CPU | Intel Core i5-10600K または AMD Ryzen 5 2600X | Intel Core i7-12700 または AMD Ryzen 5 7600X |
| RAM | 16 GB | 32 GB |
| GPU | Nvidia GeForce GTX 1660, AMD RadeonRX 5700 | Nvidia GeForce RTX 3060 Ti, AMD Radeon RX 9060 8GB |
| ストレージ | 125 GB | 125 GB |

出典：https://store.steampowered.com/app/2272360/Warhammer_40000_Dawn_of_War_IV/

## 公式の補足

Deep Silver の「Prepare Your Systems」：

- ゲームは Windows 10 でも**動作し得ます**。Microsoft が Win10 の公式サポートを終了したため、公表要件は Windows 11 です。Win10 も Linux も**公式対応ではなく**、今後の更新で動き続ける保証はありません。Closed Beta が動いたことは、その後も互換が続く約束ではありません。
- 125 GB は更新と DLC の余裕を見た数字です。当時のインストールは約 100 GB、うちカットシーン約 25 GB。
- 16 GB は依然として最低です。32 GB は、より滑らかな動作と常駐アプリのための推奨です。24 GB でも動きますが、ほかのソフトがどれだけメモリを使うかによります。

出典：https://www.deepsilver.com/games/dawn-of-war-iv/news/prepare-your-systems-for-warhammer-40-000-dawn-of-war-iv

## Day 1 Patch：32:9

**【公式】** Day 1 Patch は、32:9 ウルトラワイドモニターの実験的サポートを追加しました。experimental と書かれており、完成した解像度対応ではありません。

出典：https://store.steampowered.com/news/app/2272360/view/1851095567573026
https://www.deepsilver.com/games/dawn-of-war-iv/news/day-1-patch

## コミュニティ報告の起動トラブル情報（第三者／未確認）

**【第三者／未確認】** Steam 掲示板で、Smart App Control が有効な Windows 11 環境で『Dawn of War IV』を起動すると Steam エラー `0x11C7`（イベントビューアーに Code Integrity Event ID 3077／3089 による `DawnOfWar4.exe` ブロック記録）が発生すると複数プレイヤーが報告している。公式の既知の問題には未記載。

出典：https://steamcommunity.com/app/2272360/discussions/0/573808248245775141/

**【第三者／未確認】** GTX 1080 Ti または 10 系 GPU の複数プレイヤーが、Necrons のユニットや演出が出るとゲームがフリーズし、音声が引っかかり、応答なしまたはデスクトップへ落ちると報告している。Archangel はバージョン 1.0.4（2026_11_delivery_day1）で、普段は 60 fps を維持し、スクリプトの Necron イベントでのみ落ち、Player.log 末尾に `d3d11: failed to create buffer`（`0x887A0005`）が繰り返されると書いた。画質を下げ、ファイル検証をし、Smart App Control を切っても直らず、Hardûn も同じだと返信している。別スレでは Commander（GTX 1080 Ti）が Necrons 対戦の第 4 から 5 波付近だけで落ちると書き、Titan of helldriver issues は AdMech 戦は最後まで進み、Necrons、Last Stand の Necron ウェーブ、Chronomancer では落ち、Ork キャンペーンの約 6 割では起きなかったと書いている。TMiR は 10 系カードで 10 回中 8 回、テック完了の約 5 秒以内に落ちたとしている。コメントの Seren は DXVK 2.4.1 の `d3d11.dll` と `dxgi.dll` をゲームフォルダに置くと自分の Necron フリーズは消えたと書き、Commander はその返信を解決策にしたが、それが効いたのか V-Sync を切ったのが効いたのかは分からないと書いている。公式の最低 GPU は GTX 1660 で、10 系は公開された最低要件に含まれない。PLAION プレイヤーサポートの Hotfix Update 1.0.6 は、Necrons と共闘または対戦したときのクラッシュを修正したと書くが、グラフィックカードの型番も 10 シリーズも書いていない。当サイトは実機未確認であり、これを 10 シリーズの修正とは扱わず、第三者 DLL も公式の修正とは扱わない。2026-12-12、同じスレの nattie は、自分の PC が GTX 1060 3GB、Intel Core i5-14600KF、メモリ 32GB で、クライアントの文字列は 1.0.7+7087.119646.2026-12-10T12-45-40（2026_12_delivery_patch1）、DX11 だと書いている。nattie は、Hotfix 1.0.6 と Patch 1 のあとでも Necron のユニットや演出が出るとフリーズしてデスクトップへ落ち、最初に見たのは 1.0.5 だとしている。同時に Windows は NVIDIA ドライバのリセット（nvlddmkm event 153）を記録し、Player.log は Necron_Scarabs_Random と Disintegration_Unit_Base を生成したあと、同じ `d3d11: failed to create buffer`（`0x887A0005`）で終わる。nattie は 14 回のクラッシュがすべて Necron キャンペーンだとしている。同じ日、djentleman は GTX 1060 6GB、i7-8700K、メモリ 32GB で、Necron ユニットがいるキャンペーン任務がクラッシュすると書くが、このバージョン文字列は書き直していない。この 1.0.7 はプレイヤー自身の表記である。公式 Patch 1 にバージョン番号はなく、10 シリーズもこのエラーコードも書いていない。1.0.7 は公式のバージョン名とは扱わず、スレ内の DLL コピー手順も対処とは扱わない。

出典：https://steamcommunity.com/app/2272360/discussions/0/573808248245972084/
https://steamcommunity.com/app/2272360/discussions/0/573808248245855766/
https://playersupport.plaion.com/en/support/solutions/articles/10000027194-hotfix-update-1-0-6

**【第三者／未確認】** 2026-12-10、Steam の H.R.A.W. は、自分の PC が GTX 1070、Intel Core i5-6500、メモリ 16GB だと書いている。Necrons がいない試合、たとえば Space Marines 対 Orks は安定して最後まで進む。キャンペーン、Skirmish、マルチでは Necrons がマップに出るとフリーズまたはクラッシュする。作者は引き金を、自分の表記である Canoptek-Fertigung、Animationsgalerie、Konvergenz der Herrschaft、Energie-Tegel、および Kanoptech-Spinne、Nekromant、Necron-Krieger、Skarabäen に絞り、これらを避けると試合が長く続くか、クラッシュせずに済むと書いている。Hotfix 1.0.5 も 12 月 8 日の Steam 更新も、完全には止めていないとしている。解像度を最低まで下げ、ウィンドウモードにしても、それらの引き金では落ちた。コメントの KodeMonkey は、CPU とグラフィックカードが公開された最低要件（GTX 1660）を下回る点だけを指摘している。作者はその後、他勢力の 3v3 は最後まで進む一方、Necrons 対 Space Marines の簡単な 1v1 は数分で落ちることがあり、拠点にいて大規模戦闘が始まる前でも落ちると返している。本サイトは実機未確認。それらの建物やユニットを避ける手順は対処として書かず、1.0.6 も 10 シリーズの修正済みにはしない。

出典：https://steamcommunity.com/app/2272360/discussions/0/574934781721168548/

## Patch 2（2026-12-18）

**【公式】** Steam のコミュニティ告知が 2026-12-18 00:14:27（香港時間）に Patch 2 を公開した。題にバージョン番号はない。Deep Silver の米国英語ニュース 1 頁に Patch 2 がある。カードの日付は 12/17/2026 で、時刻はない。文書タイトルは Dawn of War IV (US) - Patch 2。本文にバージョン番号はない。本サイトは実機未確認。安定性の文は一つだけ。一部グラフィックカードでクラッシュし得た Necron のテレポート用シェーダーを修正した。型番もエラーコードもなく、d3d11: failed to create buffer も 0x887A0005 も書いていない。上の 10 シリーズと GTX 1060 の報告は修正済みにしない。

出典：https://store.steampowered.com/news/app/2272360/view/1852363463730472
https://www.deepsilver.com/games/dawn-of-war-iv/news/patch-2
