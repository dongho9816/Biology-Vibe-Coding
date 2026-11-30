
import pandas as pd


def validate_age_data(data):
    required_columns = [
        "person_id",
        "chronological_age",
        "brain_age",
        "heart_age",
        "liver_age"
    ]

    # 1. 필수 열 검사
    for column in required_columns:
        if column not in data.columns:
            raise ValueError("Missing required column: " + column)

    # 원본 데이터 보존
    checked = data.copy()

    age_columns = [
        "chronological_age",
        "brain_age",
        "heart_age",
        "liver_age"
    ]

    # 2. 숫자 변환 전의 결측값을 기억
    for column in age_columns:
        original_missing = checked[column].isna()

        converted = pd.to_numeric(
            checked[column],
            errors="coerce"
        )

        # 원래 값이 있었는데 숫자로 바뀌지 않았다면 오류
        invalid = converted.isna() & ~original_missing

        if invalid.any():
            raise ValueError("Invalid number in " + column)

        checked[column] = converted

    # 3. 사람 ID 검사
    if checked["person_id"].isna().any():
        raise ValueError("Missing person_id")

    # 4. 역연령 결측값 검사
    if checked["chronological_age"].isna().any():
        raise ValueError("Missing chronological_age")

    # 5. 음수 검사
    for column in age_columns:
        if (checked[column] < 0).any():
            raise ValueError("Negative value in " + column)

    return checked

