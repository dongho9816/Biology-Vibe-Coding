# DNA Translation Practice

## 1. Research Question

DNA 염기 하나가 바뀌면 아미노산 서열도 항상 달라질까?

이번 실습에서는 염기 하나가 다른 인공 DNA 서열 네 개를 비교하여 동의 치환, 미스센스 치환, 조기 종결 사례를 확인했다.

## 2. Input Data

**File:** `variants.fasta`

인공 DNA 서열 네 개를 사용했다.

- `seq_ref`: 기준 서열
- `seq_a`: 동의 치환
- `seq_b`: 미스센스 치환
- `seq_c`: 조기 종결을 만드는 치환

각 서열은 24개의 염기로 이루어져 있으며 실제 생물체에서 수집한 DNA가 아니다.

## 3. Biological Assumptions

- DNA 코딩 가닥을 5′에서 3′ 방향으로 입력한다.
- 첫 번째 염기부터 세 개씩 묶어 읽는다.
- 첫 코돈은 ATG여야 한다.
- NCBI 표준 유전암호표 1을 사용한다.
- 첫 번째 읽는 틀 내 종결 코돈 앞에서 번역을 끝낸다.
- 종결 코돈 자체는 아미노산 길이에 포함하지 않는다.

## 4. Execution Environment

실제 실행 및 테스트에 사용한 환경:

- Python 3.9.18
- Biopython 1.85
- Matplotlib 3.9.4
- NumPy 1.26.4

수업 안내서의 Biopython 목표 버전은 1.88이지만, 본 실습은 설치된 Biopython 1.85 환경에서 실행하고 테스트했다.

## 5. How to Run

프로젝트 최상위 폴더에서 가상환경을 활성화한다.

```bash
source .venv/bin/activate
cd biology_practice
```

그다음 다음 순서로 실행한다.

```bash
python run_analysis.py
python plot_results.py
python test_translation.py
```

## 6. Expected Results

| Sequence | Peptide | Length (aa) |
|---|---|---:|
| seq_ref | MEFPAWK | 7 |
| seq_a | MEFPAWK | 7 |
| seq_b | MEYPAWK | 7 |
| seq_c | MEFPA | 5 |

DNA 염기 하나가 바뀌더라도 아미노산 서열이 반드시 달라지는 것은 아니다.

또한 펩타이드 길이가 같다고 해서 아미노산 서열까지 같다는 의미는 아니다.

## 7. Output Files

- `summary.csv`: DNA 번역 결과표
- `length_plot.png`: 아미노산 길이 비교 그래프
- `edge_summary.csv`: 경계·오류 입력 검사 결과

## 8. Validation

`test_translation.py`를 이용하여 다음 사항을 검증했다.

- 정상 DNA 번역
- 소문자 입력 정규화
- 조기 종결 코돈
- 잘못된 DNA 서열
- 여러 줄 FASTA 처리
- 중복 ID 보존
- CSV 행·열·순서 확인

기록된 실행에서 모든 검사 항목이 통과했다.

별도 `biology_retest` 폴더에서 입력과 코드만 복사하여 재실행했고, 생성된 CSV를 원본과 비교하여 동일함을 확인했다.

## 9. Learning and Verification Records

- `prediction.md`: 실행 전 예상
- `learning_record.md`: 생명과학 개념 학습 및 해석
- `verification_record.md`: 코드 및 결과 검증 기록

## 10. Limitations

본 실습은 교육용 인공 DNA 서열을 사용한 제한적인 번역 모형이다.

실제 세포의 전사·RNA 가공·단백질 발현량이나 단백질 기능은 분석하지 않았다.

따라서 DNA 번역 결과만으로 실제 생물학적 영향을 확정할 수 없다.

## 11. References

- NCBI Genetic Codes: https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi
- OpenStax Biology 2e: https://openstax.org/details/books/biology-2e

실제로 확인한 자료의 세부 절과 확인 날짜는 학습 기록에 별도로 추가할 수 있다.
