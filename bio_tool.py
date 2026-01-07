from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

dna_seq = Seq("ATGC" * 5 + "AAAAA")

gc =gc_fraction(dna_seq)

print("=" * 20)
print("   DNA ANALYSIS   ")
print("=" * 20)
print(f"Sequence: {dna_seq}")
print(f"Lenght  : {len(dna_seq)} bp")
print(f"GC Content: {gc * 100:.2f}%")
print("=" * 20)
