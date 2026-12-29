"""연습용 파일을 만든다(이미지를 만들 때 한 번). 쿠폰 번호는 프로그램에 적지 않고 해시값만 넣는다"""
import os, random, subprocess, zlib
def mix(s):
    h = 0
    for b in s.encode(): h = ((h ^ b) * 0x9e3779b1) & 0xffffffff
    return h
os.makedirs("/lab/samples", exist_ok=True); os.chdir("/lab/src")
cc = lambda out, *a: subprocess.run(["gcc", "-s", "-fno-plt", "-o", "/lab/samples/" + out, *a], check=True); code = f"-DCODE={mix('BOM2026'):#x}u"
cc("coupon_helper", "-O1", code, "coupon.c")
cc("invoice.pdf", "-O1", code, '-DVER="1.1"', '-DHOST="198.51.100.7"', '-DMARK="/tmp/.coupon-helper"', "coupon.c")
cc("coupon_new", "-O2", code, '-DVER="2.0"', '-DHOST="203.0.113.90"', '-DMARK="/tmp/.cp-cache"', "coupon.c")
r = random.Random(23); z = zlib.compress(" ".join(str(r.random()) for _ in range(20000)).encode(), 9)
open("d.c", "w").write("const unsigned char data[]={" + ",".join(map(str, z)) + f"}};const unsigned size={len(z)};"); cc("setup", "-O1", "setup.c", "d.c")
open("/lab/samples/menu.pdf", "wb").write(b"%PDF-1.4\n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n2 0 obj<</Type/Pages/Kids[]/Count 0>>endobj\ntrailer<</Root 1 0 R>>\n%%EOF\n")
for f in os.listdir("/lab/samples"): os.chmod("/lab/samples/" + f, 0o444)      # 실행 권한을 뺀다
