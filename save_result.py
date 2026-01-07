import glob
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

print("Start Analyzing...")

with open("result_summary.csv", "w") as f:
	f.write("File_Name, Gene_ID, GC_Content\n")
	file_list = glob.glob("*.fasta")
	for filename in file_list:
		for record in SeqIO.parse(filename, "fasta"):
			gc = gc_fraction(record.seq) * 100
			save_line = f"{filename},{record.id},{gc:.2f}\n"
			f.write(save_line)
print("Complete! Check 'result_summary.csv")
