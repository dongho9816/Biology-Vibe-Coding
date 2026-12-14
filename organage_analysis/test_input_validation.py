import pandas as pd
from validation_tools import validate_input


# 정상 입력 데이터
metadata = pd.DataFrame(
    {
        "Age": [40, 50],
        "Sex_F": [0, 1]
    },
    index=["A", "B"]
)

proteins = pd.DataFrame(
    {
        "Protein_1": [100.0, 200.0],
        "Protein_2": [150.0, 250.0]
    },
    index=["A", "B"]
)


def expect_error(name, md, prot):
    """ValueError가 발생해야 통과하는 검사"""

    try:
        validate_input(md, prot)

    except ValueError:
        print(name + ": PASS")
        return

    raise AssertionError(name + ": FAIL")


# TEST 1: 정상 입력
assert validate_input(metadata, proteins) is True
print("TEST 1 (Normal input): PASS")


# TEST 2: 경계 입력 - 나이 0
md_zero = metadata.copy()
md_zero.loc["A", "Age"] = 0

assert validate_input(md_zero, proteins) is True
print("TEST 2 (Age zero): PASS")


# TEST 3: 오류 입력 - 중복 ID
md_duplicate = metadata.copy()
md_duplicate.index = ["A", "A"]

expect_error(
    "TEST 3 (Duplicate ID)",
    md_duplicate,
    proteins
)


# TEST 4: 오류 입력 - 문자열 나이
md_invalid_age = metadata.copy()
md_invalid_age["Age"] = md_invalid_age["Age"].astype(object)
md_invalid_age.loc["A", "Age"] = "abc"

expect_error(
    "TEST 4 (Invalid age)",
    md_invalid_age,
    proteins
)


# TEST 5: 오류 입력 - 음수 나이
md_negative = metadata.copy()
md_negative.loc["A", "Age"] = -1

expect_error(
    "TEST 5 (Negative age)",
    md_negative,
    proteins
)


# TEST 6: 오류 입력 - 단백질 결측값
prot_missing = proteins.copy()
prot_missing.loc["A", "Protein_1"] = float("nan")

expect_error(
    "TEST 6 (Missing protein)",
    metadata,
    prot_missing
)


# TEST 7: 오류 입력 - 단백질 값 0
prot_zero = proteins.copy()
prot_zero.loc["A", "Protein_1"] = 0

expect_error(
    "TEST 7 (Zero protein)",
    metadata,
    prot_zero
)


print("All input validation tests: PASS")
