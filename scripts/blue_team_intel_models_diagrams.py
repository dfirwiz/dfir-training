"""Figures for threat intelligence and defensive evidence modeling."""
from blue_team_day01_diagrams import drawing


def build_intel_models(assets):
    diagrams = {'day04-07-intel-cycle': ['정보 요청과 피드백',
                              [['방향 설정과 독자', '어떤 결정이 필요한가'],
                               ['수집하고 형식 정리', '시각·출처·자료 범위'],
                               ['분석하고 배포', '다른 설명과 적용 조건'],
                               ['피드백과 새 질문', '확인할 빠진 부분 기록']],
                              ['↓ 답에 필요한 자료를 선정', '↓ 반대 자료도 비교', '↓ 독자의 판단을 다시 확인'],
                              '단위: 가상 정보 요청 1건\n화살표는 업무 흐름'],
     'day04-07-intel-diamond': ['사건의 네 특징을 대조',
                                [['가상 사건 관측', '시각과 관측 원천'],
                                 ['행위자 · 능력', '미확인 값과 증거 유지'],
                                 ['인프라 · 피해 주체', '공유 여부와 관측 범위'],
                                 ['다른 사건과 비교', '연결 후보 및 추가 확인']],
                                ['↓ 가설과 원시 기록 구별', '↓ 적용 기간과 대상 대조', '↓ 실제 일치하는 조건 확인'],
                                '단위: 가상 사건 1건\n화살표는 기록 순서'],
     'day04-07-intel-feedback': ['대응 자료를 운영에 활용',
                                 [['조사할 신호와 범위', 'Find · Fix'],
                                  ['승인된 대응 작업', 'Finish'],
                                  ['확보 단서를 다시 분석', 'Exploit · Analyze'],
                                  ['범위를 정해 전달', 'Disseminate · 피드백']],
                                 ['↓ 관련 자산과 사건 확인', '↓ 어떤 정보가 남았는지', '↓ 다음 조사와 탐지에 반영'],
                                 '단위: 가상 사고 1건\n화살표는 업무 순서'],
     'day04-08-model-detection': ['분류와 탐지 검증 연결',
                                  [['확인할 행동을 정의', '분류·버전·업무 범위'],
                                   ['관측 원천을 선정', '단말·서버·망 로그'],
                                   ['가상 사례와 예외 시험', '원인과 결과를 구별'],
                                   ['공백과 다음 확인', '담당자·기한·새 시험']],
                                  ['↓ 적용 범위를 근거와 대조', '↓ 수집과 정규화 범위 확인', '↓ 운영 기록에 피드백'],
                                  '단위: 가상 탐지 질문 1건\n화살표는 검증 순서'],
     'day04-08-model-relations': ['문서 승인과 기록 관계',
                                  [['운영 계정', '승인 정책 적용 범위'],
                                   ['업무 요청 ID', '계정과 요청 시각 대조'],
                                   ['실제 처리 결과', '서버·단말이 본 상태'],
                                   ['보전과 재검증', '자료 범위·보존 기한']],
                                  ['↓ 승인 관계를 확인', '↓ 실제 활동을 대조', '↓ 원시 기록을 보전'],
                                  '단위: 가상 업무 요청 1건\n화살표는 관계를 대조하는 순서']}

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


    (assets / "day04-08-model-check.svg").write_text(check_tree(), encoding="utf-8")


def check_tree():
    return """<svg xmlns="http://www.w3.org/2000/svg" width="400" height="565" viewBox="0 0 400 565" role="img" aria-labelledby="title desc">
<title id="title">두 가지 방어 확인 질문</title>
<desc id="desc">왼쪽 AND는 승인 기록과 업무 결과가 모두 필요합니다. 오른쪽 OR는 서버 기록과 검증한 앱 사본 중 한 경로를 확인합니다.</desc>
<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 1 1 L 8 5 L 1 9" fill="none" stroke="#dff673" stroke-width="1.5"/></marker></defs>
<rect x="2" y="2" width="396" height="561" rx="18" fill="#251e34"/>
<g fill="#36294a" stroke="#9277b2">
<rect x="20" y="83" width="170" height="75" rx="11"/>
<rect x="210" y="83" width="170" height="75" rx="11"/>
<rect x="20" y="230" width="170" height="73" rx="11"/>
<rect x="210" y="230" width="170" height="73" rx="11"/>
<rect x="20" y="358" width="170" height="73" rx="11"/>
<rect x="210" y="358" width="170" height="73" rx="11"/>
</g>
<g fill="none" stroke="#dff673" stroke-width="2" marker-end="url(#arrow)">
<path d="M105 158 V208 H36 V230"/><path d="M105 158 V208 H199 V340 H36 V358"/>
<path d="M295 158 V208 H226 V230"/><path d="M295 158 V208 H392 V340 H226 V358"/>
</g>
<g text-anchor="middle" font-family="Malgun Gothic,sans-serif" font-size="17" fill="#f9f4ff">
<text x="200" y="47" font-size="21" font-weight="bold">두 가지 방어 확인 질문</text>
<text x="105" y="114" font-weight="bold">변경 확인 · AND</text><text x="105" y="138">두 근거 모두</text>
<text x="295" y="114" font-weight="bold">요청 ID · OR</text><text x="295" y="138">한 경로 이상</text>
<text x="105" y="261">승인 기록</text><text x="105" y="283">당시 승인 범위</text>
<text x="295" y="261">서버 기록</text><text x="295" y="283">요청 ID</text>
<text x="105" y="389">업무 결과</text><text x="105" y="411">같은 요청의 효과</text>
<text x="295" y="389">검증한 앱 사본</text><text x="295" y="411">같은 요청 ID</text>
<text x="200" y="487">단위: 가상 확인 질문과 근거</text>
<text x="200" y="515">화살표는 확인할 근거를 가리킴</text>
</g></svg>"""
