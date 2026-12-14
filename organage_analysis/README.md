# OrganAge: 같은 나이, 다른 노화

## 1. 연구 목적

본 프로젝트는 같은 역연령(Chronological Age)을 가진 대상자라도 장기별 생물학적 나이 추정 결과가 다르게 나타나는지 탐색하는 것을 목적으로 한다.

특히 뇌(Brain), 심장(Heart), 간(Liver)의 장기별 노화 지표를 비교한다.

## 2. 연구 배경

역연령은 출생 이후 경과한 시간을 의미한다. 반면 생물학적 나이는 생체 데이터를 바탕으로 생물학적 상태를 추정하는 개념이다.

본 프로젝트에서는 Oh et al.(2023)의 연구를 바탕으로 개발된 Python 패키지 `organage`를 활용하였다.

- 연구 논문: https://doi.org/10.1038/s41586-023-06802-1
- 공식 GitHub: https://github.com/hamiltonoh/organage

## 3. 데이터 및 분석 환경

### 데이터

공식 organage GitHub 저장소에서 제공하는 예제 데이터를 사용하였다.

- `md_hot.csv`: 나이 및 성별 메타데이터
- `df_prot.csv`: 단백질 측정값을 포함하는 예제 데이터

총 200개 샘플에 대해 분석을 수행하였다.

예제 데이터의 생성 방식 및 실제 측정 데이터 여부는 독립적으로 확인하지 못했다. 따라서 결과를 실제 임상 집단의 특성으로 일반화하지 않는다.

### 분석 환경

- Python 3.9.18
- organage 1.0.0
- scikit-learn 1.0.2
- NumPy 1.26.4
- Pandas 2.3.3
- Matplotlib 3.9.4

## 4. 분석 방법

분석은 다음 순서로 진행하였다.

1. 공식 예제 데이터 확보
2. 메타데이터와 단백질 데이터 불러오기
3. 입력 데이터 구조 및 값 검증
4. organage 모델 객체 생성
5. 단백질 데이터 정규화
6. 장기별 생물학적 나이 예측
7. 뇌·심장·간 결과 추출
8. 역연령이 75세인 대상자 선정
9. 표준화 Age Gap 비교 및 시각화
10. 결과 검증과 재현성 확인

본 프로젝트에서 사용한 모델의 Age Gap은 다음과 같이 계산된다.

AgeGap = Predicted_Age - yhat_lowess

또한 장기별 비교를 위해 `AgeGap_zscored`를 사용하였다.

표준화 Age Gap은 나이 차이를 연 단위로 나타낸 값이 아니라 표준화된 점수이다.

## 5. 분석 결과

### 전체 결과

- 분석 샘플: 200개
- 전체 예측 결과: 5,000행
- 뇌·심장·간 분석 결과: 600행
- 75세 대상자: 15명

### 75세 대상자의 장기별 비교

| 장기 | 평균 표준화 Age Gap | 표준편차 |
|---|---:|---:|
| Brain | -0.438 | 1.251 |
| Heart | -0.045 | 1.228 |
| Liver | -0.637 | 1.175 |

15명의 대상자 사이에서 장기별 표준화 Age Gap이 다르게 나타났다.

### 개인별 비교 사례

ID 168의 결과는 다음과 같다.

| 장기 | 표준화 Age Gap |
|---|---:|
| Brain | +1.50 |
| Heart | +0.32 |
| Liver | -0.93 |

이는 동일한 대상자에서도 장기에 따라 모델이 계산한 노화 지표가 서로 다르게 나타날 수 있음을 보여준다.

단, 예제 데이터에서 관찰된 차이가 실제 생물학적 노화 차이를 입증하는 것은 아니다.

## 6. 시각화 결과

- `age75_organ_comparison.png`: 75세 대상자 15명의 장기별 표준화 Age Gap 비교
- `individual_organ_comparison.png`: ID 168의 뇌·심장·간 비교

## 7. 검증 및 재현성

다음 사항을 검증하였다.

- 전체 결과 5,000행 확인
- 뇌·심장·간 결과 600행 확인
- 75세 대상자 15명 확인
- 대상자별 세 장기 데이터 존재 및 중복 여부 확인
- Age Gap 계산 결과 일치 여부 확인

총 5개 테스트를 통과하였다.

또한 별도의 작업 폴더에서 동일한 입력 파일과 코드로 모델을 재실행하였다.

재실행한 `organage_results.csv`를 기존 결과 파일과 `diff`로 비교한 결과 내용이 일치하였다.

이 재현성 검증은 동일한 서버와 Python 환경에서 수행되었다.

## 8. 실행 방법

### 추가 입력 검증 및 회귀 테스트

기존 분석의 입력 검증 기능을 `validation_tools.py`의 `validate_input()` 함수로 분리하였다.

이 함수는 메타데이터와 단백질 데이터의 형식, ID 중복 여부, 필수 열, 값의 유효성을 검사한다. 유효하지 않은 입력은 `ValueError`를 발생시키도록 작성하였다.

추가로 `test_input_validation.py`를 작성하여 다음 7개 사례를 검증하였다.

| 입력 유형 | 검증 사례 | 결과 |
|---|---|---|
| 정상 | 올바른 입력 데이터 | PASS |
| 경계 | 나이 0 | PASS |
| 오류 | 중복 ID | PASS |
| 오류 | 문자열 나이 | PASS |
| 오류 | 음수 나이 | PASS |
| 오류 | 단백질 결측값 | PASS |
| 오류 | 단백질 값 0 | PASS |

기존 결과 검증 5개와 추가 입력 검증 7개를 합쳐 총 12개 테스트를 통과하였다.

`run_organage.py`에 새로운 검증 함수를 연결한 후 모델을 다시 실행하였다. 수정 전 결과와 수정 후 결과를 `diff` 명령어로 비교한 결과 두 CSV 파일의 내용이 일치하였다.

이를 통해 입력 검증 기능을 수정한 뒤에도 기존 분석 결과가 유지됨을 확인하였다.

단, 단백질 측정값이 0보다 커야 한다는 조건은 본 프로젝트에서 사용한 입력 검증 정책이며, OrganAge의 모든 가능한 입력 데이터에 적용되는 일반적 조건으로 확정한 것은 아니다.

### 8.1 분석 환경 준비

Python 3.9 가상환경을 생성하고 활성화한다.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

필요한 라이브러리를 설치한다.

```bash
python -m pip install "organage==1.0.0" "numpy==1.26.4" "matplotlib==3.9.4" "pandas==2.3.3"
```

### 8.2 공식 예제 데이터 다운로드

공식 organage GitHub 저장소에서 제공하는 예제 데이터를 다운로드한다.

```bash
mkdir -p example_data

curl -fL -o example_data/md_hot.csv https://raw.githubusercontent.com/hamiltonoh/organage/main/tests/md_hot.csv

curl -fL -o example_data/df_prot.csv https://raw.githubusercontent.com/hamiltonoh/organage/main/tests/df_prot.csv
```

### 8.3 분석 실행

다음 명령어를 순서대로 실행한다.

```bash
python run_organage.py
python extract_results.py
python plot_organage.py
python test_organage.py
python test_input_validation.py
```

### 8.4 결과 확인

분석을 정상적으로 완료하면 다음 파일들이 생성된다.

- `organage_results.csv`: 전체 장기 나이 예측 결과
- `brain_heart_liver_results.csv`: 뇌·심장·간 분석 결과
- `age75_organ_comparison.csv`: 75세 대상자 비교표
- `age75_summary.csv`: 75세 대상자의 장기별 기술통계
- `age75_organ_comparison.png`: 75세 대상자 15명 비교 그래프
- `individual_organ_comparison.png`: ID 168 장기별 비교 그래프

공식 예제 입력 데이터는 GitHub 저장소에 포함하지 않으며, 위 다운로드 명령어로 별도 확보한다.


## 9. 연구의 한계

첫째, 공식 예제 데이터의 생성 방식과 실제 측정 여부를 독립적으로 확인하지 못했다.

둘째, 75세 대상자 15명의 결과를 중심으로 비교했으므로 일반적인 인구집단으로 확대 해석할 수 없다.

셋째, 기술통계와 시각화만 수행했으며 장기별 평균 차이에 대한 통계적 유의성 검정은 수행하지 않았다.

넷째, 모델의 예측값은 임상적 진단 결과가 아니며 개인의 질병 여부를 판단하는 데 사용할 수 없다.

다섯째, 분석 결과의 재현성은 확인했으나 모델 자체의 임상적 타당성을 독립적으로 검증한 것은 아니다.

## 10. 참고자료

Oh, H. S.-H., et al. (2023). Organ aging signatures in the plasma proteome track health and disease. *Nature*. https://doi.org/10.1038/s41586-023-06802-1

OrganAge GitHub Repository: https://github.com/hamiltonoh/organage
