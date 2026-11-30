# DNA Translation Prediction

## 1. Research Question

Does a single DNA base substitution always change the amino acid sequence?

DNA 염기 하나가 바뀌면 아미노산 서열도 항상 달라질까?

## 2. My Predictions Before Running Python

| Sequence | Predicted peptide | Length (aa) |
|---|---|---|
| seq_ref | MEFPAWK | 7 |
| seq_a | MEFPAWK | 7 |
| seq_b | MEFPAWK | 7 |
| seq_c | MEFPA | 5 |

## 3. Initial Reasoning

- **seq_ref:** 기준 DNA 서열이다.
- **seq_a:** 염기가 하나 바뀌었지만 아미노산 서열은 기준 서열과 같을 것으로 예상했다.
- **seq_b:** 염기가 하나 바뀌었지만 아미노산 서열은 기준 서열과 같을 것으로 예상했다.
- **seq_c:** 염기 변화로 종결 코돈이 생겨 아미노산 서열이 짧아질 것으로 예상했다.

## 4. Initial Hypothesis

DNA 염기 하나가 바뀐다고 해서 아미노산 서열이 항상 달라지는 것은 아닐 것으로 예상했다. 일부 염기 변화는 아미노산 서열에 영향을 주지 않지만, 종결 코돈이 생기는 경우에는 아미노산 서열의 길이가 짧아질 수 있다고 생각했다.

## 5. Data Source

Biology_Vibe_Coding_Self_Study_Guide.docx

교수님이 제공한 교육용 인공 DNA 서열을 사용했다.

## 6. Verification Plan

1. Biopython을 이용하여 네 DNA 서열을 번역한다.
2. 실제 아미노산 서열과 길이를 CSV 파일로 저장한다.
3. 프로그램 실행 결과를 최초 예상값과 비교한다.
4. 예상과 다른 결과가 있다면 코돈과 유전암호표를 확인하여 원인을 분석한다.
5. 최초 예상값은 수정하지 않고 검증 결과를 별도로 기록한다.
