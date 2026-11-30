# Same Age, Different Aging

**Comparing Chronological Age and Organ-Specific Biological Age**

같은 나이, 다른 노화: 역연령과 장기별 생물학적 나이의 차이 분석

## 1. Project Overview

This project explores a Python workflow for comparing chronological age with estimated biological ages of the brain, heart, and liver.

본 프로젝트는 역연령이 같은 사람들 사이에서 장기별 추정 나이가 어떻게 다르게 나타날 수 있는지 탐구하기 위한 교육용 데이터 분석 프로그램이다.

현재는 실제 연구 참여자의 자료가 아닌 인공 데이터(Synthetic Data)를 이용하여 분석 및 검증 과정을 구현했다.

## 2. Research Question

같은 역연령을 가진 사람들의 뇌, 심장, 간의 추정 생물학적 나이가 서로 다르게 나타나는가?

현재 인공 데이터로는 실제 사람들의 노화 차이에 대한 실증적 결론을 내릴 수 없다. 대신 이를 분석할 수 있는 계산 절차를 구현하고 검증했다.

## 3. Dataset

Input file: `sample_data.csv`

The dataset contains three synthetic records.

Columns:

- `person_id`: Person identifier
- `chronological_age`: Chronological age
- `brain_age`: Estimated brain age
- `heart_age`: Estimated heart age
- `liver_age`: Estimated liver age

All three synthetic records have a chronological age of 40.

## 4. Analysis Method

Simple age difference = Estimated organ age - Chronological age

- Positive value: Estimated organ age exceeds chronological age.
- Negative value: Estimated organ age is below chronological age.
- Zero: The two ages are equal.

Pandas를 이용하여 장기별 단순 나이 차이, 평균, 표본 표준편차를 계산했다.

Matplotlib을 이용하여 개인별 비교 그래프와 장기별 평균·표준편차 그래프를 생성했다.

본 프로젝트의 단순 나이 차이는 선행연구에서 정의한 보정된 Age Gap과 동일하다고 가정하지 않는다.

## 5. Requirements

- Python 3
- pandas
- matplotlib

프로젝트는 Python 3.9 환경에서 실행하여 확인했다.

## 6. How to Run

필요한 라이브러리를 설치한 뒤, 프로젝트 폴더에서 다음 순서로 실행한다.

```bash
python analysis.py
python plot_results.py
python test_analysis.py
```

`analysis.py`는 입력 데이터를 검사하고 나이 차이 및 통계 결과 CSV를 저장한다.

`plot_results.py`는 결과 CSV를 읽어 그래프를 생성한다.

`test_analysis.py`는 입력 처리와 결과 CSV의 일부 기대값을 검사한다. 따라서 `analysis.py` 실행 후 테스트해야 한다.

## 7. Output Files

- `age_difference_results.csv`: Individual organ age differences
- `organ_summary.csv`: Mean and sample standard deviation by organ
- `person_age_difference.png`: Individual age difference chart
- `organ_summary_plot.png`: Mean organ age difference chart

## 8. Verification

The following cases were tested:

1. Normal input
2. Zero age difference
3. Negative age
4. Invalid text input
5. Missing organ age
6. Missing required column
7. Duplicate person IDs
8. Analysis CSV values and record order

All eight tests passed in the recorded execution.

A separate reproduction test generated the CSV and PNG files from the source code and input dataset. The two generated CSV files matched the original CSV files when compared with `diff`.

## 9. Project Documentation

- `research_plan.md`: Research plan
- `prediction.md`: Predictions before execution
- `data_sources.md`: Data sources and limitations
- `ai_audit_record.md`: AI assistance and verification history

## 10. Reference

Oh et al. (2023).

*Organ aging signatures in the plasma proteome track health and disease.*

Nature.

https://doi.org/10.1038/s41586-023-06802-1

## 11. Limitations

The project currently uses only three synthetic records.

It does not predict biological age from protein measurements and does not use the organage package.

No empirical conclusions about aging patterns in actual human participants can be drawn from the current results.

The availability and permitted use of participant-level research data must be assessed before expanding to real-data analysis.
