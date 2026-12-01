# Biology Learning Record

## 1. Biological Question

DNA 염기 하나가 바뀌면 아미노산 서열도 항상 달라질까?

처음에는 DNA 염기가 하나만 달라져도 단백질의 아미노산 서열이 바뀔 것이라고 생각할 수 있다. 그러나 유전암호의 중복성 때문에 염기가 변해도 아미노산 서열이 그대로 유지되는 경우가 있다.

## 2. Key Biological Concepts

### Codon (코돈)

코돈은 mRNA에서 연속한 세 염기로 이루어지며, 하나의 아미노산 또는 번역 종결 신호를 지정한다. 이번 실습에서는 DNA 코딩 가닥을 이용하여 대응하는 코돈을 확인했다.

### Reading Frame (읽는 틀)

읽는 틀은 염기서열을 세 개씩 나누기 시작하는 위치를 의미한다. 시작 위치가 달라지면 해석하는 코돈도 달라질 수 있다. 이번 실습에서는 첫 번째 염기부터 번역하는 조건을 사용했다.

### Genetic Code Degeneracy (유전암호의 중복성)

서로 다른 코돈이 같은 아미노산을 지정할 수 있는 성질이다. 예를 들어 GAA와 GAG는 모두 글루탐산(E)을 지정한다.

## 3. Types of Substitution

### Synonymous substitution (동의 치환)

DNA 코돈은 바뀌지만 지정되는 아미노산은 바뀌지 않는다.

이번 실습의 seq_a에서는 GAA가 GAG로 바뀌었지만 아미노산 E가 유지되었다.

### Missense substitution (미스센스 치환)

염기 치환으로 인해 다른 아미노산이 지정된다.

seq_b에서는 TTT가 TAT로 바뀌어 페닐알라닌(F)이 타이로신(Y)으로 변경되었다.

### Nonsense substitution (넌센스 치환)

아미노산을 지정하던 코돈이 종결 코돈으로 바뀐다.

seq_c에서는 TGG가 TAG로 변경되어 번역이 일찍 종료되었고, 결과 펩타이드 길이가 7에서 5로 감소했다.

## 4. Prediction and Correction

Python 실행 전에 seq_b의 펩타이드를 MEFPAWK라고 예상했지만, 실제 결과는 MEYPAWK였다.

처음에는 TTT에서 TAT로 바뀐 코돈의 의미를 정확히 확인하지 못했다. 표준 유전암호표와 프로그램의 결과를 비교하면서 F와 Y가 서로 다른 아미노산이라는 사실을 확인했다.

이 과정에서 예상값이 틀렸다고 프로그램을 임의로 수정하지 않고 코돈의 의미와 계산 결과를 다시 확인해야 한다는 점을 배웠다.

## 5. Results

| ID | Peptide | Length (aa) | Interpretation |
|---|---|---:|---|
| seq_ref | MEFPAWK | 7 | Reference |
| seq_a | MEFPAWK | 7 | Synonymous substitution |
| seq_b | MEYPAWK | 7 | Missense substitution |
| seq_c | MEFPA | 5 | Premature stop codon |

DNA 염기 하나가 바뀌더라도 아미노산 서열이 항상 달라지는 것은 아니다.

또한 펩타이드 길이가 같더라도 아미노산 서열까지 동일하다는 뜻은 아니다. seq_ref와 seq_b는 길이가 모두 7이지만 서로 다른 아미노산 서열을 가진다.

## 6. Biological Limitations

이번 실습은 인공 DNA 서열과 표준 유전암호표를 사용한 교육용 번역 모형이다.

실제 세포의 전사, RNA 가공, 단백질 발현량, 단백질 구조 및 생물학적 기능은 실험하지 않았다.

따라서 동의 치환이 실제 생물학적 영향을 전혀 주지 않는다고 단정할 수 없으며, 미스센스 치환이 반드시 단백질 기능을 변화시킨다고 단정할 수도 없다.

## 7. References to Verify

1. Campbell Biology — Gene Expression and the Genetic Code (사용 중인 교재에서 해당 절 직접 확인 필요)
2. NCBI Genetic Codes — https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi
3. OpenStax Biology 2e — https://openstax.org/details/books/biology-2e

위 참고자료는 개념을 독립적으로 확인하기 위한 자료이며, 실제로 읽은 절과 확인 날짜는 확인 후 별도로 기록한다.
