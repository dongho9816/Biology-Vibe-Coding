# Same Age, Different Aging

## 1. Research Topic

같은 나이, 다른 노화: 역연령과 장기별 생물학적 나이의 차이 분석

## 2. Research Question

역연령이 같은 사람이라도 뇌, 심장, 간의 생물학적 나이 추정값에는 차이가 나타날까?

## 3. Background

역연령(Chronological Age)은 태어난 이후 경과한 시간을 의미한다.

생물학적 나이(Biological Age)는 생물학적 지표를 바탕으로 추정한 노화 상태를 나타내는 개념이다.

장기별 생물학적 나이는 특정 장기와 관련된 생물학적 지표를 이용해 추정한 나이이다. 이는 장기의 실제 나이를 직접 측정한 값이 아니라 통계적 모델의 예측 결과이다.

## 4. Initial Hypothesis

역연령이 같은 사람이라도 장기별 생물학적 나이 추정값에는 차이가 있을 것으로 예상한다.

또한 한 사람의 뇌, 심장, 간이 모두 동일한 노화 양상을 나타내지는 않을 것으로 예상한다.

이는 분석 전에 설정한 가설이며, 실제 연구 데이터의 분석 결과는 아직 확인하지 않았다.

## 5. Analysis Plan

- Research subjects: Humans
- Target organs: Brain, Heart, Liver
- Organage: Not used
- Programming language: Python
- Libraries: Pandas, Matplotlib
- Data: Existing organ-age estimates or age-gap values from published research, if accessible

## 6. Planned Analysis

1. 공개된 연구 데이터의 출처와 이용 조건을 확인한다.
2. 데이터를 CSV 파일로 읽는다.
3. 결측값과 잘못된 입력을 검사한다.
4. 같은 역연령의 사람들 사이에서 장기별 추정값을 비교한다.
5. 장기별 분포와 개인차를 표와 그래프로 나타낸다.
6. 작은 인공 데이터의 손 계산 결과와 Python 실행 결과를 비교한다.
7. 정상·경계·오류 입력 및 파일 연결 테스트를 수행한다.

## 7. Important Limitations

장기별 생물학적 나이는 예측 모델에 기반한 추정값이며 실제 장기의 건강 상태나 질병을 확정적으로 진단하는 값이 아니다.

연구에서 제공하는 보정된 Age Gap과 단순한 나이 차이는 동일한 지표로 간주하지 않는다.

실제 개인별 공개 데이터를 확보하지 못하면 인공 데이터 분석과 문헌의 집계 결과를 명확히 구분한다.

## 8. Primary Reference

Oh et al. (2023).
Organ aging signatures in the plasma proteome track health and disease.
Nature.
https://doi.org/10.1038/s41586-023-06802-1
