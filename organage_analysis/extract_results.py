import pandas as pd

# 1. organage 전체 예측 결과 불러오기
df = pd.read_csv("organage_results.csv")

# 2. 필수 열 검사
required = {
    "ID", "Age", "Organ",
    "Predicted_Age", "yhat_lowess",
    "AgeGap", "AgeGap_zscored"
}

assert required.issubset(df.columns)

# 3. 뇌, 심장, 간 데이터 추출
target = df[df["Organ"].isin(
    ["Brain", "Heart", "Liver"]
)].copy()

assert len(target) == 600
assert not target.duplicated(["ID", "Organ"]).any()

target.to_csv(
    "brain_heart_liver_results.csv",
    index=False
)

print("Target organ extraction: PASS")

# 4. 실제 나이가 75세인 대상자 선택
age75 = target[target["Age"] == 75].copy()

assert age75["ID"].nunique() == 15

# 5. 대상자별 장기 비교표
comparison = age75.pivot(
    index="ID",
    columns="Organ",
    values="AgeGap_zscored"
)

comparison = comparison[["Brain", "Heart", "Liver"]]

comparison.to_csv("age75_organ_comparison.csv")

print("Age 75 comparison: PASS")

# 6. 장기별 기술통계
summary = age75.groupby("Organ")[
    "AgeGap_zscored"
].agg(["count", "mean", "std", "min", "max"])

summary.to_csv("age75_summary.csv")

print("Summary statistics: PASS")

# 7. 최종 결과 출력
print("\nAge 75 summary:")
print(summary.round(3))

print("\nResult extraction: PASS")
