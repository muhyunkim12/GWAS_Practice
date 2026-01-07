import sys
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

if len(sys.argv) < 2:
	print("사용법: python3 final_tool.py [파일이름]")
	sys.exit()

filename = sys.argv[1]

print(f"--> [{filename}] 분석을 시작합니다...")
print("-" * 30)

try:
	for record in SeqIO.parse(filename, "fasta"):
		gc = gc_fraction(record.seq) * 100
		print(f"ID : {record.id}")
		print(f"Len: {len(record.seq)} bp")
		print(f"GC : {gc:.2f}%")
		print("-" * 30)
except FileNotFoundError:
	print(f"에러: '{filename}' 파일을 찾을 수 없습니다!")
