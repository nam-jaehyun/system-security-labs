# 같은 프로그램을 세 가지 권한으로 실행한다: root, 서비스 계정, 서비스 계정 + NET_BIND_SERVICE
P="setpriv --reuid web --regid web --clear-groups --no-new-privs"
echo "[root]"; python3 /lab/port.py; echo "[web]"; $P python3 /lab/port.py
echo "[web + net_bind_service]"; $P --inh-caps -all,+net_bind_service --ambient-caps +net_bind_service --bounding-set -all,+net_bind_service python3 /lab/port.py
