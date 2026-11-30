# Biology Vibe Coding

프로그래밍기반데이터분석 — 생물학 주제 탐구 및 검증형 바이브 코딩 프로젝트

## Project Overview

이 저장소는 Python과 생성형 AI를 활용하여 생물학적 질문을 분석하고, AI가 제안한 코드를 직접 검증한 학습 결과를 정리한 것이다.

분석 과정에서는 문제 정의, 사전 예측, 코드 구현, 정상·경계·오류 입력 테스트, 회귀 검증과 재현성을 중요하게 다루었다.

## 1. DNA Translation Practice

**Folder:** `biology_practice/`

연구 질문: DNA 염기 하나가 바뀌면 아미노산 서열도 항상 달라질까?

DNA 변이 서열을 번역하여 동의·비동의 변이 및 조기 종결 사례를 비교했다.

Biopython을 활용해 FASTA 서열을 분석하고 CSV 및 그래프를 생성했다.

실습에 사용한 데이터와 검증 기록은 해당 폴더에 포함되어 있다.

## 2. Organ Age Analysis

**Folder:** `organ_age_project/`

연구 질문: 같은 역연령을 가진 사람들의 장기별 추정 생물학적 나이는 어떻게 다를까?

뇌, 심장, 간의 추정 나이와 역연령의 차이를 계산하고 평균·표준편차 및 그래프를 생성했다.

현재 분석에는 실제 연구 참여자의 자료가 아닌 **교육용 인공 데이터 3개 기록**을 사용했다.

따라서 실제 사람들의 장기별 노화 차이에 대한 실증적 결론을 제시하지 않는다.

자세한 분석 방법과 실행 절차는 `organ_age_project/README.md`에 기록했다.

## Execution Environment

- Python 3.9
- Pandas
- Matplotlib
- Biopython

프로젝트별 세부 실행 방법과 사용 라이브러리는 각 폴더의 코드 및 문서를 참고한다.

## AI Assistance and Verification

생성형 AI는 코드 초안 작성, 테스트 설계 및 오류 수정에 활용했다.

실행 결과를 직접 확인하고 수정 전후 결과를 비교했으며, 새 폴더에서 결과를 다시 생성하여 재현성을 검사했다.

## Research Reference

Oh et al. (2023). *Organ aging signatures in the plasma proteome track health and disease.* Nature.

https://doi.org/10.1038/s41586-023-06802-1

이 논문은 장기별 생물학적 노화의 배경을 이해하기 위한 참고문헌이며, 현재 프로그램은 논문의 실제 개인별 자료를 분석한 것이 아니다.
