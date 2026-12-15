from html import escape

SOURCES = (
    "https://store.steampowered.com/news/app/2272360/view/1851729137115266",
    "https://www.deepsilver.com/games/dawn-of-war-iv/news/battlefield-report-1v1-multiplayer-space-marines-vs-orks",
    "https://www.deepsilver.com/games/dawn-of-war-iv/news/battlefield-report-1v1-multiplayer-necrons-vs-adeptus-mechanicus",
)
TEXT = {
    'zh-Hant': ('對局決策：繼續推進，還是轉線？','官方紀錄','編輯戰術建議 · 只適用於 Patch 1，並非勝率排名',
        'Chapter Keep 與 Mega Bossbunka 的最大生命值提高。',
        '重看首次攻入基地的一刻。若對方援軍已接戰、己方後續部隊仍在路上，先撤出殘血小隊，轉搶外圍資源點。若援軍被截斷，再集中拆主堡。別用改版前的拆家時間估算。',
        '官方對局強調機械修會擅長固守，太空死靈能持續施壓。Patch 1 提高 Sicarian Ruststalkers 的徵用點與電力成本，降低穿甲及對載具、建築的傷害。',
        '死靈方：若正面已築防，先試探第二條路，迫對手分兵後再決定主攻方向。修會方：看清突入的是步兵還是載具，別把第二隊 Ruststalkers 當成反載具保險。'),
    'zh-Hans': ('对局决策：继续推进，还是转线？','官方记录','编辑战术建议 · 仅适用于 Patch 1，并非胜率排名',
        'Chapter Keep 和 Mega Bossbunka 的最大生命值提高。',
        '回看首次攻入基地的时刻。如果敌方援军已经接战、己方后续部队还在路上，先撤出残血小队，转抢外围资源点。若援军被截断，再集中拆主堡。别用改版前的拆家时间估算。',
        '官方对局强调机械教擅长固守，太空死灵能持续施压。Patch 1 提高了 Sicarian Ruststalkers 的征用点和电力成本，降低穿甲及对载具、建筑的伤害。',
        '死灵方：若正面已筑防，先试探第二条路，迫使对方分兵后再选择主攻方向。机械教方：先辨认突入的是步兵还是载具，别把第二队 Ruststalkers 当成反载具保险。'),
    'en': ('Commit or rotate?','Official record','Editorial tactics for Patch 1, not a win-rate ranking',
        'Chapter Keep and Mega Bossbunka gained maximum HP.',
        'Pause the replay at first HQ contact. If enemy reinforcements have arrived and yours are still travelling, pull damaged squads back and contest an outside resource point. If you can cut off reinforcements, focus the HQ. Do not use pre-patch demolition timings.',
        'The official match contrasts fortified Mechanicus territory with sustained Necron pressure. Patch 1 raised Requisition and Power costs for Sicarian Ruststalkers and reduced armour penetration and damage against vehicles and structures.',
        'Necrons: probe a second approach to draw defenders away before committing. Mechanicus: identify infantry versus vehicles before buying another squad. A second Ruststalker squad is not insurance against vehicles.'),
    'ja': ('攻め切るか、転進するか','公式記録','編集部の戦術案 · パッチ1対象。勝率順ではありません',
        'Chapter Keep と Mega Bossbunka の最大HPが上昇。',
        'リプレイで初めて敵本部に到達した場面を確認。敵の増援が先に着いたら、損耗した部隊を戻し、外側の資源地点へ転進する。増援を遮断できたら本部に集中しよう。旧版の破壊時間を当てにしない。',
        '公式対戦では機械局の防衛力とネクロンの継続的な圧力が対照的。パッチ1で Sicarian Ruststalkers の徴発・電力コストが上昇し、装甲貫通力と対車両・建造物ダメージが低下。',
        'ネクロン側は別ルートを探り、防衛隊が分散してから主攻を決める。機械局側は歩兵か車両かを見極めよう。対車両の保険として Ruststalkers を増産しない。'),
    'ko': ('공격을 계속할까, 다른 길로 돌까?','공식 기록','패치 1 기준 편집자 전술 제안 · 승률 순위 아님',
        'Chapter Keep과 Mega Bossbunka의 최대 체력이 증가했다.',
        '리플레이에서 적 본부에 처음 도착한 순간을 확인하자. 적 증원이 먼저 도착했다면 피해를 입은 분대를 빼고 외곽 자원 거점으로 전환한다. 증원을 차단했다면 본부에 집중한다. 이전 패치의 파괴 시간을 기준으로 삼지 말자.',
        '공식 경기에서는 기계교의 방어와 네크론의 지속적인 압박이 대비된다. 패치 1에서 Sicarian Ruststalkers의 징발 및 전력 비용이 늘고 장갑 관통력과 차량 및 건물 상대 피해가 감소했다.',
        '네크론은 두 번째 경로를 탐색해 수비 병력이 분산된 뒤 주공 방향을 정한다. 기계교는 적이 보병인지 차량인지 먼저 확인한다. 차량 대응용으로 Ruststalkers를 추가 생산하지 말자.'),
}


def fieldnotes(locale):
    title, fact, tip, first, a, second, b = map(escape, TEXT[locale])
    html = f'<section id="pvp-decisions"><h2>{title}</h2>'
    for i, (match, record, advice) in enumerate((
        ('Space Marines × Orks', first, a),
        ('Necrons × Adeptus Mechanicus', second, b),
    ), 1):
        html += (f'<details class="spoiler-gate"><summary>{match}</summary>'
                 f'<p><strong>{fact}</strong> · {record}</p><p><strong>{tip}</strong></p><p>{advice}</p>'
                 f'<p><a href="{SOURCES[i]}">Deep Silver · 1v1</a> / '
                 f'<a href="{SOURCES[0]}">Steam · Patch 1</a></p></details>')
    return html + '</section>'
