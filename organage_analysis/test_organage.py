import pandas as pd

# 1. 분석 결과 불러오기
all_results = pd.read_csv("organage_results.csv")
target = pd.read_csv("brain_heart_liver_results.csv")

# TEST 1: 전체 결과 개수
assert len(all_results) == 5000
print("TEST 1: PASS")

# TEST 2: 뇌·심장·간 결과 개수
assert len(target) == 600
assert set(target["Organ"]) == {"Brain", "Heart", "Liver"}
print("TEST 2: PASS")

# TEST 3: 75세 대상자 수
age75 = target[target["Age"] == 75]

assert age75["ID"].nunique() == 15
print("TEST 3: PASS")

# TEST 4: 모든 대상자에게 세 장기의 결과가 있는지
organ_counts = age75.groupby("ID")["Organ"].nunique()

assert (organ_counts == 3).all()
assert not age75.duplicated(["ID", "Organ"]).any()
print("TEST 4: PASS")

# TEST 5: Age Gap 계산 검증
calculated_gap = (
    target["Predicted_Age"] - target["yhat_lowess"]
)

assert (
    abs(calculated_gap - target["AgeGap"]) < 1e-6
).all()

print("TEST 5: PASS")

print("All organage tests: PASS")
