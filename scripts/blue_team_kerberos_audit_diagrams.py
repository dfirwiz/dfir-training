"""Figures for Windows Kerberos audit investigations."""
from blue_team_day01_diagrams import drawing


def build_kerberos_audit(assets):
    diagrams = {'day03-37-tgt-fields': ['4768 필드의 적용 범위',
                             [['System · 원천', '기록한 DC·시각·버전'],
                              ['EventData · 요청 문맥', '계정·영역·출발 주소'],
                              ['결과와 요청 옵션', '서로 다른 코드 표'],
                              ['암호화와 사전 인증', '필드 이름과 버전 확인']],
                             ['↓ 요청자를 원천과 구별', '↓ 각 값의 뜻 확인', '↓ 구형과 확장형을 대조'],
                             '단위: 가상 감사 이벤트 1건\n같은 16진수라도 필드별 판독'],
     'day03-37-tgt-flow': ['초기 Kerberos 감사의 조사 흐름',
                           [['클라이언트 관측', '계정·단말·연결 문맥'],
                            ['DC의 Security 감사', '4768 · TGT 처리'],
                            ['사전 인증의 실패 범위', '4771 · 오류 코드'],
                            ['업무 자원에서의 결과', '세션과 실제 거래 확인']],
                           ['↓ 처리한 DC를 확인', '↓ 관련 실패 원천 확인', '↓ 대상 기록으로 이동'],
                           '단위: 가상 인증 조사 한 건\n화살표는 증거를 읽는 방향'],
     'day03-37-tgt-timeline': ['가까운 시각, 다른 출발 주소',
                               [['07:00:10 · DC1', '4771 · 192.0.2.37'],
                                ['07:00:22 · DC2', '4771 · 같은 주소의 매핑 표기'],
                                ['07:00:27 · DC2', '4768 · 192.0.2.38'],
                                ['07:00:39 · 보고서 앱', '다른 장비 문맥의 열람 허용']],
                               ['↓ 12초', '↓ 5초', '↓ 12초'],
                               '단위: UTC 시각과 경과 초\n시간순이며 동일 시도는 미확인'],
     'day03-38-auth-fields': ['대상 인증을 확인하는 순서',
                              [['대상의 Security 4624', '새 로그인 주체와 Logon ID'],
                               ['Authentication Package', 'Kerberos·NTLM·Negotiate'],
                               ['GUID 및 추가 단서', '유효한 값만 비교에 사용'],
                               ['Key Length 문맥', 'NTLM 관련 필드로 해석']],
                              ['↓ 대상의 패키지 확인', '↓ 계정·서비스·시각 대조', '↓ 0만으로 분류하지 않음'],
                              '단위: 가상 4624 한 건\n화살표는 판단 순서'],
     'day03-38-tgs-flow': ['티켓과 자원 사용의 증거',
                           [['DC · 4769', '서비스 티켓 요청의 처리'],
                            ['DC · 4770', '관측된 서비스 티켓 갱신'],
                            ['대상 서버 · 4624', '성립한 로그온 세션'],
                            ['업무 거래·파일 원천', '읽기·저장·실제 결과']],
                           ['↓ 관련 갱신 원천 확인', '↓ 대상 로그를 함께 확인', '↓ 자원 사용 결과 대조'],
                           '단위: 가상 조사 한 건\n갱신의 관측과 세션을 구별'],
     'day03-38-tgs-timeline': ['서비스 발급부터 저장 거절까지',
                               [['08:40:00 · 4769 성공', 'DC2에서 FIN-FS$ 처리'],
                                ['08:40:04 · 4624', '파일 서버에서 L38-A 생성'],
                                ['08:40:06 · J38-R', '같은 세션의 열람 허용'],
                                ['08:40:08 · J38-W', '같은 세션의 저장 거절']],
                               ['↓ 4초', '↓ 2초', '↓ 2초'],
                               '단위: UTC 시각과 경과 초\n발급·인증·자원 결과를 구분']}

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
