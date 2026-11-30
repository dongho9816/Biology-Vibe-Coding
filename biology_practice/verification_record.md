# DNA Translation Verification Record

## 1. Research Question

DNA 염기 하나가 바뀌면 아미노산 서열도 항상 달라질까?

## 2. Prediction vs. Actual Results

| Sequence | Initial Prediction | Actual Result | Length (aa) | Match |
|---|---|---|---|---|
| seq_ref | MEFPAWK | MEFPAWK | 7 | Yes |
| seq_a | MEFPAWK | MEFPAWK | 7 | Yes |
| seq_b | MEFPAWK | MEYPAWK | 7 | No |
| seq_c | MEFPA | MEFPA | 5 | Yes |

## 3. Analysis of the Difference

seq_b는 최초 예상과 실제 결과가 달랐다. 처음에는 아미노산 서열이 기준 서열과 같을 것으로 예상했으나, 실행 결과 세 번째 아미노산이 F에서 Y로 변경됐다.

그 이유는 세 번째 코돈이 TTT에서 TAT로 바뀌었기 때문이다. 표준 유전암호표에서 TTT는 페닐알라닌(F), TAT는 타이로신(Y)을 지정한다.

반면 seq_a에서는 GAA가 GAG로 바뀌었지만 두 코돈 모두 글루탐산(E)을 지정하므로 아미노산 서열이 같았다.

seq_c에서는 TGG가 TAG로 바뀌어 조기 종결 코돈이 발생했고, 번역된 펩타이드의 길이가 7 aa에서 5 aa로 감소했다.

## 4. Tests Performed

실제 `python test_translation.py`를 실행하여 다음 검사를 통과했다.

- 정상 DNA 번역 검사
- 소문자 및 공백 정규화 검사
- 최소 정상 입력 검사
- 조기 종결 코돈 검사
- 잘못된 입력 5종 검사
- 여러 줄 FASTA 및 중복 ID 보존 검사
- FASTA에서 CSV로의 연결 검사
- 기본 DNA 네 개의 CSV 결과 검사

모든 자동 테스트에서 PASS 메시지를 확인했다.

## 5. Biological Interpretation

이번 교육용 인공 DNA 데이터에서는 단일 염기 치환이 아미노산 서열을 변화시키지 않는 경우, 다른 아미노산으로 변화시키는 경우, 조기 종결을 발생시키는 경우가 모두 확인됐다.

따라서 DNA 염기 하나가 바뀐다고 해서 아미노산 서열이 반드시 달라지는 것은 아니다.

## 6. Limitations

이번 분석은 교육용 인공 DNA 서열에 표준 유전암호표를 적용한 계산 결과이다.

실제 세포에서 단백질이 어떻게 발현되는지, 단백질 구조나 기능이 변화하는지, 질병과 어떤 관련이 있는지는 확인하지 않았다.

## 7. References

- Biology_Vibe_Coding_Self_Study_Guide.docx, 교수 제공 자습 안내서
- NCBI, The Genetic Codes
- Biopython, 공식 문서

## 8. AI Collaboration Record

AI의 도움을 받아 Biopython 함수의 역할,  그래프 생성 방법, 테스트 코드의 의미를 학습했다.

기존 Biopython의 번역 기능을 재사용하고, DNA 입력 검사와 결과 저장 단계를 별도 함수와 스크립트로 연결했다.

최초 예상과 실제 결과가 다른 seq_b의 경우 예상값을 수정하지 않고 유전암호표를 바탕으로 차이를 분석했다.

실행하지 않은 검사는 통과한 것으로 기록하지 않는다.

## 9. Graph Verification

생성된 `length_plot.png`를 직접 열어 확인했다.

- seq_ref: 7 aa
- seq_a: 7 aa
- seq_b: 7 aa
- seq_c: 5 aa

그래프의 네 막대 높이가 `summary.csv`에 기록된 아미노산 길이와 모두 일치했다.

다만 그래프는 아미노산의 길이만 나타내기 때문에 아미노산 서열 자체의 차이는 확인할 수 없다. 실제로 seq_ref와 seq_b는 길이가 7 aa로 같지만, 아미노산 서열은 각각 MEFPAWK와 MEYPAWK로 다르다.

**검증 결과: PASS (CSV와 그래프 일치)**

## 10. Reproducibility Verification

기존 실습 폴더와 별도로 `biology_retest` 폴더를 만들고, 입력 FASTA 파일과 Python 코드 4개만 복사했다. 기존 CSV와 PNG 결과 파일은 복사하지 않았다.

새 작업 폴더에서 다음 명령어를 순서대로 실행했다.

1. `python run_analysis.py`
2. `python plot_results.py`
3. `python test_translation.py`

실행 결과, 4개의 DNA 레코드를 처리한 `summary.csv`와 `length_plot.png`가 새로 생성됐다.

정상 입력, 정규화, 최소 입력, 오류 입력, 중복 ID, FASTA 및 CSV 연결 검사가 모두 통과했다.

`diff ../biology_practice/summary.csv summary.csv` 명령어로 원본과 재실행 결과를 비교했으며, 차이가 출력되지 않았다. 따라서 두 CSV 파일의 내용이 동일함을 확인했다.

**Reproducibility Test: PASS**

