"""탐지 규칙 세 가지. 규칙은 시각 순서로 정렬된 이벤트 목록을 받아 (시각, 이유)를 돌려준다"""
from collections import defaultdict


def guess_then_in(ev, n=5, sec=300):
    """같은 주소에서 sec초 안에 n번 이상 로그인에 실패한 뒤 성공했다"""
    fail = defaultdict(list)
    for e in ev:
        if e['kind'] == 'login_fail': fail[e['ip']].append(e['t'])
        if e['kind'] == 'login_ok' and len([t for t in fail[e['ip']] if e['t'] - t <= sec]) >= n:
            yield e['t'], f'{e["ip"]}에서 {n}번 이상 실패한 뒤 {e["user"]}로 성공'


def odd_reader(ev):
    """회원 파일을 allow.txt에 없는 사용자와 프로그램이 읽었다"""
    ok = {tuple(l.split()) for l in open('allow.txt') if l.strip()}
    for e in ev:
        if e['kind'] == 'read' and e['path'].endswith('customers.csv') and (e['user'], e['exe']) not in ok:
            yield e['t'], f'{e["user"]}가 {e["exe"]}로 회원 파일을 읽음'


def log_quiet(ev, gap=600, now=None):
    """로그가 gap초 넘게 끊겼다. 운영에서는 now에 현재 시각을 넣어 주기적으로 실행해야 아직 끊겨 있는 것도 찾는다"""
    ts = [e['t'] for e in ev] + ([] if now is None else [now])
    for a, b in zip(ts, ts[1:]):
        if b - a > gap: yield b, f'로그가 {b - a}초 동안 없었다'


ALL = [guess_then_in, odd_reader, log_quiet]
