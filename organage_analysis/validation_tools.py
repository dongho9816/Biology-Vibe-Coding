import numpy as np
import pandas as pd


def validate_input(md_hot, df_prot):
    """
    OrganAge 모델 실행 전 입력 데이터를 검사한다.

    md_hot: Age, Sex_F 열을 포함한 메타데이터
    df_prot: 단백질 측정값 데이터

    반환값:
        모든 검사를 통과하면 True

    오류:
        입력 조건을 만족하지 않으면 ValueError
    """

    # 1. 데이터프레임인지 확인
    if not isinstance(md_hot, pd.DataFrame):
        raise ValueError("Metadata must be a DataFrame")

    if not isinstance(df_prot, pd.DataFrame):
        raise ValueError("Protein data must be a DataFrame")

    # 2. 빈 데이터 검사
    if md_hot.empty or df_prot.empty:
        raise ValueError("Input data must not be empty")

    # 3. ID 중복 검사
    if not md_hot.index.is_unique:
        raise ValueError("Duplicate metadata IDs")

    if not df_prot.index.is_unique:
        raise ValueError("Duplicate protein IDs")

    # 4. ID와 순서 일치 검사
    if not md_hot.index.equals(df_prot.index):
        raise ValueError("Metadata and protein IDs do not match")

    # 5. 필수 열 검사
    required_columns = {"Age", "Sex_F"}

    if not required_columns.issubset(md_hot.columns):
        raise ValueError("Missing required metadata columns")

    # 6. 나이 검사
    if not pd.api.types.is_numeric_dtype(md_hot["Age"]):
        raise ValueError("Age must be numeric")

    if not np.isfinite(md_hot["Age"].to_numpy()).all():
        raise ValueError("Age contains missing or infinite values")

    if (md_hot["Age"] < 0).any():
        raise ValueError("Age must not be negative")

    # 7. 성별 검사
    if not md_hot["Sex_F"].isin([0, 1]).all():
        raise ValueError("Sex_F must be 0 or 1")

    # 8. 단백질 데이터 형식 검사
    for column in df_prot.columns:
        if not pd.api.types.is_numeric_dtype(df_prot[column]):
            raise ValueError("Protein values must be numeric")

    # 9. 단백질 결측값 및 무한대 검사
    if not np.isfinite(df_prot.to_numpy()).all():
        raise ValueError("Protein data contains invalid values")

    # 10. 단백질 양수 검사
    if not (df_prot > 0).all().all():
        raise ValueError("Protein values must be positive")

    return True
