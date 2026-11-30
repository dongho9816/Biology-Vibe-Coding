
import csv
import matplotlib.pyplot as plt

labels = []
lengths = []

with open("summary.csv", "r", encoding="utf-8", newline="") as input_file:
    for row in csv.DictReader(input_file):
        if row["status"] == "ok":
            labels.append(row["record_no"] + "_" + row["sequence_id"])
            lengths.append(int(row["aa_length"]))

if len(labels) > 0:
    plt.figure(figsize=(7, 4))
    plt.bar(labels, lengths, color="#386A8A")
    plt.xlabel("Record number and sequence ID")
    plt.ylabel("Peptide length (aa)")
    plt.title("Synthetic translation model")
    plt.ylim(bottom=0)
    plt.tight_layout()
    plt.savefig("length_plot.png", dpi=180)
    plt.close()
    print("Saved length_plot.png")
else:
    print("No valid rows; no plot was created.")
