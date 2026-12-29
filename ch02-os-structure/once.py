"""파일 권한은 열 때 확인한다. 연 뒤에 권한을 회수해도 열어 둔 fd로는 읽힌다. usage: python3 once.py"""
import os
p = "price.txt"; open(p, "w").write("tangerine 12900\n")
f = open(p); os.chmod(p, 0o000); print("chmod 000", p)
print("old fd :", f.read().strip())
try: open(p); print("new open: ok")
except OSError as e: print("new open:", e.strerror)
os.remove(p)
