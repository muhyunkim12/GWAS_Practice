import numpy as np

X = np.array([
    [0, 0, 1, 0, 0],
    [1, 2, 1, 0, 0],
    [2, 2, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [1, 1, 1, 0, 0],
    [2, 0, 1, 0, 0],
    [0, 2, 1, 0, 0],
    [1, 0, 1, 0, 0],
    [2, 2, 1, 0, 0],
    [2, 1, 1, 0, 0]
])

Y = np.array([80, 120, 180, 85, 130, 190, 85, 125, 195, 185])

print("=== Start GWAS analysis ===")

for i in range(5):
	snp_column = X[:,i]
	if np.std(snp_column) == 0:
		print(f"SNP_{i} is failed for QC (value = nan)")
		continue 
	r = np.corrcoef(snp_column, Y)[0,1]
	print(f"SNP_{i} 상관계수(r): {r:.4f}")

	if r > 0.8:
		print(f"--> Found! SNP_{i}is powerful candidate! (r={r:.4f})")

