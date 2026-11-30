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
- **단백질 1차 스크리닝 및 서열 분류 보조:** 26개 단백질 FASTA 서열을 동일한 기준(`AVILMFYW`, `STNQDEKR`, `G/P` 비율 및 길이)으로 일괄 계산하고 `results/composition_summary.csv`와 `results/hydrophobic_vs_hydrophilic.png`로 정리해 두었기 때문에 수많은 서열 중에서 소수성 경향이 큰 후보나 특수 잔기(`G/P`) 비중이 눈에 띄는 서열을 빠르게 추려내는 1차 탐색 자료로 쓸 수 있습니다.
- **막 단백질·구조 해석 시 '함정' 걸러내기:** 전체 조성 비율만 보고 막관통이나 기능을 성급히 단정하지 않도록 주의점을 함께 정리해 두었기 때문에 서열 분석 과제나 발표에서 "평균 비율이 높다고 곧바로 특정 구조·기능을 뜻하지 않는다"는 비판적 해석의 근거 자료로 활용할 수 있습니다.
- **재현 가능한 분석 템플릿으로 재활용:** `tools.py`(계산), `test_composition.py`(검증), `plot_composition.py`(시각화), `data/sequence_notes.txt`(해석·한계), `ai_record.txt`(AI 협업 이력)로 역할이 나뉘어 있기 떄문에 나중에 다른 단백질 FASTA 파일이나 다른 아미노산 그룹 기준으로 바꿔 끼워도 처음부터 다시 짤 필요 없이 바로 재활용할 수 있습니다.
- **후속 심화 분석(도메인·위치·구조·발현)으로의 연결:** 관심 서열을 고른 뒤 막관통 도메인 위치(예: TMHMM/UniProt 주석), 국소 슬라이딩 윈도우 조성, 3차 구조(AlphaFold/PDB), 또는 조직·세포 발현 데이터와 결합하는 심화 연구의 출발점으로 삼을 수 있습니다.

## 논의
- 26개 단백질 서열의 아미노산 조성(소수성 `AVILMFYW`, 친수성 `STNQDEKR`, 특수 `G/P` 비율)을 비교한 결과 소수성 경향이 두드러지는 서열과 친수성 비율이 높게 나타나는 서열 간 차이가 확인되었습니다.
- 막 관련 단백질로 알려진 항목이라도 서열 전체 길이 기준 비율로 보면 친수성 잔기 비율이 높게 나타나는 경우가 있기 때문에 전체 평균 조성만으로는 특정 도메인이나 막관통 구간의 국소적 특성을 단정하기 어렵습니다.
- 또한 서열 길이 차이, 아미노산의 서열 내 위치, 3차 구조 및 세포 내 위치·발현 조건이 반영되지 않으므로 조성 비율은 구조·기능적 특성을 대체하는 지표가 아니라 보조적 비교 지표로 해석해야 합니다.

## 의의
- 여러 단백질 서열을 동일한 기준으로 빠르게 수치화하고 시각화해 조성 차이를 한눈에 비교할 수 있는 기초 분석 파이프라인과 기록 체계를 갖추었다는 데 의의가 있습니다.
- 분석 코드(`tools.py`, `test_composition.py`, `plot_composition.py`), 결과물(`results/composition_summary.csv`, `results/hydrophobic_vs_hydrophilic.png`), 관찰 노트(`data/sequence_notes.txt`), AI 사용 기록(`ai_record.txt`)을 함께 정리해 재현성과 투명성을 높였습니다.
- 향후 서열 위치·도메인 주석이나 구조 정보, 더 넓은 단백질 세트를 결합하는 후속 분석의 출발점으로 활용할 수 있습니다.
