# Organ Age Analysis - Prediction

## Research Question

같은 역연령을 가진 사람들의 장기별 생물학적
나이 추정값에는 차이가 있을까?

## Data

sample_data.csv

교육용 인공 데이터 3명 (모두 40세)

## Calculation

Simple age difference = Estimated organ age - Chronological age

## Expected Results Before Running Python

| Person | Brain | Heart | Liver |
|---|---:|---:|---:|
| A | -5 | +3 | -1 |
| B | +6 | +8 | +4 |
| C | -2 | -4 | +2 |

Unit: years

## Initial Interpretation

인공 데이터에서는 역연령이 같아도
장기별 추정 나이에 차이가 나타난다.

이것은 인공 데이터의 계산 결과에 대한 예상이며,
실제 사람에게서 같은 차이가 나타난다는 증거는 아니다.

## Verification Plan

1. Python으로 CSV 파일을 읽는다.
2. 장기별 나이 차이를 계산한다.
3. 손 계산한 9개 결과와 비교한다.
4. 잘못된 입력과 결측값을 검사한다.
5. 결과 CSV와 그래프를 비교한다.
