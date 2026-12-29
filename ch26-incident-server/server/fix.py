"""새 서버에서 고친 것: 비밀번호 없는 sudo를 없애고, 배포용 접속 키를 새 키로 바꾼다"""
import os
from lib import key, put, r
r.seed(27); os.remove("/etc/sudoers.d/deploy"); put("/home/deploy/.ssh/authorized_keys", key("deploy@build-2"), "12-22 15:00:00", user="deploy", mode=0o600)
