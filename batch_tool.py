import glob
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

print("===Massive analysis Start===")

target_files = glob.glob("*.fasta")

print(f"Founded file Num : {len(target_files)}")

for filename in target_files:
	print(f"\n[analyzing: {filename}]")
	for record in SeqIO.parse(filename, "fasta"):
		gc = gc_fraction(record.seq) * 100
		print(f" - ID: {record.id}")
		print(f" - GC: {gc:.2f}%")
print("\n=== All anlaysis Completed ===")
