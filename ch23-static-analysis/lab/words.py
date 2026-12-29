"""파일에서 문자열을 뽑아 네 종류로 분류한다. usage: words.py 파일"""
import re, sys
b = open(sys.argv[1], "rb").read(); W = list(dict.fromkeys(m.decode() for m in re.findall(rb"[\x20-\x7e]{5,}", b)))
KIND = [("address", r"^\d+\.\d+\.\d+\.\d+$|https?://"), ("request", r"^(GET|POST) |HTTP/"), ("path", r"^/(tmp|etc|var|home)/"), ("message", r"^[A-Za-z0-9%:]+ .*[A-Za-z]{3}")]
print(f"{len(W)} strings")
for k, p in KIND:
    for w in W:
        if re.search(p, w) and not w.startswith("GCC") and next(a for a, q in KIND if re.search(q, w)) == k: print(f"  {k:<8} {w}")
