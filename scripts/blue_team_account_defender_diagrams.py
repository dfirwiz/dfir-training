"""Figures for Windows account and Defender event analysis."""
from blue_team_day01_diagrams import drawing


def build_account_defender(assets):
    diagrams = {'day03-33-account-fields': ['같은 계정, 다른 필드',
                                 [['4720 · Subject', '계정 생성을 요청한 문맥'],
                                  ['4720 · TargetUserSid', '새 계정의 식별자'],
                                  ['그룹 변경 · MemberSid', '추가된 구성원 식별자'],
                                  ['그룹 변경 · TargetSid', '바뀐 그룹의 식별자']],
                                 ['↓ 새 계정의 값 확인', '↓ 같은 SID와 범위 비교', '↓ 그룹의 권한 범위 확인'],
                                 '단위: 가상 계정과 그룹\nSubject·Member·Target 구분'],
     'day03-33-account-flow': ['계정 생성에서 사용까지',
                               [['Security · 4720', '새 계정의 SID 확인'],
                                ['Security · 그룹 감사', '추가·제거와 그룹 범위'],
                                ['대상 서버 · 4624', '세션·로그온 유형 확인'],
                                ['업무 자원과 앱', '허용·거절·반영을 대조']],
                               ['↓ 권한 변경을 확인', '↓ 실제 세션의 근거', '↓ 자원 활동을 확인'],
                               '단위: 가상 계정 한 개\n화살표는 조사 순서'],
     'day03-33-account-timeline': ['도메인 변경과 서버 거래',
                                   [['03:00:00 · 계정 생성', 'id-dc1의 4720'],
                                    ['03:02:00 · 그룹 추가', 'id-dc2의 4728'],
                                    ['03:03:30 · 로그온', '업무 서버의 세션 L33-A'],
                                    ['03:03:36 · 업무 거래', '열람 허용 · 저장 거절']],
                                   ['↓ 120초', '↓ 90초', '↓ 6초'],
                                   '단위: UTC 시각과 경과 초\n그룹 변경과 업무 결과를 대조'],
     'day03-34-defender-link': ['탐지와 조치의 연결 근거',
                                [['같은 위협 이름 발견', '분류가 같은 자원이 여럿'],
                                 ['호스트·탐지 식별자', '사용 가능한 키의 범위 확인'],
                                 ['시각·원시 자원 대조', '다른 사본과 이전 행 분리'],
                                 ['조치 후보를 기록', '격리·허용·실패·미확인']],
                                ['↓ 원시 필드 확보', '↓ 다른 자료와 비교', '↓ 결과와 남은 질문 정리'],
                                '단위: 가상 탐지와 조치 후보\n같은 이름은 분류에 사용'],
     'day03-34-defender-stages': ['Defender 탐지 이후 확인',
                                  [['Defender · 탐지', '1006·1116과 자원 경로'],
                                   ['Defender · 조치', '조치 종류·결과·오류 확인'],
                                   ['단말의 별도 계측', '파일 상태와 프로세스'],
                                   ['망·서버의 독립 근거', '연결 방향과 업무 결과']],
                                  ['↓ 같은 탐지의 조치 확인', '↓ 파일 및 실행 대조', '↓ 활동과 영향을 확인'],
                                  '단위: 가상 탐지 한 건\n화살표는 확인 순서'],
     'day03-34-defender-timeline': ['파일 생성과 격리 보고',
                                    [['04:10:07 · 파일 생성', '단말 기록, 비교 값 H34-A'],
                                     ['04:10:10 · 탐지', 'Defender의 D34-A'],
                                     ['04:10:18 · 조치', 'D34-A의 격리 보고'],
                                     ['04:10:25 · 상태 확인', '원래 경로와 격리 항목 대조']],
                                    ['↓ 3초', '↓ 8초', '↓ 7초'],
                                    '단위: UTC 시각과 경과 초\n제품 보고와 파일 상태를 대조']}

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
