# 단백질 아미노산 조성 비교 분석 프로그램

26개 단백질 FASTA 서열을 대상으로 서열 길이와 아미노산 조성(소수성 `AVILMFYW`, 친수성 `STNQDEKR`, 특수 잔기 `G/P` 비율)을 분석하고, 비교 축별 정리와 막대그래프 시각화를 수행한 프로젝트입니다.

## 프로젝트 구성
- `protein_composition_project/tools.py`: 서열 길이 및 소수성·친수성·특수(`G/P`) 비율 계산 함수
- `protein_composition_project/test_composition.py`: 계산 함수 및 데이터 검증 스크립트
- `protein_composition_project/plot_composition.py`: 요약 CSV 및 소수성 vs. 친수성 비율 그래프 생성
- `protein_composition_project/results/composition_summary.csv`: 26개 단백질 조성 계산 결과 요약표
- `protein_composition_project/results/hydrophobic_vs_hydrophilic.png`: 서열별 소수성 vs. 친수성 비율 비교 그래프
- `protein_composition_project/data/sequence_notes.txt`: 4가지 비교 축별 표, 그래프 관찰 메모, 한계점 및 활용 방안
- `protein_composition_project/ai_record.txt`: AI 사용 기록

## 1. 질문과 입력
- **질문**: 26개 단백질 FASTA 서열의 서열 길이와 아미노산 조성(소수성 `AVILMFYW`, 친수성 `STNQDEKR`, 특수 잔기 `G/P` 비율)을 계산·비교하여, 서열별 소수성·친수성 경향을 파악하고 전체 평균 조성 해석의 한계를 짚을 수 있는가?
- **입력 파일**: `protein_composition_project/data/` 내 단백질 FASTA 서열 파일 26개 및 비교 축·해석 메모 `data/sequence_notes.txt`
- **프로젝트 목적**:
  - 여러 단백질 서열의 아미노산 조성 비율을 비교해 소수성·친수성 경향과 특수 잔기(`G/P`) 분포를 파악합니다.
  - 전체 서열 평균 비율만으로는 알 수 없는 구조·위치·도메인 맥락의 한계를 함께 짚어보기 위한 기초 분석 프로젝트입니다.

## 2. 실행 환경
- OS: Linux (학교 실습 서버, MobaXterm SSH 접속)
- Python: `3.9.18`
- Biopython: `1.85`
- Matplotlib: 설치 및 시각화 확인 완료

## 3. 생물학적 가정 및 오류 처리 조건
- **생물학적 가정 및 분석 기준**:
  - 전체 FASTA 서열을 기준으로 서열 길이와 소수성(`AVILMFYW`), 친수성(`STNQDEKR`), 특수(`G/P`) 잔기 비율을 계산
  - 4가지 비교 축(용해도·막 연관성, 진화적 보존성, 조직·기능 맥락 등)과 소수성 vs. 친수성 비율 그래프로 경향 비교
  - 막 관련 단백질로 분류되더라도 전체 서열 평균 비율만으로는 친수성 비율이 높게 나타날 수 있음(`P02724_Glycophorin`, `P21796_mitochondrial` 등)
  - 전체 서열 비율만으로는 잔기의 서열 내 위치, 실제 서열 길이 차이, 3차 구조 및 도메인 경계, 조직·세포 발현 맥락을 직접 단정하지 않음
- **오류 처리 조건**:
  - FASTA 입력 및 서열 길이/조성 계산 시 빈 서열이나 비정상·예외 입력(서열 길이 0 또는 미확인 잔기·입력 오류 등)에 대해 `test_composition.py`로 검증하고, 비정상 입력 시 나눗셈 오류(0으로 나누기 등)나 잘못된 계산이 발생하지 않도록 처리합니다.
  - 시각화 단계(`plot_composition.py`)에서는 `matplotlib` 미설치 등 환경 오류 발생 시 설치·확인 후 결과 파일(`composition_summary.csv`, `hydrophobic_vs_hydrophilic.png`) 생성 여부를 검증합니다.

## 4. 실행 순서
1. `python3 test_composition.py` → 아미노산 조성 및 비율 계산 함수·데이터 검증 실행
2. `python3 plot_composition.py` → `results/composition_summary.csv`(26개 서열 요약표) 및 `results/hydrophobic_vs_hydrophilic.png`(소수성 vs. 친수성 비율 그래프) 생성
3. `data/sequence_notes.txt` 및 `ai_record.txt` → 4가지 비교 축별 표·관찰·한계·활용 메모와 AI 사용 기록 확인
4. `python3 demo.py` → 26개 단백질 요약 및 특정 단백질 키워드 시연 조회

## 5. 실행 결과 및 검증
- **결과 파일 생성 확인**: `results/composition_summary.csv`(26개 단백질 요약표) 및 `results/hydrophobic_vs_hydrophilic.png`(소수성 vs. 친수성 비율 그래프) 생성 완료
- **주요 관찰 요약**:

| 경향 | 대표 단백질 |
| :--- | :--- |
| 소수성 비율 높음 | `P08100_Rhodopsin`, `P11166_Glucose`, `P29972_Aquaporin-1` |
| 친수성 비율 높음 | `P19429_Troponin`, `P02686_Myelin` |
| 막 관련이나 전체 비율 기준 친수성 우세 | `P02724_Glycophorin`, `P21796_mitochondrial` |

- **오류 해결 이력**: `plot_composition.py` 초기 실행 시 `matplotlib` 미설치로 그래프 생성이 되지 않았으나, 서버에 `matplotlib` 설치 후 `results/hydrophobic_vs_hydrophilic.png` 정상 생성 확인

## 6. 한계 및 향후 계획
- **한계 및 논의**:
  - 단백질(종·항목)마다 서열 길이와 소수성·친수성 비율, 특수 잔기(`G/P`) 비중이 다르게 나타납니다. 이것은 각 단백질이 속한 기능군과 세포 내 위치, 도메인·루프 구성 및 서열 길이가 다르기 때문입니다.
  - 막 관련 단백질로 분류된 항목(`P02724_Glycophorin`, `P21796_mitochondrial` 등)이라도 전체 서열 평균 기준으로는 친수성 비율이 높게 보일 수 있습니다. 이것은 전체 서열 길이를 기준으로 계산할 때 막관통 구간 외에 친수성 영역이나 말단·루프 구간의 비율이 함께 반영되기 때문입니다.
  - 전체 서열 평균 비율만으로는 잔기의 서열 내 위치, 실제 서열 길이 차이, 3차 구조 및 도메인 경계, 조직·세포 내 발현 맥락을 직접 확인할 수 없으므로, 조성 비율은 구조·기능을 대체하는 지표가 아니라 보조적·1차 비교 지표로 해석해야 합니다.
- **의의**:
  - 여러 단백질 서열을 동일한 기준으로 빠르게 수치화·시각화해 조성 차이를 한눈에 비교할 수 있는 기초 분석 파이프라인과 기록 체계를 갖추었습니다.
  - 분석 코드, 결과물, 관찰 노트(`data/sequence_notes.txt`), AI 사용 기록(`ai_record.txt`)을 함께 정리해 재현성과 설명력을 높였습니다.
- **활용 방안 및 향후 계획**:
  - **단백질 1차 스크리닝 및 기초 탐색**: 26개 서열의 길이·조성·그래프를 바탕으로 소수성 경향이 크거나 `G/P` 비중이 눈에 띄는 후보를 빠르게 훑어보는 1차 탐색 자료로 활용할 수 있습니다.
  - **해석 함정 방지 및 재활용 템플릿**: 전체 비율만 보고 기능을 성급히 단정하지 않도록 주의점을 남겼으며, `tools.py`·`test_composition.py`·`plot_composition.py` 구조를 다른 FASTA 데이터셋이나 아미노산 그룹 기준에도 재활용할 수 있습니다.
  - **후속 심화 분석 확장**: 추후 막관통 도메인 위치 주석(예: TMHMM/UniProt 주석), 국소 슬라이딩 윈도우 조성, 3차 구조(AlphaFold/PDB) 정보 및 조직·세포 발현 데이터와 결합해 심화 분석으로 확장할 수 있습니다.
