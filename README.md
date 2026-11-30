# Protein Composition Analysis
26개 단백질 FASTA 서열을 대상으로 서열 길이와 아미노산 조성(소수성 `AVILMFYW`, 친수성 `STNQDEKR`, 특수 `G/P` 비율)을 분석하고 비교 축별 표와 그래프로 정리한 프로젝트입니다.

## 프로젝트 목적
- 여러 단백질 서열의 아미노산 조성 비율을 비교해 소수성·친수성 경향과 특수 잔기(`G/P`) 분포를 파악합니다.
- 전체 서열 평균 비율만으로는 알 수 없는 구조·위치·도메인 맥락의 한계를 함께 짚어보기 위한 기초 분석 프로젝트입니다.

## 프로젝트 구성
- `protein_composition_project/tools.py`: 서열 길이 및 소수성·친수성·특수(`G/P`) 비율 계산 함수
- `protein_composition_project/test_composition.py`: 계산 함수 및 데이터 검증 스크립트
- `protein_composition_project/plot_composition.py`: 요약 CSV 및 소수성 vs. 친수성 비율 그래프 생성
- `protein_composition_project/results/composition_summary.csv`: 26개 단백질 조성 계산 결과 요약표
- `protein_composition_project/results/hydrophobic_vs_hydrophilic.png`: 서열별 소수성 vs. 친수성 비율 비교 그래프
- `protein_composition_project/data/sequence_notes.txt`: 4가지 비교 축별 표, 그래프 관찰 메모, 한계점 및 활용 방안
- `protein_composition_project/ai_record.txt`: AI 사용 기록

## 실행 방법 및 결과 확인
1. 프로젝트 폴더로 이동한 뒤 검증 및 분석 스크립트를 실행합니다.
2. `results/composition_summary.csv`와 `results/hydrophobic_vs_hydrophilic.png`가 생성되었는지 확인합니다.
3. 세부 해석과 비교 축별 정리는 `data/sequence_notes.txt`에서 확인할 수 있습니다.

## 주요 관찰 및 한계
| 단백질 / 항목 | 그래프 경향 | 해석 포인트 |
| :--- | :--- | :--- |
| `P08100_Rhodopsin` | 소수성 비율이 가장 높음 | 막 관련 특성 반영 |
| `P11166_Glucose`, `P29972_Aquaporin-1` | 소수성 비율이 친수성보다 높음 | 소수성 우세 구간 |
| `P02724_Glycophorin`, `P21796_mitochondrial` | 전체 비율 기준 친수성 막대가 더 높음 | 길이·루프·도메인 위치 확인 필요 |
| `P19429_Troponin`, `P02686_Myelin` | 친수성 비율이 높음 | 친수성 우세 구간 |

- **소수성 우세:** `P08100_Rhodopsin`, `P11166_Glucose`, `P29972_Aquaporin-1` 등은 소수성 비율이 높게 나타났습니다.
- **친수성 우세:** `P19429_Troponin`, `P02686_Myelin` 등은 친수성 비율이 높게 나타났습니다.
- **막 관련 항목의 해석 주의:** `P02724_Glycophorin`과 `P21796_mitochondrial`은 막 관련 단백질로 분류되지만, 전체 서열 기준 비율 그래프에서는 친수성 비율이 더 높게 나타납니다.
- **분석 한계:** 전체 서열 길이 대비 비율만으로는 잔기의 서열 내 위치, 실제 서열 길이 차이, 3차 구조 및 도메인 경계, 조직·세포 내 발현 맥락을 직접 확인할 수 없습니다.

## 활용 방안
- 단백질의 소수성·친수성 경향을 빠르게 훑어보는 1차 기초 탐색 자료로 활용할 수 있습니다.
- 추후 도메인·막관통 영역 위치 정보나 3차 구조, 다양한 서열 세트를 결합해 확장할 수 있습니다.
