"""작은 EDR: 센서의 기록을 실시간으로 읽고, critical이 나오면 컨테이너를 일시 정지한 뒤 증거를 모은다. usage: sudo python3 guard.py 이름"""
import functools, os, subprocess as sp, sys, threading, time
from detect import Detector
from events import parse
print = functools.partial(print, flush=True); os.chdir(os.path.dirname(os.path.abspath(__file__))); run = lambda *a: sp.run(a, capture_output=True, text=True, check=True).stdout.strip()
run("docker", "compose", "restart", "-t", "0", "box"); time.sleep(1); box = run("docker", "compose", "ps", "-q", "box"); cg = os.stat(f"/sys/fs/cgroup/system.slice/docker-{box}.scope").st_ino; d = Detector("rules.yml")
s = sp.Popen(["bpftrace", "-B", "line", "sensor.bt", str(cg)], stdout=sp.PIPE, stderr=sp.DEVNULL, text=True)
while "ready" not in s.stdout.readline(): pass
sp.Popen(["docker", "compose", "exec", "-T", "box", "/opt/apps/" + sys.argv[1]], stdout=sp.DEVNULL, stderr=sp.DEVNULL)
threading.Timer(6, s.terminate).start()
for line in s.stdout:
    e = parse(line)
    for level, title, e in (d.feed(e) if e else ()):
        print(f"{e.ms:6} ms  {level:<9} {title}")
        if level == "critical":
            t = time.time(); run("docker", "pause", box); print(f"paused {1000 * (time.time() - t):.0f} ms after the alert"); s.terminate(); os.makedirs("evidence", exist_ok=True)
            top = run("docker", "top", box, "-eo", "pid,ppid,etime,args"); open("evidence/processes.txt", "w").write(top + "\n"); pid = run("docker", "inspect", "-f", "{{.State.Pid}}", box)
            sp.run(["tar", "-cf", "evidence/home.tar", "-C", f"/proc/{pid}/root", "home/manager", "tmp"], check=True); print(f"saved {len(top.splitlines()) - 1} processes, home and /tmp -> evidence/"); os._exit(0)
print("no critical alert")
