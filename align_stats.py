from Bio import AlignIO

aln = AlignIO.read("cas9_aligned.fasta", "fasta")
a = str(aln[0].seq)
b = str(aln[1].seq)

identical = sum(1 for x, y in zip(a, b) if x == y and x != "-")
aligned = sum(1 for x, y in zip(a, b) if x != "-" and y != "-")
gap_columns = len(a) - aligned

print("Alignment length:", len(a))
print("Columns with no gap:", aligned)
print("Identical residues:", identical)
print("Identity over aligned columns (%):", round(100 * identical / aligned, 1))
print("Columns containing a gap:", gap_columns)
