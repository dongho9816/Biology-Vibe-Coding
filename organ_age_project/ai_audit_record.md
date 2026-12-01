# AI Assistance and Verification Record

## 1. Project Information

**Topic:** Same Age, Different Aging

**Objective:** Compare chronological age with estimated biological ages of the brain, heart, and liver.

**Programming language:** Python

**Libraries:** Pandas, Matplotlib

**AI assistance:** ChatGPT

## 2. Tasks Assigned to AI

ChatGPT의 도움을 받아 다음 작업을 진행했다.

1. 인공 데이터 CSV 구조 설계
2. 장기별 나이 차이 계산 코드 작성
3. 평균 및 표준편차 계산 코드 작성
4. Matplotlib 그래프 생성 코드 작성
5. 입력 검사 함수 작성 및 수정
6. 정상·경계·오류 입력 테스트 코드 작성
7. 재현성 검증 방법 설계

AI가 제안한 코드를 검토하고 MobaXterm의 Python 실행 환경에서 직접 실행했다.

## 3. Analysis Requirements

프로그램이 충족해야 하는 요구사항을 다음과 같이 설정했다.

- 입력 데이터에는 사람 ID, 역연령, 뇌·심장·간의 추정 나이가 있어야 한다.
- 장기별 단순 나이 차이는 추정 장기 나이에서 역연령을 뺀 값으로 계산한다.
- 0과 결측값은 서로 다르게 처리한다.
- 잘못된 숫자나 음수 나이는 거부한다.
- 중복된 사람 ID가 있어도 입력 기록을 임의로 삭제하지 않는다.
- 결과 CSV에 사람별 계산값과 장기별 통계값을 저장한다.
- 그래프에는 데이터가 인공 데이터라는 사실을 표시한다.

## 4. Manual Prediction Before Execution

분석 전 인공 데이터 3명의 장기별 나이 차이를 직접 계산했다.

| Person | Brain | Heart | Liver |
|---|---:|---:|---:|
| A | -5 | +3 | -1 |
| B | +6 | +8 | +4 |
| C | -2 | -4 | +2 |

Python 실행 후 아홉 개 결과가 모두 예상값과 일치하는 것을 확인했다.

## 5. Validation Tests

`test_analysis.py`에서 8개의 테스트를 실행했다.

| Test | Purpose | Result |
|---|---|---|
| 1 | Normal input | PASS |
| 2 | Zero age difference | PASS |
| 3 | Negative age rejected | PASS |
| 4 | Invalid text rejected | PASS |
| 5 | Missing organ age preserved | PASS |
| 6 | Missing required column rejected | PASS |
| 7 | Duplicate IDs preserved | PASS |
| 8 | Analysis CSV values and record order | PASS |

테스트 결과:

`All 8 tests passed.`

## 6. AI Code Review and Revision

### Initial problem

초기 입력 검사 함수에서는 `pd.to_numeric(errors="coerce")`를 사용했다.

이 방식에서는 숫자로 변환할 수 없는 문자 입력과 원래 비어 있던 값을 모두 `NaN`으로 바꾸므로 두 경우를 구분하기 어려웠다.

### Revision

숫자 변환 전에 원래 결측값 여부를 기록하고, 변환 후 새로 발생한 결측값을 잘못된 숫자 입력으로 판단하도록 수정했다.

```python
original_missing = checked[column].isna()

converted = pd.to_numeric(
    checked[column],
    errors="coerce"
)

invalid = converted.isna() & ~original_missing
```

### Verification

수정 후 정상 입력이 여전히 처리되는지 다시 검사했다.

음수, 문자 입력, 결측값, 열 누락 등의 테스트를 실행하여 예상한 동작을 확인했다.

## 7. Regression Verification

기존 분석 코드의 백업 파일을 생성한 후 새로운 검사 함수를 `analysis.py`에 연결했다.

수정 전후의 장기별 나이 차이와 평균·표준편차가 동일한 것을 확인했다.

## 8. Reproducibility Verification

원본 분석 폴더와 별도로 `organ_age_retest` 폴더를 생성했다.

입력 CSV와 Python 코드만 복사한 뒤 다음 순서로 실행했다.

```bash
python analysis.py
python plot_results.py
python test_analysis.py
```

분석 결과 CSV 2개와 그래프 PNG 2개가 생성되었고 테스트 8개가 통과했다.

`diff` 명령어를 이용하여 원본과 재실행한 CSV 2개를 비교했으며 차이가 출력되지 않았다.

따라서 동일한 입력과 실행 환경에서 CSV 결과가 재현됨을 확인했다.

## 9. Limitations

- 현재 분석에는 실제 연구 참여자의 자료가 아닌 교육용 인공 데이터 3개 기록을 사용했다.
- 입력 검사 함수의 모든 잠재적 오류 사례를 테스트한 것은 아니다.
- 생성한 그래프의 파일 존재를 확인했지만 모든 환경에서 동일하게 렌더링되는지 검증하지는 않았다.
- 장기별 생물학적 나이를 직접 예측하는 모델은 구현하지 않았다.
- 실제 사람들의 장기별 노화 차이에 대한 생물학적 결론은 내리지 않았다.

## 10. Final Reflection

생성형 AI가 제안하는 코드가 실행된다는 사실만으로 분석이 정확하다고 판단할 수 없었다.

입력 규칙과 예상값을 먼저 정하고, 정상·경계·오류 사례를 검사한 뒤, 코드 수정 후에도 기존 결과가 유지되는지 확인하는 과정이 중요했다.

이번 프로젝트에서는 AI를 코드 초안 작성과 테스트 설계에 활용하고, 실행 결과를 직접 확인하여 분석 과정의 신뢰성을 높이고자 했다.

## 11. AI Suggestions: Adoption and Rejection

### 11.1. Decision Not to Use organage

AI와 함께 organage 패키지를 이용해 장기별 생물학적 나이를 직접 예측하는 방법을 검토했다.

그러나 실제 단백질 측정 데이터가 준비되지 않았기 때문에 이번 구현에서는 organage를 사용하지 않기로 결정했다.

대신 기존 장기 나이 추정값이 주어졌다고 가정한 인공 데이터로 나이 차이 계산과 검증 기능을 구현했다.

### 11.2. Decision to Use Synthetic Data

선행연구의 개인별 역연령과 장기별 추정 나이가 포함된 분석용 데이터 파일을 확보하지 못했다.

따라서 실제 연구자료를 사용한 것처럼 설명하지 않고, 교육용 인공 데이터 3개 기록을 사용하기로 했다.

이 선택으로 계산 절차는 검증할 수 있었지만 실제 사람들의 노화 차이에 대한 결론은 도출할 수 없었다.

### 11.3. Revision of AI-Generated Validation Code

AI가 처음 제안한 입력 검사 코드는 pd.to_numeric(errors="coerce")를 사용했다.

이 방식은 숫자가 아닌 문자 입력과 원래 결측값을 모두 NaN으로 바꿀 수 있다는 한계가 있었다.

이를 구분할 수 있도록 숫자 변환 전의 결측값을 기록하는 방식으로 코드를 수정했다.

수정 후 정상 입력, 문자 입력, 음수, 결측값 등의 테스트를 실행하여 기대한 동작을 확인했다.

### 11.4. Verification Instead of Blind Acceptance

AI가 제안한 코드를 실행하는 것만으로 정확하다고 판단하지 않았다.

인공 데이터 3명의 장기별 나이 차이 9개를 실행 전에 직접 계산했으며, 실제 Python 결과와 비교했다.

또한 기존 분석 코드의 백업을 만들고 입력 검사 함수를 추가한 뒤에도 이전 결과가 유지되는지 확인했다.

새 작업 폴더에서 결과 CSV와 그래프를 재생성하고 원본 CSV와 비교하여 재현성을 검사했다.

### 11.5. Remaining Limitations

현재 테스트는 대표적인 정상·경계·오류 입력을 확인하지만 모든 가능한 데이터 오류를 포괄하지 않는다.

또한 AI가 작성한 코드의 계산 정확성과 실제 연구 데이터의 생물학적 타당성은 서로 다른 문제이다.

실제 연구 데이터 분석을 수행하기 전에는 데이터 접근 조건, 모델의 출력 정의, Age Gap의 보정 방법을 별도로 확인해야 한다.
