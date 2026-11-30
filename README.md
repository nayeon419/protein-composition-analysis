# Protein Composition Analysis
26개 단백질 FASTA 서열을 대상으로 서열 길이와 아미노산 조성(소수성 `AVILMFYW`, 친수성 `STNQDEKR`, 특수 `G/P` 비율)을 분석하고 비교 축별 표와 그래프로 정리한 프로젝트입니다.

## 프로젝트 구성
- `protein_composition_project/tools.py`: 아미노산 조성 및 비율 계산 함수
- `protein_composition_project/test_composition.py`: 계산 함수 검증 스크립트
- `protein_composition_project/plot_composition.py`: 요약 CSV 및 소수성 vs. 친수성 비율 그래프 생성 스크립트
- `protein_composition_project/results/composition_summary.csv`: 26개 서열 분석 요약표
- `protein_composition_project/results/hydrophobic_vs_hydrophilic.png`: 소수성 vs. 친수성 비율 비교 그래프
- `protein_composition_project/data/sequence_notes.txt`: 4가지 비교 축별 표, 생물학적 경향 비교, 한계점 및 활용 방안
- `protein_composition_project/ai_record.txt`: AI 사용 기록
- 
| 파일 / 경로 | 역할 | 비고 |
| :--- | :--- | :--- |
| `protein_composition_project/tools.py` | 아미노산 조성 및 소수성·친수성·특수(`G/P`) 비율 계산 함수 | 분석 핵심 코드 |
| `protein_composition_project/test_composition.py` | 계산 함수 및 서열 검증 코드 | 실행 확인용 |
| `protein_composition_project/plot_composition.py` | 요약 CSV 및 그래프 생성 스크립트 | `matplotlib` 사용 |
| `protein_composition_project/results/composition_summary.csv` | 26개 서열 분석 결과 요약표 | 생성 결과물 |
| `protein_composition_project/results/hydrophobic_vs_hydrophilic.png` | 소수성 vs. 친수성 비율 막대그래프 | 시각화 결과물 |
| `protein_composition_project/data/sequence_notes.txt` | 4가지 비교 축별 표, 관찰 메모, 한계점·활용 방안 | 해석 정리 |
| `protein_composition_project/ai_record.txt` | AI 사용 기록 | 8개 항목 정리 |

## 주요 관찰 및 한계
| 단백질 / 항목 | 그래프 경향 | 해석 포인트 |
| :--- | :--- | :--- |
| `P08100_Rhodopsin` | 소수성 비율이 가장 높음 | 막 관련 특성 반영 |
| `P11166_Glucose`, `P29972_Aquaporin-1` | 소수성 비율이 친수성보다 높음 | 소수성 우세 구간 |
| `P02724_Glycophorin`, `P21796_mitochondrial` | 전체 비율 기준 친수성 막대가 더 높음 | 길이·루프·도메인 위치 확인 필요 |
| `P19429_Troponin`, `P02686_Myelin` | 친수성 비율이 높음 | 친수성 우세 구간 |
- `Rhodopsin`, `GLUT1`, `Aquaporin-1` 등은 소수성 비율이 높게 나타난 반면, `Glycophorin_A`와 `mitochondrial_porin`은 전체 서열 기준 비율에서는 친수성 비율이 더 높게 나타났습니다.
- 전체 서열 평균 비율만으로는 잔기의 서열 내 위치, 3차 구조, 도메인 경계, 실제 발현 및 기능 맥락을 직접 파악하기 어렵습니다.
