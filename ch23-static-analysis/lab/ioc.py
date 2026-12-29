"""침해 지표가 파일에 실제로 있는지 확인하고 공유할 형식으로 출력한다. 해시는 실제 파일에서 계산하고, IP 주소는 눌러도 접속되지 않게 바꾼다. usage: ioc.py"""
import csv, hashlib
F = ("coupon_helper", "invoice.pdf", "coupon_new"); B = {n: open("/lab/samples/" + n, "rb").read() for n in F}; H = {n: hashlib.sha256(b).hexdigest() for n, b in B.items()}
print(f"{'type':<9}  {'value':<20}  {'conf':<6}  {'until':<10}  {'share':<9}  source")
for r in csv.DictReader(open("/lab/ioc.csv", encoding="utf-8")):
    t, v = r["type"], r["value"]
    if t == "file-hash": v = H[F[int(v[4:]) - 1]]      # HASH1 → 첫 번째 파일의 해시
    seen = [n for n in F if (H[n] == v if t == "file-hash" else v.encode() in B[n])]
    if t == "file-hash": v = v[:16] + "…"
    if t == "ip": v = v.replace(".", "[.]")
    src = "all 3 files" if len(seen) == 3 else ", ".join(seen) or "not found"
    if seen != r["seen_in"].split(): src += "  (ioc.csv: " + r["seen_in"] + ")"      # 적어 둔 출처가 실제와 다르다
    print(f"{t:<9}  {v:<20}  {r['confidence']:<6}  {r['until']:<10}  TLP:{r['tlp']:<5}  {src}")
