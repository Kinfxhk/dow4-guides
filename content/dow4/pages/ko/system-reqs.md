---
locale: ko
slug: system-reqs
title: 시스템 요구 사항
updated: 2026-12-18
---

# 시스템 요구 사항

> 라벨: **공식**／**제3자**／**미확인**. 정의는 [자료 라벨](badge-legend.md). 고지는 [비공식 팬 가이드 고지](disclaimer.md).

**【공식】** Steam은 Windows만 표시합니다. Mac／Linux 공식 지원은 없습니다. NVIDIA GeForce NOW에도 올라갑니다.

## Steam에 적힌 요구 사항

권장 칸이 비어 있으면, Steam이 별도 숫자를 적지 않은 항목입니다.

| 항목 | 최소 | 권장 |
|---|---|---|
| 시스템 | 64비트 OS | |
| 운영체제 | Windows 11 | Windows 11 |
| CPU | Intel Core i5-10600K 또는 AMD Ryzen 5 2600X | Intel Core i7-12700 또는 AMD Ryzen 5 7600X |
| RAM | 16 GB | 32 GB |
| GPU | Nvidia GeForce GTX 1660, AMD RadeonRX 5700 | Nvidia GeForce RTX 3060 Ti, AMD Radeon RX 9060 8GB |
| 저장 공간 | 125 GB | 125 GB |

출처: https://store.steampowered.com/app/2272360/Warhammer_40000_Dawn_of_War_IV/

## 공식 보완

Deep Silver 「Prepare Your Systems」:

- 게임은 Windows 10에서도 **실행될 수 있습니다**. Microsoft가 Win10 공식 지원을 종료했기 때문에, 공개 요구 사항은 Windows 11입니다. Win10과 Linux는 **모두 공식 지원이 아니며**, 이후 업데이트가 계속 호환된다고 보장하지 않습니다. Closed Beta가 돌아갔다고 그 이후의 호환을 약속하지는 않습니다.
- 125 GB는 업데이트와 DLC 여유를 둔 수치입니다. 당시 설치는 약 100 GB, 그중 컷신 약 25 GB입니다.
- 16 GB는 여전히 최소입니다. 32 GB는 더 부드러운 실행과 백그라운드 프로그램용 권장입니다. 24 GB로도 실행할 수 있으나, 다른 프로그램이 메모리를 얼마나 쓰는지에 달립니다.

출처: https://www.deepsilver.com/games/dawn-of-war-iv/news/prepare-your-systems-for-warhammer-40-000-dawn-of-war-iv

## Day 1 Patch: 32:9

**【공식】** Day 1 Patch는 32:9 울트라와이드 모니터 실험적 지원을 추가했습니다. experimental이라고 적혀 있으며, 완성된 해상도 지원은 아닙니다.

출처: https://store.steampowered.com/news/app/2272360/view/1851095567573026
https://www.deepsilver.com/games/dawn-of-war-iv/news/day-1-patch

## 커뮤니티 실행 오류 제보 (제3자／미확인)

**【제3자／미확인】** Steam 토론장에서 Smart App Control이 활성화된 Windows 11 환경에서 『Dawn of War IV』를 실행할 때 Steam 오류 `0x11C7`(이벤트 뷰어 Code Integrity Event ID 3077/3089의 `DawnOfWar4.exe` 차단 기록)가 발생한다는 다수 제보가 올라왔다. 아직 공식 알려진 문제 목록에는 미등재 상태다.

출처: https://steamcommunity.com/app/2272360/discussions/0/573808248245775141/

**【제3자／미확인】** GTX 1080 Ti 또는 10 시리즈 그래픽 카드를 쓰는 여러 플레이어가 Necrons 유닛이나 효과가 나올 때 게임이 멈추고 소리가 걸리다가 응답 없음 또는 바탕화면으로 튕긴다고 적었다. Archangel은 버전 1.0.4(2026_11_delivery_day1)에서 평소 60프레임을 유지하고 스크립트 Necron 이벤트에서만 튕기며, Player.log 끝에 `d3d11: failed to create buffer`(`0x887A0005`)가 반복된다고 했다. 그래픽을 낮추고 파일을 검증하고 Smart App Control을 꺼도 소용없었고, Hardûn도 같다고 답했다. 다른 토론에서 Commander(GTX 1080 Ti)는 Necrons 상대의 4에서 5웨이브 근처에서만 튕긴다고 했고, Titan of helldriver issues는 AdMech 전은 끝까지 진행됐지만 Necrons, Last Stand의 Necron 웨이브, Chronomancer에서는 튕겼으며 오크 캠페인 약 60%에서는 없었다고 했다. TMiR은 10 시리즈 카드에서 10번 중 8번, 기술 완료 후 약 5초 안에 튕겼다고 했다. 댓글의 Seren은 DXVK 2.4.1의 `d3d11.dll`과 `dxgi.dll`을 게임 폴더에 넣으니 자신의 Necron 멈춤은 사라졌다고 썼고, Commander는 그 답글을 해결책으로 표시했지만 그 방법인지 V-Sync를 끈 것인지 모르겠다고 했다. 공식 최소 GPU는 GTX 1660이며 10 시리즈는 공개된 최소 사양에 없다. PLAION 플레이어 지원의 Hotfix Update 1.0.6은 Necrons와 함께 또는 맞붙어 싸울 때 날 수 있는 크래시를 고쳤다고 적지만, 그래픽 카드 모델명도 10 시리즈도 적지 않았다. 이 사이트는 실기 확인을 하지 않았고, 그 글을 10 시리즈 수정으로 다루지 않으며, 제3자 DLL도 공식 수정으로 다루지 않는다. 2026-12-12, 같은 글의 nattie는 자신의 PC가 GTX 1060 3GB, Intel Core i5-14600KF, 메모리 32GB이고, 클라이언트 문자열이 1.0.7+7087.119646.2026-12-10T12-45-40(2026_12_delivery_patch1), DX11이라고 적었다. nattie는 Hotfix 1.0.6과 Patch 1 뒤에도 Necron 유닛이나 효과가 나오면 멈추고 바탕 화면으로 크래시되며, 처음 본 것은 1.0.5라고 했다. 동시에 Windows는 NVIDIA 드라이버 재설정(nvlddmkm event 153)을 기록하고, Player.log는 Necron_Scarabs_Random과 Disintegration_Unit_Base를 생성한 뒤 같은 `d3d11: failed to create buffer`(`0x887A0005`)로 끝난다고 했다. nattie는 14번의 크래시가 모두 Necron 캠페인이라고 했다. 같은 날 djentleman은 GTX 1060 6GB, i7-8700K, 메모리 32GB에서 Necron 유닛이 있는 캠페인 임무가 크래시된다고 적었지만, 이 버전 문자열을 다시 적지는 않았다. 이 1.0.7은 플레이어 자신이 적은 것이다. 공식 Patch 1에는 버전 번호가 없고, 10 시리즈나 이 오류 코드도 없다. 1.0.7을 공식 버전 이름으로 쓰지 않으며, 글 안의 DLL 복사 절차도 해결책으로 쓰지 않는다.

출처: https://steamcommunity.com/app/2272360/discussions/0/573808248245972084/
https://steamcommunity.com/app/2272360/discussions/0/573808248245855766/
https://playersupport.plaion.com/en/support/solutions/articles/10000027194-hotfix-update-1-0-6

**【제3자／미확인】** 2026-12-10, Steam 플레이어 H.R.A.W.는 자신의 PC가 GTX 1070, Intel Core i5-6500, 메모리 16GB라고 했다. Necrons가 없는 경기, 예를 들어 Space Marines 대 Orks는 안정적으로 끝까지 진행된다. 캠페인, Skirmish, 멀티에서는 Necrons가 맵에 나오면 멈추거나 크래시가 난다. 작성자는 트리거를 자신이 적은 Canoptek-Fertigung, Animationsgalerie, Konvergenz der Herrschaft, Energie-Tegel, 그리고 Kanoptech-Spinne, Nekromant, Necron-Krieger, Skarabäen으로 좁혔고, 이것들을 피하면 경기가 더 오래 가거나 크래시 없이 끝난다고 했다. Hotfix 1.0.5와 12월 8일 Steam 업데이트 모두 완전히 멈추지 못했다고 했다. 해상도를 최저로 내리고 창 모드로 바꿔도 그 트리거에서는 튕겼다. 댓글의 KodeMonkey는 CPU와 그래픽 카드가 공개된 최소 사양(GTX 1660) 아래라는 점만 지적했다. 작성자는 이후 다른 진영 3v3는 끝까지 할 수 있지만, Necrons 대 Space Marines의 간단한 1v1은 몇 분 안에 튕길 수 있고, 기지에 있고 대규모 전투가 시작되기 전에도 튕긴다고 답했다. 이 사이트는 실기 확인을 하지 않았다. 그 건물이나 유닛을 피하는 절차를 해결책으로 쓰지 않으며, 1.0.6도 10 시리즈 수정으로 표시하지 않는다.

출처: https://steamcommunity.com/app/2272360/discussions/0/574934781721168548/

## Patch 2（2026-12-18）

**【공식】** Steam 커뮤니티 공지가 2026-12-18 00:14:27（홍콩 시간）에 Patch 2를 올렸다. 제목에 버전 번호는 없다. Deep Silver 미국 영어 뉴스 1페이지에 Patch 2가 있다. 카드 날짜는 12/17/2026이고 시각은 없다. 문서 제목은 Dawn of War IV (US) - Patch 2다. 본문에 버전 번호는 없다. 이 사이트는 실기 확인을 하지 않았다. 안정성 문장은 하나다. 일부 그래픽 카드에서 크래시를 일으킬 수 있던 Necron 순간이동 셰이더를 고쳤다. 카드 모델명도 오류 코드도 없고, d3d11: failed to create buffer 나 0x887A0005 도 적지 않았다. 위의 10 시리즈와 GTX 1060 제보는 수정됐다고 표시하지 않는다.

출처: https://store.steampowered.com/news/app/2272360/view/1852363463730472
https://www.deepsilver.com/games/dawn-of-war-iv/news/patch-2
