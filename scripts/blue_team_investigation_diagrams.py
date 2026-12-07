"""Original mobile figures for the investigation questions and sources lessons."""
from blue_team_day01_diagrams import drawing


def process(title, nodes, transitions, unit):
    boxes = [(40, 60 + i * 125, 320, 68, lines) for i, lines in enumerate(nodes)]
    arrows = [
        (f"70,{128 + i * 125} 70,{185 + i * 125}", label, 240, 161 + i * 125)
        for i, label in enumerate(transitions)
    ]
    return drawing(title, boxes, arrows, f"단위: {unit}\n화살표는 확인 순서", 565)


def network_observation():
    return drawing("웹 통신과 기록이 남는 곳",
                   [(27, 66, 150, 66, ["단말", "브라우저 · EDR"]),
                    (224, 66, 150, 66, ["리졸버", "질의 · 응답"]),
                    (27, 182, 150, 66, ["웹 프록시", "중계 전후 요청"]),
                    (27, 298, 150, 66, ["경계", "방화벽 · 흐름"]),
                    (27, 414, 150, 66, ["대상 서버", "업무 결과"])],
                   [("177,99 223,99", "", 0, 0),
                    ("102,132 102,182", "↓ 단말에서 프록시", 228, 161),
                    ("102,248 102,298", "↓ 프록시에서 경계", 228, 277),
                    ("102,364 102,414", "↓ 경계에서 서버", 228, 393)],
                   "단위: 가상 웹 요청 한 건\n가로: 이름 질의 · 세로: 요청 방향", 545)


def email_evidence():
    return drawing("한 메시지에서 본 두 경로",
                   [(120, 65, 160, 66, ["메일 배달", "D1 · m-42"]),
                    (20, 211, 166, 66, ["보안 검사 요청", "S1 · 검사 서버"]),
                    (214, 211, 166, 66, ["사용자 동작", "U1 · 정책 허용"]),
                    (214, 350, 166, 66, ["단말 브라우저", "B1 · 요청 기록"])],
                   [("160,131 103,209", "자동 경로", 78, 170),
                    ("240,131 297,209", "사람 경로", 320, 170),
                    ("297,277 297,350", "↓ 단말 원본", 342, 318)],
                   "단위: 가상 메시지 m-42\n화살표: 대조할 활동 경로", 480)


def coverage_window():
    svg = drawing("프록시 확보 범위와 공백", [], [],
                  "축: 14:00:00 UTC 이후 초\n실선: 확보 · 파선: 공백", 265)
    marks = []
    for seconds in (0, 30, 60, 90, 120):
        x = 34 + seconds * 2.7
        marks.append(f'<text class="label" x="{x:g}" y="76" text-anchor="middle">{seconds}</text>'
                     f'<path d="M{x:g} 90 v57" stroke="#426c7c"/>')
    bars = ['<path d="M34 90 H366" stroke="#a8c9d5" marker-end="url(#arrow)"/>',
            '<path d="M34 132 H209.5 M263.5 132 H358" stroke="#78e3c5" stroke-width="15"/>',
            '<path d="M209.5 132 H263.5" stroke="#a8c9d5" stroke-width="3" stroke-dasharray="5 4"/>',
            '<text class="label" x="236.5" y="171" text-anchor="middle">65~85초 공백</text>']
    return svg.replace("</svg>", "".join(marks + bars) + "</svg>")


def build_investigation(assets):
    images = {
        "day04-13-investigation-questions": process(
            "조사 질문을 네 단계로 정리",
            [["질문을 좁힘", "대상 · 영향 · 시간"],
             ["판별 자료를 고름", "확인할 기록의 원천"],
             ["원본과 범위 지정", "식별자 · 시간 · 방향"],
             ["판단과 공백 기록", "근거 · 대안 · 다음 확인"]],
            ["↓ 무엇이 답을 가를까", "↓ 누가 기록했나", "↓ 어떤 근거가 남았나"],
            "가상 조사 한 건",
        ),
        "day04-13-network-observation": network_observation(),
        "day04-13-email-evidence": email_evidence(),
        "day04-14-host-context": process(
            "프로세스 기록과 업무 문맥",
            [["단말의 생성 기록", "호스트 · 프로세스 · 시각"],
             ["부모와 작업을 확인", "세션 · 서비스 · 예약"],
             ["승인과 효과를 대조", "업무 요청과 대상 서버"],
             ["가용 범위 기록", "확인한 사실과 누락"]],
            ["↓ 무엇이 시작됐나", "↓ 왜 시작됐나", "↓ 결과가 확인됐나"],
            "가상 실행 한 건",
        ),
        "day04-14-source-selection": process(
            "원천부터 조회 결과까지",
            [["질문에 맞는 원천", "중앙 검색 · 센서 원본"],
             ["조회 조건 고정", "시간 · 대상 · 통신 방향"],
             ["원본 조건을 확인", "공백 · 필터 · 재조립"],
             ["관측과 해석을 보고", "다른 원천의 근거 연결"]],
            ["↓ 지켜볼 필드 정하기", "↓ 확보 범위와 비교", "↓ 판단을 바꿀 조건"],
            "가상 조회 한 건",
        ),
        "day04-14-coverage-window": coverage_window(),
    }
    palette = {
        "#0e1927": "#251e34",
        "#152d3a": "#36294a",
        "#426c7c": "#9277b2",
        "#78e3c5": "#dff673",
        "#deeee9": "#f9f4ff",
        "#a8c9d5": "#e3d7f1",
    }
    for name, svg in images.items():
        for before, after in palette.items():
            svg = svg.replace(before, after)
        (assets / f"{name}.svg").write_text(svg, encoding="utf-8")
