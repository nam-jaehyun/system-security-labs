"""CVSS 4.0 벡터 하나에 위협 지표와 환경 지표를 더해 점수를 계산한다"""
from cvss import CVSS4
B = 'CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N'
for name, extra in (('CVSS-B    base only', ''), ('CVSS-BT   no PoC, no reported attack', '/E:U'), ('CVSS-BT   PoC only', '/E:P'), ('CVSS-BT   attack reported', '/E:A'),
                    ('CVSS-BTE  PoC, adjacent network only', '/E:P/MAV:A'), ('CVSS-BTE  PoC, low C/I/A requirements', '/E:P/CR:L/IR:L/AR:L')):
    c = CVSS4(B + extra); print(f'{name:<50}{c.base_score:>5} {c.severity}')
