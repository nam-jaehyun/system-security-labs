"""섹션마다 크기와 엔트로피(0~8)를 출력한다. usage: sections.py 파일…"""
import sys
from collections import Counter
from math import log2
from elftools.elf.elffile import ELFFile
def entropy(b): n = len(b); return -sum(c / n * log2(c / n) for c in Counter(b).values()) if n else 0
for p in sys.argv[1:]:
    e = ELFFile(open(p, "rb")); print(p)
    for s in e.iter_sections():
        if s.name in (".text", ".rodata", ".data", ".dynstr"): print(f"  {s.name:<9} {s.data_size:>7} bytes  {entropy(s.data()):4.2f}  {'#' * round(entropy(s.data()) * 3)}")
