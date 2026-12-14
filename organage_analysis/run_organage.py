import pandas as pd
from organage import OrganAge

# 1. 데이터 불러오기
md_hot = pd.read_csv("example_data/md_hot.csv")
df_prot = pd.read_csv("example_data/df_prot.csv")

# 2. ID를 행 인덱스로 설정
md_hot = md_hot.set_index("ID")
df_prot = df_prot.set_index("ID")

# 3. 입력 데이터 검사
print("Metadata shape:", md_hot.shape)
print("Protein data shape:", df_prot.shape)

assert md_hot.index.is_unique
assert df_prot.index.is_unique
assert md_hot.index.equals(df_prot.index)
assert {"Age", "Sex_F"}.issubset(md_hot.columns)
assert (df_prot > 0).all().all()

print("Input validation: PASS")

# 4. 모델 객체 생성
model = OrganAge.CreateOrganAgeObject()

# 5. 데이터 입력
model.add_data(md_hot, df_prot)

# 6. 단백질 데이터 정규화
model.normalize(assay_version="v4.1")

# 7. 장기별 생물학적 나이 예측
results = model.estimate_organ_ages()

# 8. 결과 저장
results.to_csv("organage_results.csv")

print("Organage analysis: PASS")
print("Result shape:", results.shape)
print(results.head())
