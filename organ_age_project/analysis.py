from validation_tools import validate_age_data
import pandas as pd

# CSV 파일을 읽어서 표 형태의 데이터로 저장
data = pd.read_csv("sample_data.csv")
data = validate_age_data(data)

# 읽은 데이터 출력
print(data)

# 사람 수 확인
print("Number of people:", len(data))

# 열 이름 확인
print("Columns:", list(data.columns))

# 장기별 단순 나이 차이 계산
data["brain_age_difference"] = data["brain_age"] - data["chronological_age"]
data["heart_age_difference"] = data["heart_age"] - data["chronological_age"]
data["liver_age_difference"] = data["liver_age"] - data["chronological_age"]

# 계산 결과 확인
print("\nAge difference results:")
print(data[[
    "person_id",
    "brain_age_difference",
    "heart_age_difference",
    "liver_age_difference"
]])


# 분석 결과를 CSV 파일로 저장
output_columns = [
    "person_id",
    "chronological_age",
    "brain_age",
    "heart_age",
    "liver_age",
    "brain_age_difference",
    "heart_age_difference",
    "liver_age_difference"
]

data[output_columns].to_csv(
    "age_difference_results.csv",
    index=False
)

print("\nSaved age_difference_results.csv")

# 장기별 나이 차이의 평균과 표준편차 계산
summary = data[[
    "brain_age_difference",
    "heart_age_difference",
    "liver_age_difference"
]].agg(["mean", "std"])

print("\nOrgan age difference summary:")
print(summary)

# 요약 통계를 CSV로 저장
summary.to_csv("organ_summary.csv")

print("\nSaved organ_summary.csv")
