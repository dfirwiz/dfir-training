"""Figures for perception, memory and investigation handoff."""
from blue_team_day01_diagrams import drawing


def build_cognition(assets):
    diagrams = {'day04-03-perception-loop': ['첫 해석을 검증하는 순서',
                                  [['경보와 원천', '두 실패 행을 관측'],
                                   ['처음 떠오른 설명', '정상 재시도 가능'],
                                   ['다른 가능성을 확인', '성공·출발지·승인 대조'],
                                   ['판단과 조회 범위 갱신', '새 증거와 다음 기한']],
                                  ['↓ 관측과 설명을 구별', '↓ 설명을 바꿀 자료 찾기', '↓ 근거를 적고 재검토'],
                                  '단위: 가상 사건 1건\n화살표는 검증 순서'],
     'day04-03-perception-scope': ['필터와 시간을 바꿔 보기',
                                   [['5분 · failures', '인증 실패 2행'],
                                    ['같은 5분 · all', '인증 성공·이름·망 추가'],
                                    ['10분 · all', '서버 행까지 6행'],
                                    ['독립 원천에서 연결 확인', '호스트·요청·세션 대조']],
                                   ['↓ 필터만 제거', '↓ 시간 창만 확대', '↓ 행과 사건의 관계 확인'],
                                   '단위: 가상 행과 UTC 창\n화살표는 조건 변경 순서'],
     'day04-03-perception-test': ['가설을 구별할 증거',
                                  [['관측 사실', '현재 화면의 인증 실패'],
                                   ['가설 두 가지', '예정된 배치·다른 사용'],
                                   ['서로를 가를 자료', '승인 호스트·성공 세션'],
                                   ['관측 범위와 판단', '추가 자료·확인 담당자']],
                                  ['↓ 두 가지 설명을 기록', '↓ 모두에서 같은 단서는 보류', '↓ 새 근거로 결론 갱신'],
                                  '단위: 가상 조사 1건\n화살표는 생각을 점검하는 순서'],
     'day04-04-memory-decompose': ['조사를 분해하고 기록하기',
                                   [['큰 조사 질문', '파일에 누가 접근했나'],
                                    ['작은 확인 질문', '인증·업무 요청·범위'],
                                    ['원문 근거를 기록', '호스트·시각·세션 키'],
                                    ['관계와 한계를 기록', '원인 가설과 공백']],
                                   ['↓ 원천별 질문으로 나눔', '↓ 같은 검색을 다시 열 수 있게', '↓ 근거가 맞는 항목만 연결'],
                                   '단위: 가상 사건 1건\n화살표는 조사 순서'],
     'day04-04-memory-handoff': ['다음 교대가 확인할 자료',
                                 [['관측 근거를 보전', '원천 ID·시각·대상'],
                                  ['설명과 조건을 기록', '다른 경우의 가능성'],
                                  ['모르는 값과 이유', '누락·권한·수집 범위'],
                                  ['확인 요청을 남김', '자료·담당자·기한']],
                                 ['↓ 판단과 사실을 구별', '↓ 빠진 증거를 적음', '↓ 다음 단계 재현'],
                                 '단위: 가상 조사 메모 1건\n화살표는 인계 순서'],
     'day04-04-memory-sessions': ['같은 번호의 다른 세션',
                                  [['files · Boot-A · 9', 'AUTH-1과 APP-1'],
                                   ['relay · Boot-B · 9', 'RELAY-1'],
                                   ['files · Boot-C · 9', 'AUTH-2와 APP-2'],
                                   ['번호의 적용 범위 기록', '호스트와 부팅 구간 확인']],
                                  ['↓ 호스트가 다른 경우', '↓ 호스트 같고 재부팅이 다름', '↓ 원천의 범위를 서로 비교'],
                                  '단위: 가상 세션 묶음\n화살표는 비교 순서']}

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
