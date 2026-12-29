"""문자열이나 함수를 참조하는 코드를 찾아 앞뒤 코드를 보여 준다(상호 참조). usage: xref.py 파일 찾을문자열 [앞 줄 수] [뒤 줄 수]"""
import re, sys
from capstone import CS_ARCH_X86, CS_MODE_64, Cs
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
f, key = sys.argv[1:3]; B, A = (int(x) for x in (sys.argv[3:5] + ["4", "4"][len(sys.argv) - 3:])[:2])
e = ELFFile(open(f, "rb")); ro, tx = e.get_section_by_name(".rodata"), e.get_section_by_name(".text"); name = {}
for s in e.iter_sections():
    if isinstance(s, RelocationSection):
        for r in s.iter_relocations():
            n = e.get_section(s["sh_link"]).get_symbol(r["r_info_sym"]).name
            if n: name[r["r_offset"]] = n + "()"
for m in re.finditer(rb"[\x20-\x7e]{1,}", ro.data()): name[ro["sh_addr"] + m.start()] = '"' + m.group().decode()[:34] + '"'
out = []
for i in Cs(CS_ARCH_X86, CS_MODE_64).disasm(tx.data(), tx["sh_addr"]):
    m = re.search(r"\[rip ([+-]) (0x[0-9a-f]+)\]", i.op_str); t = name.get(i.address + i.size + int(m[2], 16) * (1 if m[1] == "+" else -1), "") if m else ""
    out.append((i.address, i.mnemonic, re.sub(r"(qword|dword) ptr ", "", i.op_str), t))
hit = [k for k, o in enumerate(out) if key in o[3]]
if not hit: sys.exit("not found")
for k in range(max(0, hit[0] - B), min(len(out), hit[0] + A + 1)): a, m, o, t = out[k]; print(f"{'>' if k == hit[0] else ' '} {a:5x}  {m:<6} {o:<26} {t}".rstrip())
