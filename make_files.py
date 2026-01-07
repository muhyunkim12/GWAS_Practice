for i in range(1, 4):
     filename = f"sample_{i}.fasta"
     dna = "A" * 10 + "G" * (i * 5) + "C" * (i * 5) + "T" * 10
     with open(filename, "w") as f:
         f.write(f">Seq_{i}\n{dna}\n")
     print(f"{filename} 생성완료!")
