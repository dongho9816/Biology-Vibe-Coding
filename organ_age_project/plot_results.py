
import pandas as pd
import matplotlib.pyplot as plt

# 1. 분석 결과 CSV 읽기
data = pd.read_csv("age_difference_results.csv")

# 2. 사람별 장기 나이 차이 그래프
plot_data = data.set_index("person_id")[[
    "brain_age_difference",
    "heart_age_difference",
    "liver_age_difference"
]]

plot_data.columns = ["Brain", "Heart", "Liver"]

plot_data.plot(kind="bar", figsize=(8, 5))

plt.title("Organ Age Differences by Person (Synthetic Data)")
plt.xlabel("Person (Chronological Age: 40)")
plt.ylabel("Simple Age Difference (Years)")
plt.axhline(0, color="black", linewidth=0.8)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("person_age_difference.png", dpi=180)
plt.close()

print("Saved person_age_difference.png")


# 3. 장기별 평균과 표준편차 CSV 읽기
summary = pd.read_csv("organ_summary.csv", index_col=0)

organs = ["Brain", "Heart", "Liver"]

means = summary.loc["mean"].tolist()
stds = summary.loc["std"].tolist()

# 4. 평균 및 표준편차 그래프
plt.figure(figsize=(7, 5))

plt.bar(organs, means, yerr=stds, capsize=5)

plt.title("Mean Organ Age Differences (Synthetic Data)")
plt.xlabel("Organ")
plt.ylabel("Mean Simple Age Difference (Years)")
plt.axhline(0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig("organ_summary_plot.png", dpi=180)
plt.close()

print("Saved organ_summary_plot.png")
