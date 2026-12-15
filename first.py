from Bio import SeqIO

for record in SeqIO.parse("cas9.fasta", "fasta"):
    print(record.id, len(record.seq))

