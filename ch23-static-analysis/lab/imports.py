"""가져온 함수(Import) 가운데 기능이 뚜렷한 것에 설명을 붙인다. usage: imports.py 파일"""
import csv, sys
from elftools.elf.elffile import ELFFile
D = {r["name"]: r["does"] for r in csv.DictReader(open("/lab/imports.csv"))}
N = [s.name for s in ELFFile(open(sys.argv[1], "rb")).get_section_by_name(".dynsym").iter_symbols() if s["st_shndx"] == "SHN_UNDEF" and s.name]
print(f"{len(N)} imports"); [print(f"  {n:<12} {D[n]}") for n in N if n in D]
