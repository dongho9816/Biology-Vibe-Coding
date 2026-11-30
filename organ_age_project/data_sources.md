# Data Sources and Limitations

## 1. Research Topic

Same Age, Different Aging: Comparing Chronological Age and Organ-Specific Biological Age

같은 나이, 다른 노화: 역연령과 장기별 생물학적 나이의 차이 분석

## 2. Primary Research Reference

Oh et al. (2023).

Organ aging signatures in the plasma proteome track health and disease.

Nature.

https://doi.org/10.1038/s41586-023-06802-1

이 연구는 혈장 단백질 데이터를 이용하여 사람의 장기별 노화 특성을 분석한 선행연구이다.

## 3. Dataset Used in This Project

**Dataset:** sample_data.csv

**Data type:** Synthetic educational data

**Number of records:** 3

**Chronological age:** 40 years for all records

**Target organs:** Brain, Heart, Liver

이번 Python 분석에 사용한 데이터는 학습과 프로그램 검증을 위해 직접 구성한 인공 데이터이다.

실제 연구 참여자나 환자의 데이터를 사용하지 않았다.

## 4. Data Analysis Method

Python의 Pandas를 이용하여 장기별 추정 나이와 역연령의 단순 차이를 계산했다.

Simple age difference = Estimated organ age - Chronological age

장기별 평균과 표본 표준편차를 계산하고 Matplotlib을 통해 결과를 시각화했다.

본 분석에서 계산한 단순 나이 차이는 선행연구에서 사용하는 보정된 Age Gap과 동일한 지표라고 가정하지 않는다.

## 5. Use of organage

이번 과제에서는 organage 패키지를 사용하지 않았다.

새로운 노화 예측 모델을 학습하거나 단백질 측정값으로 장기 나이를 직접 예측하지 않았다.

## 6. Availability of Real Research Data

참고 논문에서 분석한 개인별 역연령 및 뇌·심장·간의 장기 나이 추정값이 포함된 공개 데이터 파일은 현재 프로젝트에서 확보하지 못했다.

따라서 선행연구의 실제 사람들을 대상으로 한 개인별 분석 결과를 재현했다고 주장하지 않는다.

## 7. Limitations

1. 인공 데이터 3개 기록만 사용했으므로 실제 인구집단에 관한 통계적 결론을 도출할 수 없다.
2. 생물학적 나이는 통계적 모델에 의해 추정되는 값이며 실제 장기의 건강 상태를 직접 진단하는 값이 아니다.
3. 현재 분석은 기존 장기 나이 추정값이 주어졌다고 가정하고 단순 나이 차이를 계산한다.
4. 실제 단백질 측정 데이터나 장기 나이 예측 모델의 정확성은 평가하지 않았다.
5. 실제 연구 데이터로 분석을 확장하려면 데이터 접근 권한, 변수의 의미, Age Gap의 계산 정의를 별도로 확인해야 한다.

## 8. Conclusion

이번 프로젝트는 장기별 생물학적 나이 연구에서 사용할 수 있는 기본 데이터 분석 절차를 구현하고 검증하는 것을 목적으로 한다.

인공 데이터에서 나이 차이, 평균, 표준편차를 계산하고 정상·경계·오류 입력과 재현성을 검증했다.

실제 사람들의 장기별 노화 차이에 대한 실증적 결론은 이번 분석으로 확인하지 못했다.
