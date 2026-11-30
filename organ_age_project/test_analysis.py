
import pandas as pd
from validation_tools import validate_age_data


# 테스트용 정상 데이터 한 행
normal = pd.DataFrame({
    "person_id": ["A"],
    "chronological_age": [40],
    "brain_age": [35],
    "heart_age": [43],
    "liver_age": [39]
})


# TEST 1: 정상 입력
result = validate_age_data(normal)
assert result.loc[0, "brain_age"] == 35
print("PASS 1: Normal input")


# TEST 2: 나이 차이가 정확히 0인 경우
zero_case = normal.copy()
zero_case.loc[0, "brain_age"] = 40

result = validate_age_data(zero_case)
difference = result.loc[0, "brain_age"] - result.loc[0, "chronological_age"]

assert difference == 0
print("PASS 2: Zero age difference")


# TEST 3: 음수 나이 입력
negative_case = normal.copy()
negative_case.loc[0, "chronological_age"] = -5

try:
    validate_age_data(negative_case)
    assert False, "Negative age should be rejected"
except ValueError as error:
    assert "Negative value" in str(error)

print("PASS 3: Negative age rejected")


# TEST 4: 숫자가 아닌 문자 입력
invalid_case = normal.copy()
invalid_case["brain_age"] = "abc"

try:
    validate_age_data(invalid_case)
    assert False, "Invalid text should be rejected"
except ValueError as error:
    assert "Invalid number" in str(error)

print("PASS 4: Invalid text rejected")


# TEST 5: 장기 나이가 비어 있는 경우
missing_case = normal.copy()
missing_case["heart_age"] = float("nan")

result = validate_age_data(missing_case)

assert pd.isna(result.loc[0, "heart_age"])
assert result.loc[0, "brain_age"] == 35
print("PASS 5: Missing organ age preserved")


# TEST 6: 필수 열 누락
missing_column_case = normal.drop(columns=["liver_age"])

try:
    validate_age_data(missing_column_case)
    assert False, "Missing column should be rejected"
except ValueError as error:
    assert "Missing required column" in str(error)

print("PASS 6: Missing column rejected")


# TEST 7: 중복 ID 보존
duplicate_case = pd.concat([normal, normal], ignore_index=True)

result = validate_age_data(duplicate_case)

assert len(result) == 2
assert list(result["person_id"]) == ["A", "A"]
print("PASS 7: Duplicate IDs preserved")


# TEST 8: 분석 결과 CSV 연결 검사
results = pd.read_csv("age_difference_results.csv")

assert len(results) == 3

assert list(results["person_id"]) == ["A", "B", "C"]

assert list(results["brain_age_difference"]) == [-5, 6, -2]
assert list(results["heart_age_difference"]) == [3, 8, -4]
assert list(results["liver_age_difference"]) == [-1, 4, 2]

print("PASS 8: Analysis CSV values and record order")

print("\nAll 8 tests passed.")
