import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

# 1. 분석 결과 불러오기
df = pd.read_csv("brain_heart_liver_results.csv")

# 2. 75세 대상자 선택
age75 = df[df["Age"] == 75].copy()

# 3. 장기별 표준화 Age Gap 비교표
comparison = age75.pivot(
    index="ID",
    columns="Organ",
    values="AgeGap_zscored"
)

comparison = comparison[["Brain", "Heart", "Liver"]]

# 4. 그래프 A: 75세 대상자 15명 비교
ax = comparison.plot(
    kind="bar",
    figsize=(14, 6),
    width=0.8
)

ax.set_title("Organ-specific Age Gap Comparison at Age 75")
ax.set_xlabel("Participant ID")
ax.set_ylabel("Standardized Age Gap (Z-score)")

plt.axhline(0, color="black", linewidth=0.8)
plt.xticks(rotation=0)
plt.legend(title="Organ")
plt.tight_layout()

plt.savefig("age75_organ_comparison.png", dpi=300)
plt.close()

# 5. 그래프 B: ID 168의 장기별 비교
person = comparison.loc[168]

ax = person.plot(
    kind="bar",
    figsize=(7, 5)
)

ax.set_title("Organ-specific Age Gap: Participant 168 (Age 75)")
ax.set_xlabel("Organ")
ax.set_ylabel("Standardized Age Gap (Z-score)")

plt.axhline(0, color="black", linewidth=0.8)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("individual_organ_comparison.png", dpi=300)
plt.close()

print("Graph generation: PASS")
