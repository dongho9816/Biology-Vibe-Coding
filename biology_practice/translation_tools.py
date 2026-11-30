from Bio import SeqIO
from Bio.Seq import Seq

def translate_record(record_no, sequence_id, raw_sequence):
    sequence = raw_sequence.strip().upper()

    row = {
        "record_no": record_no,
        "sequence_id": sequence_id,
        "dna_length_nt": len(sequence),
        "status": "ok",
        "peptide": "",
        "aa_length": ""
    }

    if len(sequence) == 0:
        row["status"] = "empty_sequence"
        return row

    for base in sequence:
        if base not in "ACGT":
            row["status"] = "invalid_character"
            return row

    if len(sequence) % 3 != 0:
        row["status"] = "length_not_multiple_of_3"
        return row

    if sequence[0:3] != "ATG":
        row["status"] = "start_not_ATG"
        return row

    full_translation = str(Seq(sequence).translate(table=1, to_stop=False))

    if "*" not in full_translation:
        row["status"] = "no_in_frame_stop"
        return row

    peptide = str(Seq(sequence).translate(table=1, to_stop=True))
    row["peptide"] = peptide
    row["aa_length"] = len(peptide)

    return row


def read_and_translate(file_path):
    rows = []
    record_no = 0

    with open(file_path, "r", encoding="utf-8") as input_file:
        for record in SeqIO.parse(input_file, "fasta"):
            record_no = record_no + 1
            row = translate_record(record_no, record.id, str(record.seq))
            rows.append(row)

    return rows
