"""같은 주소, 다른 값: 부모와 자식이 같은 가상 주소를 쓰지만 서로의 값을 보지 못한다. usage: python3 space.py"""
import ctypes, os
v = ctypes.c_int(100); a = hex(ctypes.addressof(v))
print(f"before  addr={a}  value={v.value}", flush=True)
if (pid := os.fork()) == 0:                      # 여기부터 자식 프로세스
    v.value = 999; print(f"child   addr={a}  value={v.value}", flush=True); os._exit(0)
os.waitpid(pid, 0); print(f"parent  addr={a}  value={v.value}")
