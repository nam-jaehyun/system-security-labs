"""메모리 실습용 프로그램: 암호화된 메모를 복호화해 메모리에만 둔다. 디스크에는 암호화된 파일만 남는다.
usage: note.py make   (암호화된 메모를 만든다)   |   note.py open   (복호화한 채로 10분 동안 기다린다)"""
import subprocess, sys, time
KEY = "spring-" + "25-practice"
run = lambda data, *a: subprocess.run(["openssl", "enc", "-aes-256-ctr", "-pbkdf2", "-pass", "pass:" + KEY, *a], input=data, capture_output=True, check=True).stdout
if sys.argv[1] == "make": open("/lab/out/memo.enc", "wb").write(run(("meet at dock 3, bring the usb, 12/18 " + "20:30\n").encode(), "-e")); print("memo.enc")
else: memo = run(open("/lab/out/memo.enc", "rb").read(), "-d"); print("open", flush=True); time.sleep(600); print(len(memo))
