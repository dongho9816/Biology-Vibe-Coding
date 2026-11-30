
import csv
from translation_tools import read_and_translate

rows = read_and_translate("variants.fasta")

columns = [
    "record_no",
    "sequence_id",
    "dna_length_nt",
    "status",
    "peptide",
    "aa_length"
]

with open("summary.csv", "w", encoding="utf-8", newline="") as output_file:
    writer = csv.DictWriter(output_file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print("Saved summary.csv; records:", len(rows))
