---
locale: zh-Hant
slug: achievements-database
title: 成就、全單位數值與系統資料庫
updated: 2026-12-01
---

# 成就、全單位數值與系統資料庫

> 標籤：**官方**／**第三方**／**尚未確認**。定義見 [資料標籤](badge-legend.md)。本站是非官方粉絲攻略，聲明見 [非官方粉絲攻略聲明](disclaimer.md)。

本頁整合《Warhammer 40,000: Dawn of War IV》的 Steam 官方 43 項成就圖示與條件、指揮官版搶先體驗全 64 個可建單位與 10 位指揮官的實測數值、全 5 條戰役 68 關結構索引、6 大生態地區與對戰地圖、全派系建築／技能／科技樹總覽，以及塗裝工具 29 個官方預設方案縮圖。

## Steam 官方全 43 項成就與圖示

**【官方】** 以下成就名稱、圖示與解鎖條件直接取自 Steam 官方成就資料庫（App 2272360）。

| 圖示 | 成就名稱 | 解鎖條件 | 代碼 |
|---|---|---|---|
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_adm_campaign_finish.jpg" alt="出土釋放" loading="lazy" width="44" height="44"> | **出土釋放** | 完成機械修會戰役。 | `achieve_adm_campaign_finish` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_adm_count_rad.jpg" alt="輻射飽和" loading="lazy" width="44" height="44"> | **輻射飽和** | 使用輻射轟炸策略累計造成 500,000 傷害。 | `achieve_adm_count_rad` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_adm_count_shields.jpg" alt="機械庇護" loading="lazy" width="44" height="44"> | **機械庇護** | 累積建造 100 個發散力場產生器或虛空護盾產生器。 | `achieve_adm_count_shields` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_adm_noosphere_network.jpg" alt="心智空間增強" loading="lazy" width="44" height="44"> | **心智空間增強** | 在一場小規模衝突或多人對戰中達到最高心智空間網路強度，累計 25 次。 | `achieve_adm_noosphere_network` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_adm_trial_connectAll.jpg" alt="萬物於機械中歸一" loading="lazy" width="44" height="44"> | **萬物於機械中歸一** | 在小規模衝突或多人對戰中，將地圖上的所有資源點連結至心智空間網路。 | `achieve_adm_trial_connectAll` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_adm_trial_knight.jpg" alt="勝利預告" loading="lazy" width="44" height="44"> | **勝利預告** | 使用部署中的空投堡壘擊殺敵方單位。 | `achieve_adm_trial_knight` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_all_campaign_finish.jpg" alt="戰爭永恆" loading="lazy" width="44" height="44"> | **戰爭永恆** | 完成所有主要戰役。 | `achieve_all_campaign_finish` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_com_count_stratagems.jpg" alt="善用一切力量" loading="lazy" width="44" height="44"> | **善用一切力量** | 累計消耗 1,000 命令點數。 | `achieve_com_count_stratagems` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_com_count_units_killed.jpg" alt="誅敵者" loading="lazy" width="44" height="44"> | **誅敵者** | 累計擊殺 3,500 個敵方單位。 | `achieve_com_count_units_killed` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_com_count_units_produced.jpg" alt="集結軍勢" loading="lazy" width="44" height="44"> | **集結軍勢** | 累計生產 5,000 個單位。 | `achieve_com_count_units_produced` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_com_trial_paint.jpg" alt="專屬特色" loading="lazy" width="44" height="44"> | **專屬特色** | 在塗裝工具中建立自訂方案。 | `achieve_com_trial_paint` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_imp_campaign_finish.jpg" alt="戰爭又起" loading="lazy" width="44" height="44"> | **戰爭又起** | 完成序章。 | `achieve_imp_campaign_finish` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_campaign_finish.jpg" alt="黑暗之世" loading="lazy" width="44" height="44"> | **黑暗之世** | 完成太空死靈戰役。 | `achieve_nec_campaign_finish` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_count_teleport.jpg" alt="駭人進逼" loading="lazy" width="44" height="44"> | **駭人進逼** | 累計傳送 300 個太空死靈單位。 | `achieve_nec_count_teleport` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_powermatrix_cover.jpg" alt="偉大王朝" loading="lazy" width="44" height="44"> | **偉大王朝** | 累計拓展電力矩陣達 100,000 平方公尺。 | `achieve_nec_powermatrix_cover` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_trial_c03m04.jpg" alt="自始無懈" loading="lazy" width="44" height="44"> | **自始無懈** | 在不建造額外哨兵防衛塔的情況下，完成死者復甦。 | `achieve_nec_trial_c03m04` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_trial_c03m15.jpg" alt="幫倒忙" loading="lazy" width="44" height="44"> | **幫倒忙** | 在轉移中摧毀任何大門之前，摧毀歐克獸人基地。 | `achieve_nec_trial_c03m15` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_trial_ctan_monolith.jpg" alt="遠古宿怨" loading="lazy" width="44" height="44"> | **遠古宿怨** | 使用虛空巨龍星神碎片摧毀敵方夜石。 | `achieve_nec_trial_ctan_monolith` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_nec_trial_powerMatrix_all.jpg" alt="支配力奪還" loading="lazy" width="44" height="44"> | **支配力奪還** | 以電力矩陣覆蓋整個地圖。 | `achieve_nec_trial_powerMatrix_all` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_campaign_finish.jpg" alt="新老大來啦！" loading="lazy" width="44" height="44"> | **新老大來啦！** | 完成歐克獸人戰役。 | `achieve_ork_campaign_finish` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_count_building_damage.jpg" alt="滿滿武裝" loading="lazy" width="44" height="44"> | **滿滿武裝** | 使用歐克獸人建築累計造成 125,000 傷害。 | `achieve_ork_count_building_damage` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_count_warbossuniq_abi_damage.jpg" alt="獵頭者" loading="lazy" width="44" height="44"> | **獵頭者** | 使用戰爭頭目的能力累計造成 7,500 傷害。 | `achieve_ork_count_warbossuniq_abi_damage` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_reached_max_waaagh.jpg" alt="最大的 Waaagh！" loading="lazy" width="44" height="44"> | **最大的 Waaagh！** | 讓 Waaagh！爆滿 | `achieve_ork_reached_max_waaagh` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_trial_gorkanaut.jpg" alt="更大的踐踏者" loading="lazy" width="44" height="44"> | **更大的踐踏者** | 使用勾克機甲摧毀另一架勾克機甲。 | `achieve_ork_trial_gorkanaut` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_trial_gretchin.jpg" alt="學會謙卑" loading="lazy" width="44" height="44"> | **學會謙卑** | 用屁精使敵方指揮官喪失行動能力。 | `achieve_ork_trial_gretchin` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_ork_trial_rokdrop.jpg" alt="快點墜落！" loading="lazy" width="44" height="44"> | **快點墜落！** | 以單次石頭艦空投策略擊殺 4 個敵方單位。 | `achieve_ork_trial_rokdrop` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_skmp_trial_hard.jpg" alt="可憎智慧" loading="lazy" width="44" height="44"> | **可憎智慧** | 在最高難度下，贏得一場對抗 AI 的 1v1 小規模衝突對戰。 | `achieve_skmp_trial_hard` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_skmp_trial_lessPlayers.jpg" alt="絕不示弱" loading="lazy" width="44" height="44"> | **絕不示弱** | 在人數比敵方隊伍少的情況下，贏得一場小規模衝突對戰。 | `achieve_skmp_trial_lessPlayers` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_skmp_trial_requisition.jpg" alt="不惜一切" loading="lazy" width="44" height="44"> | **不惜一切** | 在單場小規模衝突或多人對戰中，花費至少 50,000 軍備。 | `achieve_skmp_trial_requisition` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_skmp_trial_rush.jpg" alt="閃電突擊" loading="lazy" width="44" height="44"> | **閃電突擊** | 在 5 分鐘內贏得一場小規模衝突或多人對戰。 | `achieve_skmp_trial_rush` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_skmp_trial_squad.jpg" alt="先鋒兵小分隊" loading="lazy" width="44" height="44"> | **先鋒兵小分隊** | 僅生產指揮官與最多 3 種同類型單位，贏得一場小規模衝突或多人對戰。 | `achieve_skmp_trial_squad` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_skmp_win.jpg" alt="唯有戰火不熄" loading="lazy" width="44" height="44"> | **唯有戰火不熄** | 在一場小規模衝突或多人對戰中獲勝。 | `achieve_skmp_win` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_spm_campaign_finish.jpg" alt="不計代價之勝" loading="lazy" width="44" height="44"> | **不計代價之勝** | 完成星際戰士戰役。 | `achieve_spm_campaign_finish` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_spm_count_deployed_droppods.jpg" alt="深度打擊" loading="lazy" width="44" height="44"> | **深度打擊** | 累計部署 150 個空投艙。 | `achieve_spm_count_deployed_droppods` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_spm_count_redeployment.jpg" alt="空降突入" loading="lazy" width="44" height="44"> | **空降突入** | 使用雷鷹中繼站累計部署 150 個單位。 | `achieve_spm_count_redeployment` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_spm_trial_dreadnought.jpg" alt="泰坦對決" loading="lazy" width="44" height="44"> | **泰坦對決** | 使用救贖者無畏機兵摧毀死亡機甲。 | `achieve_spm_trial_dreadnought` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_spm_trial_noRetreat.jpg" alt="寸土不讓" loading="lazy" width="44" height="44"> | **寸土不讓** | 扮演星際戰士，在不使用撤退的情況下，贏得一場小規模衝突或多人對戰。 | `achieve_spm_trial_noRetreat` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_spm_trial_noUpgrade.jpg" alt="戰力足矣" loading="lazy" width="44" height="44"> | **戰力足矣** | 扮演星際戰士，在不升級任何生產建築的情況下，贏得一場小規模衝突或多人對戰。 | `achieve_spm_trial_noUpgrade` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_tls_count_deployment.jpg" alt="擴編打擊部隊" loading="lazy" width="44" height="44"> | **擴編打擊部隊** | 在背水一戰中，至少消耗 500 部署點數。 | `achieve_tls_count_deployment` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_tls_count_med.jpg" alt="苦戰得生" loading="lazy" width="44" height="44"> | **苦戰得生** | 在背水一戰中，累計收集 75 份醫療補給。 | `achieve_tls_count_med` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_tls_survive_waves.jpg" alt="絕無憐憫，不予喘息" loading="lazy" width="44" height="44"> | **絕無憐憫，不予喘息** | 累計在背水一戰中撐過 500 波。 | `achieve_tls_survive_waves` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_tls_trial_doppelganger.jpg" alt="污穢倒影" loading="lazy" width="44" height="44"> | **污穢倒影** | 在背水一戰中，擊殺每位指揮官的分身。 | `achieve_tls_trial_doppelganger` |
| <img class="ach-icon" src="/dow4-guides/assets/icons/achievements/achieve_tls_unlock_all.jpg" alt="全副武裝" loading="lazy" width="44" height="44"> | **全副武裝** | 在背水一戰中，解鎖所有裝備，或讓某位指揮官達到最高等級。 | `achieve_tls_unlock_all` |

來源：https://store.steampowered.com/app/2272360/Warhammer_40000_Dawn_of_War_IV/

## 全 4 派系 64 個可建單位與 10 位指揮官實測數值

**【第三方】** 以下人數、總血量（HP）與小規模衝突造價整理自指揮官版搶先體驗實測資料（2026-11-30 至 12-01），隨日後平衡更新可能調整。

### Space Marines (16)

| 生產建築 | 單位／指揮官 | 定位 | 人數 / 血量 | 造價 |
|---|---|---|---|---|
| Chapter Keep | **Captain Cyrus** | Commander (Stealth Sniper) | 1 / 800 | 350 Req, 30 Power (30s) |
| Chapter Keep | **Chief Librarian Jonah Orion** | Commander (Psyker AOE) | 1 / 2000 | 350 Req, 50 Power (30s) |
| Chapter Keep | **Chaplain Ezrael** | Commander (Bike Aura) | 1 / 1600 | 550 Req, 40 Power (40s) |
| Chapter Keep | **Company Master Astoran** | Commander (Terminator) | 1 / 3000 | 450 Req, 50 Power (40s) |
| Chapel Barracks | **Infiltrator Squad** | Light Infantry (Stealth) | 5 / 1100 | 350 Req |
| Chapel Barracks | **Intercessor Squad** | All-Purpose Infantry | 5 / 1400 | 400 Req |
| Chapel Barracks | **Assault Intercessor Squad** | Melee Infantry | 5 / 1700 | 400 Req |
| Chapel Barracks | **Eliminator Squad** | Sniper Infantry | 3 / 900 | 450 Req |
| Chapel Barracks | **Invictor Tactical Warsuit** | Anti-Infantry Walker | 1 / 3800 | 470 Req, 40 Power |
| Sanctum | **Bladeguard Veteran Squad** | Elite Melee (50% Save) | 3 / 2400 | 500 Req, 20 Power |
| Sanctum | **Eradicator Squad** | Anti-Armour Infantry | 3 / 1800 | 450 Req, 30 Power |
| Sanctum | **Terminator Squad** | Elite Heavy Infantry | 5 / 3100 | 550 Req, 60 Power |
| Sanctum | **Redemptor Dreadnought** | All-Purpose Walker | 1 / 5500 | 720 Req, 75 Power |
| Armoury | **Outrider Squad** | Fast Melee Bikes | 3 / 1950 | 450 Req, 15 Power |
| Armoury | **Gladiator Reaper** | Anti-Infantry Vehicle | 1 / 6800 | 600 Req, 100 Power |
| Armoury | **Repulsor Executioner** | Super-Heavy Vehicle | 1 / 9500 | 1000 Req, 200 Power |

### Orks (19)

| 生產建築 | 單位／指揮官 | 定位 | 人數 / 血量 | 造價 |
|---|---|---|---|---|
| Mega Bossbunka | **Warboss Gorgutz** | Commander (Heavy Gunner) | 1 / 3500 | 400 Req, 30 Power, 18 Waaagh! |
| Mega Bossbunka | **Beastboss (Guzcutta)** | Commander (Melee) | 1 / 2800 | 375 Req, 20 Power, 10 Waaagh! |
| Mega Bossbunka | **Beastboss on Squigosaur** | Commander (Mounted) | 1 / 2800 | 550 Req, 40 Power, 18 Waaagh! |
| Mega Bossbunka | **Buzzsnap** | Psyker Infantry | 1 / 1700 | 400 Req, 20 Power, 18 Waaagh! |
| Mega Bossbunka | **Gorkanaut** | Super-Heavy Walker | 1 / 10000 | 800 Req, 100 Power, 70 Waaagh! |
| Mega Bossbunka | **Gretchin** | Utility / Builder | 10 / 600 | 50 Req |
| Boyz Fort | **Shoota Boyz** | Light Infantry (Free @ Max Waaagh!) | 10 / 1200 | 160 Req |
| Boyz Fort | **Slugga Boyz** | Melee Infantry (Free @ Max Waaagh!) | 10 / 1400 | 160 Req |
| Boyz Fort | **Stormboyz** | Jump Infantry | 10 / 2500 | 210 Req, 5 Power |
| Boyz Fort | **Flash Gitz** | Anti-Armour Infantry | 5 / 2500 | 250 Req, 25 Power, 10 Waaagh! |
| Boyz Fort | **Meganobz** | Elite Heavy Infantry | 3 / 4800 | 350 Req, 40 Power, 18 Waaagh! |
| Beast Snagga Hut | **Beast Snagga Boyz** | Heavy Infantry | 10 / 3000 | 150 Req, 15 Power |
| Beast Snagga Hut | **Bomb Squig Horde** | Explosive Beasts | 5 / 600 | 50 Req, 25 Power |
| Beast Snagga Hut | **Squighog Boyz** | Fast Melee / Anti-Vehicle | 3 / 1500 | 250 Req, 20 Power |
| Beast Snagga Hut | **Wurrboy** | Psyker Infantry | 1 / 1700 | 200 Req, 30 Power, 18 Waaagh! |
| Scrap 'Eap | **Mekboy** | Utility / Vehicle Repair | 1 / 1000 | 100 Req, 10 Power |
| Scrap 'Eap | **Deffkoptas** | Flying Infantry | 3 / 2100 | 300 Req, 20 Power |
| Scrap 'Eap | **Deff Dread** | All-Purpose Walker | 1 / 4000 | 430 Req, 45 Power, 28 Waaagh! |
| Scrap 'Eap | **Gunwagon** | Heavy Vehicle | 1 / 6500 | 500 Req, 70 Power, 40 Waaagh! |

### Necrons (15)

| 生產建築 | 單位／指揮官 | 定位 | 人數 / 血量 | 造價 |
|---|---|---|---|---|
| Tomb Citadel | **Chronomancer Thothmek** | Commander (40% Save / Time Control) | 1 / 2000 | 45 Dominion |
| Tomb Citadel | **Skorpekh Lord Ahmnok** | Commander (Melee, No Retreat) | 1 / 2200 | 60 Dominion |
| Tomb Citadel | **Canoptek Scarabs** | Light Constructs | 3 / 1050 | 6 Dominion |
| Tomb Citadel | **Necron Warriors** | Core Infantry | 10 / 2100 | 12 Dominion |
| Tomb Citadel | **Immortals** | Heavy Infantry | 5 / 2000 | 20 Dominion |
| Tomb Citadel | **Deathmarks** | Teleport Sniper Infantry | 5 / 1000 | 30 Dominion |
| Tomb Citadel | **Triarch Stalker** | All-Purpose Walker | 1 / 3000 | 45 Dominion |
| Tomb Citadel | **Lychguards** | Elite Melee Infantry | 5 / 2750 | 50 Dominion |
| Tomb Citadel | **Monolith** | Super-Heavy Construct (Eternity Gate) | 1 / 7000 | 120 Dominion |
| Tomb Citadel | **C'tan Shard of the Void Dragon** | Flying Monster | 1 / 10000 | 150 Dominion |
| Destroyer Crypt | **Skorpekh Destroyers** | Melee Elite | 3 / 2550 | 40 Dominion |
| Destroyer Crypt | **Lokhust Heavy Destroyer** | Anti-Armour | 1 / 2000 | 60 Dominion |
| Canoptek Foundry | **Canoptek Spyder** | Support / Builds Tomb Pylons | 1 / 1500 | 25 Dominion |
| Canoptek Foundry | **Canoptek Wraiths** | Fast Melee Constructs | 3 / 2400 | 55 Dominion |
| Canoptek Foundry | **Canoptek Doomstalker** | Artillery Walker | 1 / 4000 | 110 Dominion |

### Adeptus Mechanicus (14)

| 生產建築 | 單位／指揮官 | 定位 | 人數 / 血量 | 造價 |
|---|---|---|---|---|
| Dominus Forgeshrine | **Skitarii Marshal Sek-Ix-23** | Commander (3-Model Aura) | 3 / 1970 | 370 Req, 30 Power |
| Dominus Forgeshrine | **Technoarcheologist Potentia Delta-9** | Commander (Ranged Support) | 1 / 2200 | 400 Req, 35 Power |
| Dominus Forgeshrine | **Knight Castellan** | Super-Heavy Walker (Drop Keep) | 1 / 7000 | 1000 Req, 380 Power |
| Omnissian Cult | **Cybernetica Datasmith** | Builder / Repair / Kastelan Attach | 1 / 500 | 90 Req |
| Omnissian Cult | **Corpuscarii Electro-Priests** | All-Purpose Infantry | 5 / 1500 | 250 Req, 20 Power |
| Omnissian Cult | **Kataphron Breachers** | Anti-Armour Infantry | 3 / 1800 | 190 Req, 15 Power |
| Omnissian Cult | **Kataphron Destroyers** | Heavy Ranged Infantry | 3 / 1800 | 190 Req, 15 Power |
| Omnissian Cult | **Kastelan Robot Maniple** | Elite Constructs (Protocol Switch) | 2 / 2200 | 400 Req, 50 Power |
| War Cohort Altar | **Skitarii Rangers** | Long-Range Infantry (Scales w/ Noosphere) | 10 / 1100 | 100 Req |
| War Cohort Altar | **Skitarii Vanguards** | Light Infantry (Armour Debuff) | 10 / 1100 | 100 Req |
| War Cohort Altar | **Sicarian Ruststalkers** | Stealth Melee Assassins | 5 / 1000 | 240 Req, 18 Power |
| War Cohort Altar | **Ironstrider Ballistarius** | Fast Anti-Infantry Walker | 1 / 2000 | 370 Req, 30 Power |
| War Cohort Armoury | **Onager Dunecrawler** | Heavy Walker | 1 / 3200 | 550 Req, 60 Power |
| War Cohort Armoury | **Skorpius Disintegrator** | Heavy Tank | 1 / 4200 | 620 Req, 110 Power |

### 資源點前哨站與經濟規則

| 派系 | 前哨站 | 經濟與戰術定位 |
|---|---|---|
| Space Marines | Auspex Shrine | 1 級約 50 秒回本；前期先建 1 級，待 Power 拉滿後再升 3 級。 |
| Orks | Listening Shack | 每級每分鐘 +65 Requisition（2 級約 200 Req + 10 Power，3 級約 300 Req + 30 Power）。 |
| Necrons | Protocol Relay | 每級 15 Dominion（每分鐘 +2 Dominion），核心作用是大幅加快單位生產速度。 |
| Adeptus Mechanicus | Sensorium | 每級約 150 Req，擴大 Noosphere 網絡（遭拆毀會直接提高全軍造價）。 |

來源：https://allthings.how/dawn-of-war-4-units/
https://www.dawnofwar4db.com/beginners-guide

## 塗裝工具 29 個官方預設方案縮圖

**【官方】** 來自正式版（版本 6938.118397）塗裝工具內建的 29 個戰團、氏族、王朝與鑄造世界預設配色預覽。

<div class="scheme-grid">
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Algripinaa.png" alt="AdMech · Algripinaa" loading="lazy" width="96" height="96"><figcaption>AdMech · Algripinaa</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Graia.png" alt="AdMech · Graia" loading="lazy" width="96" height="96"><figcaption>AdMech · Graia</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Lucius.png" alt="AdMech · Lucius" loading="lazy" width="96" height="96"><figcaption>AdMech · Lucius</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Mars.png" alt="AdMech · Mars" loading="lazy" width="96" height="96"><figcaption>AdMech · Mars</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Metallica.png" alt="AdMech · Metallica" loading="lazy" width="96" height="96"><figcaption>AdMech · Metallica</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Ryza.png" alt="AdMech · Ryza" loading="lazy" width="96" height="96"><figcaption>AdMech · Ryza</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_adm_Stygiesviii.png" alt="AdMech · Stygiesviii" loading="lazy" width="96" height="96"><figcaption>AdMech · Stygiesviii</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_nec_Mephrit.png" alt="Necrons · Mephrit" loading="lazy" width="96" height="96"><figcaption>Necrons · Mephrit</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_nec_Neprekh.png" alt="Necrons · Neprekh" loading="lazy" width="96" height="96"><figcaption>Necrons · Neprekh</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_nec_Nihilakh.png" alt="Necrons · Nihilakh" loading="lazy" width="96" height="96"><figcaption>Necrons · Nihilakh</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_nec_Novokh.png" alt="Necrons · Novokh" loading="lazy" width="96" height="96"><figcaption>Necrons · Novokh</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_nec_Sautekh.png" alt="Necrons · Sautekh" loading="lazy" width="96" height="96"><figcaption>Necrons · Sautekh</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_nec_Szarekh.png" alt="Necrons · Szarekh" loading="lazy" width="96" height="96"><figcaption>Necrons · Szarekh</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_ork_Badmoons.png" alt="Orks · Badmoons" loading="lazy" width="96" height="96"><figcaption>Orks · Badmoons</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_ork_Bloodaxes.png" alt="Orks · Bloodaxes" loading="lazy" width="96" height="96"><figcaption>Orks · Bloodaxes</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_ork_Deathskulls.png" alt="Orks · Deathskulls" loading="lazy" width="96" height="96"><figcaption>Orks · Deathskulls</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_ork_Evilsuns.png" alt="Orks · Evilsuns" loading="lazy" width="96" height="96"><figcaption>Orks · Evilsuns</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_ork_Goffs.png" alt="Orks · Goffs" loading="lazy" width="96" height="96"><figcaption>Orks · Goffs</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_ork_Snakebites.png" alt="Orks · Snakebites" loading="lazy" width="96" height="96"><figcaption>Orks · Snakebites</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_BlackTemplars.png" alt="SM · BlackTemplars" loading="lazy" width="96" height="96"><figcaption>SM · BlackTemplars</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_BloodAngels.png" alt="SM · BloodAngels" loading="lazy" width="96" height="96"><figcaption>SM · BloodAngels</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_BloodRavens.png" alt="SM · BloodRavens" loading="lazy" width="96" height="96"><figcaption>SM · BloodRavens</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_DarkAngels.png" alt="SM · DarkAngels" loading="lazy" width="96" height="96"><figcaption>SM · DarkAngels</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_ImperialFists.png" alt="SM · ImperialFists" loading="lazy" width="96" height="96"><figcaption>SM · ImperialFists</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_RavenGuard.png" alt="SM · RavenGuard" loading="lazy" width="96" height="96"><figcaption>SM · RavenGuard</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_SpaceWolves.png" alt="SM · SpaceWolves" loading="lazy" width="96" height="96"><figcaption>SM · SpaceWolves</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_UltraMarines.png" alt="SM · UltraMarines" loading="lazy" width="96" height="96"><figcaption>SM · UltraMarines</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_RootScheme_spm_WhiteScars.png" alt="SM · WhiteScars" loading="lazy" width="96" height="96"><figcaption>SM · WhiteScars</figcaption></figure>
  <figure class="scheme-card"><img src="/dow4-guides/assets/icons/schemes/Icon_SPM_ArmyPainterPattern_2.png" alt="SM · Pattern 2" loading="lazy" width="96" height="96"><figcaption>SM · Pattern 2</figcaption></figure>
</div>

## 全 5 條戰役 68 關結構索引（不含劇透）

**【第三方】** 以下為正式版（6938.118397）資源目錄中收錄的關卡代碼、內部英文名與所屬生態戰區，不提供劇情結局或逐關劇透；建議遊玩順序與官方戰役介紹見 [戰役](campaign.md)。

<details class="spoil" markdown="1"><summary>展開查看 68 關戰役結構索引（含關卡代碼與生態戰區）</summary>

### C00 — 序章（Prologue） (2)

| Code | Mission Key | Biome / Area |
|---|---|---|
| `c00m01` | **OrkHunt** | DesertWasteland / NoMansLand |
| `c00m02` | **AngelsoftheEmperor** | DesertWasteland / NoMansLand |

### C01 — 歐克獸人戰役（Orks Campaign） (19)

| Code | Mission Key | Biome / Area |
|---|---|---|
| `c01m01` | **DaBeastBoss** | DesertWasteland / DesertIndustries |
| `c01m02` | **TooManyBosses** | Highlands / Scrapyard |
| `c01m03` | **DaRace** | Highlands / Scrapyard |
| `c01m04` | **BeastbossBestBoyz** | GreenHell / JungleEdge |
| `c01m05` | **DaBestBits_Gorgutz** | Highlands / Scrapyard |
| `c01m06` | **ShinyGubbinz** | GreenHell / JungleEdge |
| `c01m07` | **DaAlphaSquig** | DesertWasteland / DeepDesert |
| `c01m08` | **DaHills** | GreenHell / JungleEdge |
| `c01m09` | **HuntinHumies** | Highlands / SwampLands |
| `c01m10` | **GorkanautSmash** | DesertWasteland / NoMansLand |
| `c01m11` | **Lootas** | Highlands / Scrapyard |
| `c01m13` | **DaBiggestBoss** | DesertWasteland / BarrenFrontline |
| `c01m14` | **RokHunt** | DesertWasteland / NoMansLand |
| `c01m15` | **TimeTaRok** | Highlands / SwampLands |
| `c01m16` | **Gunwagons** | GreenHell / RuinedForest |
| `c01m17` | **PowerCut** | HiveCity / Slums |
| `c01m18` | **BossBrawl** | DesertWasteland / BarrenFrontline |
| `c01m19` | **IdolsOfGork** | GreenHell / RuinedForest |
| `c01m20` | **MekCity** | HiveCity / Slums |

### C02 — 機械修會戰役（Adeptus Mechanicus Campaign） (17)

| Code | Mission Key | Biome / Area |
|---|---|---|
| `c02m01` | **TheSignal** | DesertWasteland / DesertIndustries |
| `c02m02` | **ForwardBaseFabrication** | DesertWasteland / BarrenFrontline |
| `c02m03` | **TombEntranceIdentification** | DesertWasteland / NecronRuins |
| `c02m04` | **PowerSource** | Highlands / PrismSite |
| `c02m05` | **LockAndKey** | GreenHell / JungleEdge |
| `c02m06` | **TheTomb** | DesertWasteland / NecronRuins |
| `c02m07` | **BreakthroughAlpha** | GreenHell / JungleEdge |
| `c02m08` | **BreakthroughBeta** | DesertWasteland / DeepDesert |
| `c02m09` | **QuestorMechanicus** | GreenHell / RuinedForest |
| `c02m10` | **Blackout** | Highlands / Scrapyard |
| `c02m11` | **Betrayal** | HiveCity / Manufactorum |
| `c02m12` | **TheAnnihilith** | DesertWasteland / NecronRuins |
| `c02m13` | **ManufactorumDefence** | HiveCity / Manufactorum |
| `c02m14` | **HiveCityDefence** | HiveCity / HighStratum |
| `c02m15` | **ManofactorumCounterattack** | HiveCity / Manufactorum |
| `c02m16` | **HiveCityCounterattack** | HiveCity / HighStratum |
| `c02m17` | **TheAideOfRavens** | HiveCity / HighStratum |

### C03 — 太空死靈戰役（Necrons Campaign） (16)

| Code | Mission Key | Biome / Area |
|---|---|---|
| `c03m01` | **Returned** | DesertWasteland / NecronRuins |
| `c03m02` | **crusade** | HiveCity / Manufactorum |
| `c03m03` | **ShatteredMemories** | Iceland / NorthernFortress |
| `c03m04` | **Reanimated** | GreenHell / RuinedForest |
| `c03m05` | **RoyalTomb** | Iceland / FrozenTombs |
| `c03m06` | **DestroyerOfWorlds** | Iceland / FrozenTombs |
| `c03m07` | **ExterminationCommand** | Iceland / VolcanicCoast |
| `c03m08` | **SOlarHarvester1** | Highlands / SwampLands |
| `c03m09` | **OblivionCrypt** | DesertWasteland / DeepDesert |
| `c03m10` | **SolarHarvester2** | DesertWasteland / DesertIndustries |
| `c03m11` | **Extinction** | Iceland / NorthernFortress |
| `c03m12` | **HiveAnnihilation** | HiveCity / HighStratum |
| `c03m13` | **SolarHarvester3** | Iceland / VolcanicCoast |
| `c03m14` | **ThePrism** | Highlands / PrismSite |
| `c03m15` | **Transference** | HiveCity / Slums |
| `c03m16` | **DeadSun** | Highlands / PrismSite |

### C04 — 星際戰士戰役（Space Marines Campaign） (14)

| Code | Mission Key | Biome / Area |
|---|---|---|
| `c04m01` | **HammerAssault** | Highlands / PrismSite |
| `c04m02` | **Beachhead** | HiveCity / Slums |
| `c04m03` | **IronAllies** | GreenHell / JungleEdge |
| `c04m04` | **SolarSyphon** | Highlands / SwampLands |
| `c04m05` | **GrandEngagement** | HiveCity / Slums |
| `c04m06` | **ColdFront** | Iceland / VolcanicCoast |
| `c04m07` | **FrozenDominion** | Iceland / FrozenTombs |
| `c04m08` | **Encirclement** | Iceland / VolcanicCoast |
| `c04m09` | **TundraRaid** | Iceland / FrozenTombs |
| `c04m10` | **Anomaly** | DesertWasteland / DesertIndustries |
| `c04m11` | **MarchOfSorrow** | Iceland / NorthernFortress |
| `c04m12` | **WaaaghNoMore** | DesertWasteland / DesertIndustries |
| `c04m13` | **TheLastBloodRaven** | Highlands / PrismSite |
| `c04m14` | **StarGods** | Highlands / PrismSite |

</details>

## 六大生態區、對局規則與全地圖清單

- **Biomes (6)**: `DesertWasteland`, `GreenHell`, `Highlands`, `HiveCity`, `Iceland`, `TheLastStand`
- **Mission / Match Rules (5)**: `Domination`, `Annihilation`, `Maelstrom`, `Race`, `Defence` (+ `Dropzone` & `CastleFight` map variants).
- **Skirmish / Multiplayer / Last Stand Map Variants (83)**: `DesertWasteland_BarrenFrontline_BarrenFrontline_LastStand_01`, `DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_2p_01`, `DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_2p_01_keyArt`, `DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_6p`, `DesertWasteland_BarrenFrontline_BarrenFrontline_Skirmish_6p_keyArt`, `DesertWasteland_BarrenFrontline_mp_2p_01_Domination`, `DesertWasteland_BarrenFrontline_mp_2p_01_Domination_keyArt`, `DesertWasteland_DeepDesert_mp_4P_01`, `DesertWasteland_DeepDesert_mp_4P_01_dropzone`, `DesertWasteland_DeepDesert_mp_4P_01_dropzone_keyArt`, `DesertWasteland_DeepDesert_mp_4P_01_keyArt`, `DesertWasteland_DeepDesert_mp_4p_01_dropzone`, `DesertWasteland_DesertIndustries_DesertIndustries_Skirmish_2P_AlongTheDam`, `DesertWasteland_DesertIndustries_DesertWasteland_CastleFight_2P_Skirmish`, `DesertWasteland_DesertIndustries_DesertWasteland_CastleFight_2P_Skirmish_keyArt`, `DesertWasteland_JungleEdge_mp_2p_01`, `DesertWasteland_JungleEdge_mp_2p_01_keyArt`, `DesertWasteland_JungleEdge_mp_2p_02`, `DesertWasteland_JungleEdge_mp_2p_02_keyArt`, `DesertWasteland_JungleEdge_mp_3p_01`, `DesertWasteland_JungleEdge_mp_3p_01_keyArt`, `DesertWasteland_NecronRuins_mp_4p_01`, `DesertWasteland_NecronRuins_mp_4p_01_keyArt`, `DesertWasteland_NoMansLand_mp_2p_01`, `DesertWasteland_NoMansLand_mp_2p_01_keyArt`, `DesertWasteland_NoMansLand_mp_3p_01`, `DesertWasteland_NoMansLand_mp_3p_01_keyArt`, `Highlands_PrismSite_PrismSite_LastStand_02`, `Highlands_PrismSite_mp_4p_01`, `Highlands_PrismSite_mp_4p_01_keyArt`, `Highlands_PrismSite_mp_6p_01`, `Highlands_PrismSite_mp_6p_01_domination`, `Highlands_PrismSite_mp_6p_01_domination_keyArt`, `Highlands_PrismSite_mp_6p_01_keyArt`, `Highlands_Scrapyard_mp_2p_02_dropzone`, `Highlands_Scrapyard_mp_2p_02_dropzone_keyArt`, `Highlands_SwampLands_KatzUndMaus_Skirmish_4P`, `Highlands_SwampLands_KatzUndMaus_Skirmish_4P_keyArt`, `Highlands_SwampLands_Skirmish_SwamplandSiege_2P`, `Highlands_SwampLands_Skirmish_SwamplandSiege_2P_keyArt`, `Highlands_SwampLands_mp_2p_01_domination`, `Highlands_SwampLands_mp_2p_01_domination_keyArt`, `HiveCity_HighStratum_mp_2p_01`, `HiveCity_HighStratum_mp_2p_01_keyArt`, `HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01`, `HiveCity_Manufactorum_HiveCity_01_Skirmish_6P_01_keyArt`, `HiveCity_Manufactorum_HiveCity_Skirmish_2P_01_reduced9`, `HiveCity_Manufactorum_HiveCity_Skirmish_2P_02_reduced10`, `HiveCity_Manufactorum_HiveCity_Skirmish_2P_02_reduced10_keyArt`, `HiveCity_Manufactorum_HiveCity_Skirmish_4P_01`, `HiveCity_Manufactorum_HiveCity_Skirmish_4P_01_keyArt`, `HiveCity_Manufactorum_HiveCity_Skirmish_4P_FFA_01`, `HiveCity_Manufactorum_mp_2P_02_dropzone`, `HiveCity_Manufactorum_mp_2P_02_dropzone_keyArt`, `HiveCity_Manufactorum_mp_2p_02_dropzone`, `HiveCity_Manufactorum_mp_4P_01_domination`, `HiveCity_Manufactorum_mp_4P_01_domination_keyArt`, `HiveCity_Manufactorum_mp_4p_01_domination`, `HiveCity_Slums_Skirmish_4P_01`, `HiveCity_Slums_Skirmish_4P_01_keyArt`, `HiveCity_Slums_mp_4p_01`, `HiveCity_Slums_mp_4p_01_dropzone`, `HiveCity_Slums_mp_4p_01_dropzone_keyArt`, `HiveCity_Slums_mp_4p_01_keyArt`, `Iceland_FrozenTombs_mp_2p_01`, `Iceland_FrozenTombs_mp_2p_01_keyArt`, `Iceland_FrozenTombs_mp_4p_01`, `Iceland_FrozenTombs_mp_4p_01_domination`, `Iceland_FrozenTombs_mp_4p_01_domination_keyArt`, `Iceland_FrozenTombs_mp_4p_01_keyArt`, `Iceland_NorthernFortress_mp_6p_01_dropzone`, `Iceland_NorthernFortress_mp_6p_01_dropzone_keyArt`, `Iceland_RuinedForest_mp_2p_01`, `Iceland_RuinedForest_mp_2p_01_keyArt`, `Iceland_RuinedForest_mp_4p_01`, `Iceland_RuinedForest_mp_4p_01_keyArt`, `Iceland_VolcanicCoast_mp_2p_01`, `Iceland_VolcanicCoast_mp_2p_01_keyArt`, `Iceland_VolcanicCoast_mp_3p_01`, `Iceland_VolcanicCoast_mp_3p_01_keyArt`, `TheLastStand_Battlefield_Benchmark`, `TheLastStand_TheLastStand_Capture_Sandbox`, `TheLastStand_master`

## 全派系建築、策略、技能與科技樹總覽

| Faction | Buildings | Stratagems | Abilities | Unit Upgrades | Research Tech | Weapons |
|---|---|---|---|---|---|---|
| **Space Marines** | 14 | 14 | 78 | 113 | 49 | 127 |
| **Orks** | 18 | 12 | 59 | 90 | 50 | 108 |
| **Necrons** | 19 | 11 | 58 | 75 | 27 | 48 |
| **Adeptus Mechanicus** | 14 | 10 | 36 | 90 | 56 | 76 |

<details class="spoil" markdown="1"><summary>展開查看全 4 派系建築、策略與科技樹內部鍵名（開發／進階參考）</summary>

### Space Marines
- **Buildings**: `droppod`, `hq`, `listeningpost`, `powergenerator`, `powernode`, `prodcution1`, `prodcution2`, `production1`, `production2`, `production3`, `redeployment`, `researchcenter`, `turretlarge`, `turretsmall`
- **Stratagems**: `attack_bombingrun`, `attack_orbitalbeam`, `buff_veterancy`, `chaplainuniq`, `chflibruniq`, `debuff_globalcombat`, `honors`, `orbital`, `phoboscptuniq`, `reinforce_eliminator`, `reinforce_outrider`, `reinforce_terminator`, `termcptuniq`, `util_globalreveal`
- **Research Tech (49)**: `advancedprod_damage_1`, `advancedprod_damage_2`, `advancedprod_damage_3`, `aoc_boost_1`, `basebuildings_health_1`, `basicinfantry_health_1`, `basicinfantry_health_2`, `basicinfantry_health_3`, `conquerspeed_1`, `conquerspeed_2`, `droppod_strength_1`, `droppod_weapons_1`, `fortifications_health_1`, `fortifications_health_2`, `gladiator_armor_1`, `gladiator_armor_2`, `listeningposts_health_1`, `listeningposts_health_2`, `listeningposts_health_3`, `longerforcedretreat_1`, `outrider_meleedamage_1`, `power_income_1`, `power_income_2`, `power_income_3`, `powerbooster_armor_1`, `production2_productionspeed_terminator`, `production3_xp_buff_1`, `productionspeed_prod1`, `redeployment_slots_1`, `repulsor`, `reserve_slots_1`, `reservespeed_1`, `reservespeed_skipmarker_1`, `resistance_meleedamage_1`, `runandgun_buff_1`, `skipupgrade_1`, `startingunits_armor_1`, `stealth_strength_1`, `tank_invulsave_1`, `test`, `vanguard_armor_1`, `vanguard_armor_2`, `vehicle_listeningpost_toughness_1`, `veterancy_common_1`, `veterancy_production2_1`, `walker_toughness_1`, `walkers_health_1`, `walkers_health_2`, `weaponbuff_flamethrowers_1`
- **Abilities (78)**: `asintercessor_rocketjump`, `asintercessorsgt_plasma_overcharge`, `asintercessorsgt_plasma_supercharge`, `chaplainuniq_attach_buff`, `chaplainuniq_attach_character`, `chaplainuniq_attackers_debuff`, `chaplainuniq_aura_aoc`, `chaplainuniq_boost_charge`, `chaplainuniq_boost_defense`, `chaplainuniq_boost_delaydeath`, `chaplainuniq_boost_melee`, `chaplainuniq_boost_offence`, `chaplainuniq_boost_offence_old`, `chaplainuniq_charge`, `chaplainuniq_lowhpbonus`, `chflibruniq_aoe_attack`, `chflibruniq_attach_buff`, `chflibruniq_attach_buff_boost`, `chflibruniq_attach_buff_defensive`, `chflibruniq_attach_character`, `chflibruniq_nullzone`, `chflibruniq_nullzone_old`, `chflibruniq_rapid`, `chflibruniq_shield`, `chflibruniq_smite`, `chflibruniq_smite_lightning`, `chflibruniq_smite_stun`, `dreadnought_fragstorm_attack`, `dreadnought_rocketlauncher_attack`, `dreadnoughtrdm_macroplasmainci_overcharge`, `general_grenade_throw`, `general_reinforcement_droppod`, `general_structure_selfrepair`, `general_structure_selfrepair_fast`, `general_unit_reinforcement`, `general_unit_reinforcement_slow`, `general_vehicle_reinforcement`, `gladiator_rocketlauncher_attack`, `infiltrat_cp_buff`, `infiltrator_restore_model`, `intercessorsgt_plasma_overcharge`, `intercessorsgt_plasma_supercharge`, `invictor_fragstorm_attack`, `lion_battlecry`, `lion_charge`, `phoboscptuniq_attach_buff`, `phoboscptuniq_attach_buff_stealth`, `phoboscptuniq_attach_character`, `phoboscptuniq_bomb_plant`, `phoboscptuniq_global_offense_cp_buff`, `phoboscptuniq_shot_debuff`, `phoboscptuniq_shot_plasma`, `phoboscptuniq_snipershot`, `phoboscptuniq_solo_sniper_buff`, `phoboscptuniq_vision`, `phoboscptuniq_vision_destealth`, `primarch_aggroreduction`, `primarch_c04m14_boost_allies`, `repulsorexec_fragstorm_attack`, `repulsorexec_plasmainci_overcharge`, `repulsorexec_rocketlauncher_attack`, `termcptuniq_active_defence`, `termcptuniq_aoc_hiddenactive`, `termcptuniq_aoc_onhit`, `termcptuniq_aoc_onhit_new`, `termcptuniq_attach_buff`, `termcptuniq_attach_buff_toughness`, `termcptuniq_attach_character`, `termcptuniq_battlecry`, `termcptuniq_boost_defense`, `termcptuniq_boost_offense`, `termcptuniq_cannon_attack`, `termcptuniq_cannon_attack_new`, `termcptuniq_cannon_attack_switch`, `termcptuniq_cannon_attack_switch_toggle`, `termcptuniq_emergencyreserve`, `termcptuniq_extended_toughness_buff`, `termcptuniq_offense_debuff`

### Orks
- **Buildings**: `banner`, `cover`, `gate`, `gorkanaut`, `healingpost`, `hq`, `listeningpost`, `mekgun`, `powergenerator`, `powernode`, `prodcution2`, `production1`, `production2`, `production3`, `scrapyard`, `squighut`, `squiqhut`, `workshop`
- **Stratagems**: `attack_bombsquig`, `attack_rokdrop`, `bbosssquiguniq`, `bbossuniq`, `bombsquigs`, `buff_bannerovercharge`, `buff_moredakka`, `gorgutz`, `reinforce_beastboy`, `reinforce_beastrider`, `rokdrop`, `unleash`
- **Research Tech (50)**: `abilitycooldown_explosives_1`, `basicboys_ap_1`, `basicboys_ap_2`, `basicboys_damage_1`, `basicboys_damage_2`, `basicinfantry_armor_1`, `basicinfantry_armor_2`, `beastsnaggas_ap_1`, `bombsquigs_toughness_1`, `boost_infantry_armor_1`, `boost_meleedamage_1`, `boost_waaagh_1`, `boost_xp_1`, `buildings_damage_1`, `buildings_damage_2`, `buildings_toughness_1`, `choppa_toughness_1`, `construction_gorkanaut_1`, `construction_price_reduced_1`, `deffvehicles_health_1`, `deffvehicles_health_2`, `freebasic_speed_1`, `gretchin_repair_1`, `gunwagon_health_1`, `listeningposts_damage_1`, `listeningposts_toughness_1`, `mekvehicles_armor_1`, `mekvehicles_armor_2`, `midboys_health_1`, `midboys_health_2`, `power_income_1`, `power_income_2`, `power_income_3`, `productionspeed_overall_1`, `productionspeed_prod1_all_1`, `selfheal_vehicle_1`, `shoota_strength_1`, `squigrider_conquerspeed_1`, `stratagem_cdr_1`, `turrets_damage_1`, `turrets_damage_2`, `unitcostreduction_1`, `unitcostreduction_2`, `unitcostreduction_3`, `unitcostreduction_freebasic_1`, `unitcostreduction_prod1_1`, `unitcostreduction_prod1_advanced_1`, `unitcostreduction_prod1_all_1`, `unitcostreduction_prod2_1`, `veterancy_basicboys_1`
- **Abilities (59)**: `banner_overcharge_buff`, `bbosssquiguniq_attach_buff_default`, `bbosssquiguniq_attach_buff_hpregen`, `bbosssquiguniq_attach_character`, `bbosssquiguniq_battlecry`, `bbosssquiguniq_damagereduction`, `bbosssquiguniq_generatewaaagh`, `bbosssquiguniq_rage_buff`, `bbosssquiguniq_spawn_bombsquig`, `bbosssquiguniq_squigbite`, `bbosssquiguniq_squigcharge`, `bbossuniq_aoe_melee_attack`, `bbossuniq_attach_buff`, `bbossuniq_attach_character`, `bbossuniq_battlecry`, `bbossuniq_bombsquig_spawn`, `bbossuniq_combat_specialist`, `bbossuniq_global_offense_buff`, `bbossuniq_heavy_melee_attack`, `bbossuniq_meleeaoe_attack`, `bbossuniq_waaaghcry`, `bbossuniq_weapon_knockback`, `bombsquig_selfdestruct`, `deffdread_regenerate_hp_tls`, `general_grenade_throw`, `general_regenerate_hp`, `general_reinforcement_area_large`, `general_reinforcement_area_small`, `general_structure_selfrepair`, `general_unit_reinforcement`, `general_unit_reinforcement_slow`, `gorkanaut_charge`, `gorkanaut_fire_rate_buff`, `gretchin_repair`, `healingpost_reinforcement`, `mekboy_repair`, `res_selfrepair_vehicle`, `squighogboy_stikka_throw`, `squighut_bombsquig_attack`, `stormboy_rocketjump`, `warbossuniq_accuracy_buff`, `warbossuniq_attach_buff`, `warbossuniq_attach_character`, `warbossuniq_attach_hpregen_allied_tls`, `warbossuniq_bomb_teleport`, `warbossuniq_bombthrow_attack`, `warbossuniq_bulletstorm_attack`, `warbossuniq_bulletstorm_attack_new`, `warbossuniq_deflectdamage_buff`, `warbossuniq_grenades_throw`, `warbossuniq_meleeaoe_attack`, `warbossuniq_retreat_damage_buff`, `warbossuniq_toughness_buff`, `wurrboybase_smite`, `wurrboybase_spawn_jaw`, `wurrboyjaw_charge`, `wurrboyuniq_attach_character`, `wurrboyuniq_smite`, `wurrboyuniq_spawn_jaw`

### Necrons
- **Buildings**: `buoy`, `hq`, `listeningpost`, `powergenerator`, `powernode`, `prodcution1`, `prodcution2`, `prodcution3`, `production1`, `production2`, `production3`, `research`, `restoration`, `solarsyphon`, `turretlarge`, `turretsmall`, `voiddragon`, `voiddragoncampaign`, `voiddragonmax`
- **Stratagems**: `attack_gravity`, `buff_activematrix`, `buff_efficiency`, `buff_meleerage`, `chronomancuniq`, `debuff_solar`, `gravity`, `reinforce_lychguard`, `skorpekhlduniq`, `tunnel`, `util_translocation`
- **Research Tech (27)**: `aoe_resistance`, `awakening_1`, `awakening_2`, `awakening_3`, `canoptek_toughness`, `destroyer_cp`, `hq_listeningpost_damage_1`, `hq_reserve_1`, `hq_strategicbonuses_1`, `hq_warrior_buff`, `hq_warriors_1`, `powermatrix_heal`, `powermatrix_range`, `production2_repair_1`, `production2_tombpylon_toughness_1`, `production3_destroyer_aoe_1`, `production3_destroyer_strength_1`, `productionspeed_canoptek`, `productionspeed_destroyer`, `productiontime_1`, `productiontime_2`, `productiontime_3`, `restoration_bonus`, `restoration_veterancy`, `selfrepair_basebuilding`, `selfrepair_destroyermelee`, `selfrepair_vehicle`
- **Abilities (58)**: `chronomancuniq_attach_buff`, `chronomancuniq_attach_character`, `chronomancuniq_boost_cp`, `chronomancuniq_emergencyholo`, `chronomancuniq_gateway`, `chronomancuniq_invaderbonus`, `chronomancuniq_lightning`, `chronomancuniq_restorationbuff`, `chronomancuniq_spawn_canoptek`, `chronomancuniq_timefreeze_bubble`, `chronomancuniq_timefreeze_single`, `chronomancuniq_timefreeze_single_old`, `deathmark_teleportjump`, `general_hero_reinforcement`, `general_hero_reinforcement_lord`, `general_structure_selfrepair`, `general_unit_reinforcement`, `general_unit_reinforcement_fast`, `general_unit_reinforcement_slow`, `general_vehicle_reinforcement`, `general_vehicle_reinforcement_slow`, `monolith_particlewhip`, `monolith_stand_still`, `monolith_teleportjump`, `res_selfrepair_destroyermelee`, `res_selfrepair_vehicle`, `skorpekhlduniq_attach_buff`, `skorpekhlduniq_attach_character`, `skorpekhlduniq_attacker_debuff`, `skorpekhlduniq_auradot`, `skorpekhlduniq_auradot_burst`, `skorpekhlduniq_emergencytp`, `skorpekhlduniq_explosivecharge`, `skorpekhlduniq_madness`, `skorpekhlduniq_regenerate_hp`, `skorpekhlduniq_retreat`, `skorpekhlduniq_spawn_skorpekh`, `skorpekhlduniq_stunattack`, `spyder_buoy_construction`, `spyder_spawn_scarab`, `tls_vehicle_reinforcement`, `tristalker_weapon_mode_toggle`, `turretsmall_teleport`, `voiddragon_aggroreduction`, `voiddragon_matterabsorption_active`, `voiddragon_matterabsorption_passive`, `voiddragon_reserve`, `voiddragon_spear`, `voiddragoncampaign_spear_throw`, `voiddragonmax_matterabsorption_active`, `voiddragonmax_matterabsorption_passive`, `voiddragonmax_reinforcement`, `voiddragonmax_reserve`, `voiddragonmax_spear_throw`, `voiddragonmax_spear_throw_staged`, `voiddragonmax_weakened`, `voiddragonmax_weakened_passive`, `wraith_teleportjump`

### Adeptus Mechanicus
- **Buildings**: `dropkeep`, `hq`, `katadelivery`, `listeningpost`, `powergenerator`, `powernode`, `production1`, `production2`, `production3`, `production4`, `pylon`, `shieldlarge`, `shieldsmall`, `turretsmall`
- **Stratagems**: `attack_radbombard`, `buff_electricity`, `buff_shroud`, `knight_castellan`, `rad`, `reinforce_dunecrawler`, `reinforce_fortification`, `shroud`, `skimarshaluniq`, `tchnoarchuniq`
- **Research Tech (56)**: `armorpenetration`, `conquerspeed`, `constructionspeed`, `datasmith_free_1`, `datasmith_free_2`, `datasmith_free_3`, `fortification_price_reduction`, `garrisoned_buff`, `hq_damage_cult`, `hq_damage_skitarii`, `hq_shields`, `hq_visionrange`, `ironstrider_kastelan_unlock`, `listeningpost`, `listeningpost_upgrade1`, `listeningpost_upgrade2`, `melee_power`, `moremodels_electropriest_upgrade2`, `moremodels_kastelan_upgrade1`, `moremodels_kastelan_upgrade2`, `moremodels_sicarian_upgrade1`, `moremodels_sicarian_upgrade2`, `noonetwork_bonus`, `noovision_accuracy`, `noovision_range`, `production1_armor`, `production1_infantry_health`, `production1_ironstrider_buff`, `production1_moremodels_upgrade1`, `production1_moremodels_upgrade2`, `production1_moreunits`, `production1_productionspeed_1`, `production1_sicarian_buff`, `production2_armorpenetration`, `production2_electropriest_buff`, `production2_kataphron_buff`, `production2_moremodels_upgrade1`, `production2_moremodels_upgrade2`, `production3_armor`, `production3_networkbonus`, `production4`, `productionspeed`, `productionspeed_kataphron_1`, `pylon_buff`, `pylon_range`, `pylon_toughness`, `selfrepair_basebuilding`, `selfrepair_shield`, `selfrepair_vehicle`, `shieldlarge`, `shieldsmall`, `tank_damage`, `tbd`, `turretsmall`, `upkeep_decrease`, `veterancy_production2`
- **Abilities (36)**: `datasmith_attach_character`, `datasmith_protocol_switch`, `datasmith_repair`, `general_hero_reinforcement`, `general_structure_selfrepair`, `general_unit_reinforcement`, `general_unit_reinforcement_slow`, `kastelan_melee_debuff`, `kastelan_protocol_aegis`, `kastelan_protocol_protector`, `knightcastellan_plasmadecimator_supercharged_attack`, `knightcastellan_shieldbreakermissile`, `res_selfrepair_basebuilding`, `res_selfrepair_vehicle`, `shieldlarge_shielding_area`, `shieldsmall_selfrepair`, `sicarian_reduce_incoming_meleedmg`, `skimarshaluniq_attach_buff`, `skimarshaluniq_attach_buff_ap`, `skimarshaluniq_attach_buff_xp`, `skimarshaluniq_attach_character`, `skimarshaluniq_aurabuff`, `skimarshaluniq_hero_reinforcement`, `skimarshaluniq_modelincrease`, `skimarshaluniq_statboost`, `skimarshaluniq_statboost_addcharges`, `skorpius_disruptormissile_attack`, `tchnoarchuniq_attach_buff`, `tchnoarchuniq_attach_character`, `tchnoarchuniq_electricity`, `tchnoarchuniq_infoslaveskull`, `tchnoarchuniq_overload`, `tchnoarchuniq_repairarm`, `tchnoarchuniq_selfrepair`, `tchnoarchuniq_servoclaw`, `tchpriestuniq_attach_character`

</details>

## 遠征模式戰略卡與額外遊戲內徽章挑戰

- **Crusade Mode Stratagems (27, 2027 Free Update)**: `ancient_gates`, `annihilation`, `assimilation`, `campaign_honors`, `covert_advance`, `death_march`, `decisive_action`, `defense_priorities`, `effective_acquisition`, `fleet_march`, `fortification_complex`, `give_resource`, `grinding_halt`, `heroic_resilience`, `infamous_victory`, `internal_turmoil`, `logistics_disturbance`, `ominous_presence`, `pincer_tactics`, `renewed_esteem`, `repair_and_recuperance`, `spaceport`, `strategic_feint`, `superior_planning`, `supply_raid`, `tactically_valuable`, `weaken_defenses`
- **Additional In-Game Badge / Trial Challenges (37)**: `achieve_adm_tchnoarchuniq_infoslaveskull`, `achieve_adm_trial_c02m01`, `achieve_adm_trial_c02m02`, `achieve_adm_trial_c02m05`, `achieve_adm_trial_c02m16`, `achieve_adm_trial_relay`, `achieve_com_count_power`, `achieve_com_count_requisition`, `achieve_com_skmp_win`, `achieve_com_trial_default`, `achieve_nec_count_c03m08`, `achieve_nec_feat_skorpekh_madness`, `achieve_nec_restoration_building`, `achieve_nec_restore_unit`, `achieve_nec_trial_c03m02`, `achieve_nec_trial_kill_turret`, `achieve_ork_count_c01m03`, `achieve_ork_shoota_choppa_or_beastboy_20_models`, `achieve_ork_trial_c01m02`, `achieve_ork_trial_c01m09`, `achieve_ork_trial_c01m14`, `achieve_ork_trial_waaagh_often`, `achieve_skmp_count_victory`, `achieve_skmp_trial_outnumbered`, `achieve_skmp_trial_power`, `achieve_spm_count_c04m05`, `achieve_spm_count_phoboscptuniq_snipershot_models_killed`, `achieve_spm_feat_droppod_kill`, `achieve_spm_trial_c04m06`, `achieve_spm_trial_c04m07`, `achieve_spm_trial_c04m09`, `achieve_spm_trial_turretLarge`, `achieve_tls_count_multiplier`, `achieve_tls_count_noDeath`, `achieve_tls_finish`, `achieve_tls_trial_allPoints`, `achieve_tls_trial_powerMatrix`
