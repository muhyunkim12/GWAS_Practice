snp_means = genotypes.mean(axis = 0)
snp_stds = genotypes.std(axis = 0)

print("-"*30)
print("Genotype Matrix:\n", genotypes)
print("SNP_Mean:", snp_means)
print("SNP_STD:", snp_stds)
print("-"*30)
