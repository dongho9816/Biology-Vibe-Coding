
import csv
from translation_tools import translate_record, read_and_translate

row = translate_record(1, "normal", "ATGGAATTTCCGGCTTGGAAATAA")
assert row["peptide"] == "MEFPAWK" and row["aa_length"] == 7

row = translate_record(1, "case", " atggaatttccggcttggaaataa ")
assert row["peptide"] == "MEFPAWK" and row["dna_length_nt"] == 24

row = translate_record(1, "short", "ATGTAA")
assert row["peptide"] == "M" and row["aa_length"] == 1

row = translate_record(1, "early", "ATGGAATTTCCGGCTTAGAAATAA")
assert row["peptide"] == "MEFPA" and row["aa_length"] == 5

bad_cases = [
    ["", "empty_sequence"],
    ["ATGNNNTAA", "invalid_character"],
    ["ATGTA", "length_not_multiple_of_3"],
    ["TTGGAATAA", "start_not_ATG"],
    ["ATGGAATTT", "no_in_frame_stop"]
]

for case in bad_cases:
    row = translate_record(1, "invalid", case[0])
    assert row["status"] == case[1]
    assert row["peptide"] == "" and row["aa_length"] == ""
    assert row["dna_length_nt"] == len(case[0])

print("PASS normal, case normalization, shortest, early stop, 5 invalid cases")

with open("edge_cases.fasta", "w", encoding="utf-8") as output_file:
    output_file.write(">same\nATG\nGAATAA\n>same\nATGTAA\n")
    output_file.write(">empty\n>bad\nATGNNNTAA\n")

rows = read_and_translate("edge_cases.fasta")

assert len(rows) == 4
assert rows[0]["peptide"] == "ME" and rows[1]["peptide"] == "M"
assert rows[0]["sequence_id"] == rows[1]["sequence_id"] == "same"
assert rows[0]["record_no"] == 1 and rows[1]["record_no"] == 2
assert rows[2]["status"] == "empty_sequence"
assert rows[3]["status"] == "invalid_character"

print("PASS FASTA multiline, duplicate IDs, empty, invalid and last records")

columns = ["record_no", "sequence_id", "dna_length_nt",
           "status", "peptide", "aa_length"]

with open("edge_summary.csv", "w", encoding="utf-8", newline="") as output_file:
    writer = csv.DictWriter(output_file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

with open("edge_summary.csv", "r", encoding="utf-8", newline="") as input_file:
    edge_rows = list(csv.DictReader(input_file))

assert len(edge_rows) == 4
assert edge_rows[0]["sequence_id"] == edge_rows[1]["sequence_id"] == "same"
assert edge_rows[2]["status"] == "empty_sequence"
assert edge_rows[2]["peptide"] == "" and edge_rows[2]["aa_length"] == ""
assert edge_rows[3]["status"] == "invalid_character"

print("PASS edge FASTA to CSV; duplicate IDs and invalid rows preserved")

import run_analysis

with open("summary.csv", "r", encoding="utf-8", newline="") as input_file:
    rows = list(csv.DictReader(input_file))

expected_ids = ["seq_ref", "seq_a", "seq_b", "seq_c"]
expected_peptides = ["MEFPAWK", "MEFPAWK", "MEYPAWK", "MEFPA"]
expected_lengths = ["7", "7", "7", "5"]

assert len(rows) == 4
assert list(rows[0]) == columns

for index in range(4):
    assert rows[index]["record_no"] == str(index + 1)
    assert rows[index]["sequence_id"] == expected_ids[index]
    assert rows[index]["peptide"] == expected_peptides[index]
    assert rows[index]["aa_length"] == expected_lengths[index]
    assert rows[index]["status"] == "ok"
    assert rows[index]["dna_length_nt"] == "24"

print("PASS actual FASTA to CSV; all 4 records, columns, order and values")
