"""Figures for log storage, retention, and visualization."""
from blue_team_day01_diagrams import drawing


def build_storage_viz(assets):
    diagrams = {'day03-43-retention-boundary': ['같은 나이의 다른 저장 범위',
                                     [['발생: 11월 27일 12:00', '기준: 12월 4일 12:00'],
                                      ['정확히 7일 경과', '7일 미만 범위를 벗어남'],
                                      ['fw · 아카이브', '별도 보관 여부 조회'],
                                      ['ids · 일반 조회', '현재 조회 권한 확인']],
                                     ['↓ 기준에서 나이를 계산', '↓ 방화벽 정책을 대조', '↓ 탐지 센서 정책을 대조'],
                                     '단위: UTC 시각과 경과 일\n두 아래 칸은 다른 원천'],
     'day03-43-retention-flow': ['로그 저장과 수명주기',
                                 [['원천 기록과 수집', '자료 유형별 원 시각 보존'],
                                  ['저장과 조회 준비', '색인·권한·활성 구간'],
                                  ['조회 계층 전환', '즉시 검색·별도 보관'],
                                  ['만료 또는 보전 검토', '정책과 실제 상태 확인']],
                                 ['↓ 원시 자료의 범위를 확인', '↓ 자료별 기준 시각 확인', '↓ 복원 가능성과 예외 확인'],
                                 '단위: 가상 로그 1건\n화살표는 관리 흐름'],
     'day03-43-retention-investigate': ['검색 공백의 범위 확인',
                                        [['조회에서 0건', '질의·시간·권한을 확인'],
                                         ['색인과 보존 단계', '활성 조회 또는 아카이브'],
                                         ['수집과 원천을 확인', '채널·필터·보존 구간'],
                                         ['독립 관측을 보완', '단말·서버·경계·리졸버']],
                                        ['↓ 어느 범위를 읽었는지', '↓ 어느 단계까지 있었는지', '↓ 확인한 내용만 보고'],
                                        '단위: 가상 조사 범위 1건\n화살표는 원천 확인 순서'],
     'day03-44-viz-enrichment': ['같은 주소, 다른 유효 기간',
                                 [['192.0.2.44의 두 관측', '03:04:59와 03:05:00'],
                                  ['장비 A · 03:05 전까지', '종료 시각은 구간 밖'],
                                  ['장비 B · 03:05부터', '시작 시각은 구간 안'],
                                  ['장부에 없는 관측', '보강 누락으로 남김']],
                                 ['↓ 사건 시각으로 비교', '↓ 정확히 경계면 B', '↓ 별도 장부로 확인'],
                                 '단위: UTC 시각과 자산 범위\n시작 포함·종료 제외'],
     'day03-44-viz-flow': ['보강·집계와 원천 대조',
                           [['원천 기록과 사건 시각', '원천 ID·이벤트 ID'],
                            ['중복·범주를 확인', '고유 인증만 집계'],
                            ['사건 시각의 자산 보강', '유효 구간·누락·겹침'],
                            ['차트와 원시 값 대조', '버킷·분모·근거를 비교']],
                           ['↓ 동일 ID와 내용 점검', '↓ 사건 시각에서 장부 확인', '↓ 막대에서 원시 행을 조사'],
                           '단위: 가상 인증 기록\n화살표는 실습 순서']}

    palette = {
        "#0e1927": "#251e34",
        "#152d3a": "#36294a",
        "#426c7c": "#9277b2",
        "#78e3c5": "#dff673",
        "#deeee9": "#f9f4ff",
        "#a8c9d5": "#e3d7f1",
    }
    for key, (title, nodes, labels, legend) in diagrams.items():
        boxes = [(40, 60 + index * 125, 320, 68, lines) for index, lines in enumerate(nodes)]
        arrows = [
            (f"70,{128 + index * 125} 70,{185 + index * 125}", label, 245, 160 + index * 125)
            for index, label in enumerate(labels)
        ]
        svg = drawing(title, boxes, arrows, legend, 565)
        for before, after in palette.items():
            svg = svg.replace(before, after)
        (assets / f"{key}.svg").write_text(svg, encoding="utf-8")

    (assets / "day03-44-viz-chart.svg").write_text(authentication_chart(), encoding="utf-8")


def authentication_chart():
    baseline = 363
    scale = 99
    grid = []
    for tick in range(3):
        y = baseline - tick * scale
        grid.append(f'<path d="M42 {y}H379" stroke="#61536c" stroke-width="1"/>')
        grid.append(f'<text x="32" y="{y + 5}" text-anchor="end">{tick}</text>')
    bars = []
    sample = [("03:00", (2, 1, 0)), ("03:05", (1, 2, 1)), ("03:10", (1, 0, 0))]
    colors = ("#d6f48c", "#ffa7bc", "#c9baff")
    for index, (label, counts) in enumerate(sample):
        start = 63 + index * 110
        bars.append(f'<g data-bucket="{label}" data-counts="{",".join(map(str,counts))}">')
        for pos, (number, color) in enumerate(zip(counts, colors)):
            x = start + 27 * pos
            y = baseline - number * scale
            if number:
                bars.append(f'<rect x="{x}" y="{y}" width="22" height="{number * scale}" fill="{color}" rx="3"/>')
            bars.append(f'<text x="{x + 11}" y="{y - 7}" text-anchor="middle">{number}</text>')
        bars.append(f'<text x="{start + 38}" y="394" text-anchor="middle">{label}</text></g>')
    marks = "".join(grid + bars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="565" viewBox="0 0 400 565" role="img" aria-labelledby="title desc">
<title id="title">5분 단위 가상 인증 관측</title>
<desc id="desc">03:00은 성공 2, 실패 1, 미확인 0. 03:05는 1, 2, 1. 03:10은 1, 0, 0.</desc>
<rect x="2" y="2" width="396" height="561" rx="18" fill="#221c30" stroke="#6d597e"/>
<g font-family="Malgun Gothic, sans-serif" font-size="16" fill="#f3edf8">
<text x="200" y="45" font-weight="bold" font-size="20" text-anchor="middle">5분 단위 가상 인증 관측</text>
<text x="42" y="112">고유 관측 건수 ↑</text>
{marks}
<text x="200" y="426" text-anchor="middle">UTC 버킷 시작 →</text>
<rect x="70" y="466" width="14" height="14" rx="2" fill="{colors[0]}"/>
<text x="91" y="479">성공</text>
<rect x="164" y="466" width="14" height="14" rx="2" fill="{colors[1]}"/>
<text x="185" y="479">실패</text>
<rect x="250" y="466" width="14" height="14" rx="2" fill="{colors[2]}"/>
<text x="271" y="479">미확인</text>
<text x="200" y="528" text-anchor="middle">각 구간은 시작 포함 · 종료 제외</text>
</g></svg>"""
