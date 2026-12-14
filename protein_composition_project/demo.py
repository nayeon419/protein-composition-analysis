import sys
from pathlib import Path
from tools import analyze_protein_sequence, get_amino_acid_info, read_fasta_sequences


def load_results(fasta_path: Path = Path("data/proteins.fasta")):
    aa_info = get_amino_acid_info()
    records = read_fasta_sequences(fasta_path)
    analyzed = []
    for rec in records:
        res = analyze_protein_sequence(rec["sequence"], aa_info)
        analyzed.append(
            {
                "id": rec["id"],
                "length": res["length"],
                "hydrophobic": round(res["hydrophobic_ratio"], 4),
                "hydrophilic": round(res["hydrophilic_ratio"], 4),
                "special_gp": round(res["special_ratio"], 4),
                "unknown": res["unknown_chars"],
            }
        )
    return analyzed


def print_overview(rows):
    print(f"=== 단백질 조성 분석 시연 (총 {len(rows)}개 서열) ===")
    top_hydro = sorted(rows, key=lambda r: r["hydrophobic"], reverse=True)[:3]
    top_philic = sorted(rows, key=lambda r: r["hydrophilic"], reverse=True)[:3]

    print("\n[소수성 비율 상위 3개]")
    for r in top_hydro:
        print(f"  - {r['id']}: 길이 {r['length']}, 소수성 {r['hydrophobic']}, 친수성 {r['hydrophilic']}, G/P {r['special_gp']}")

    print("\n[친수성 비율 상위 3개]")
    for r in top_philic:
        print(f"  - {r['id']}: 길이 {r['length']}, 소수성 {r['hydrophobic']}, 친수성 {r['hydrophilic']}, G/P {r['special_gp']}")

    print("\n[막 관련 단백질 중 친수성 비율이 높게 나타난 대표 사례]")
    target_ids = {"P02724_Glycophorin_A_Homo_sapiens", "P21796_mitochondrial_porin_Homo_sapiens"}
    for r in rows:
        if r["id"] in target_ids:
            print(f"  - {r['id']}: 길이 {r['length']}, 소수성 {r['hydrophobic']}, 친수성 {r['hydrophilic']}")

    print("\n[해석 요약]")
    print("  전체 서열 평균 비율만으로는 위치·길이·3차 구조·도메인 맥락을 알 수 없으므로 1차 탐색 지표로 활용합니다.")


def search_protein(rows, keyword: str):
    kw = keyword.strip().lower()
    matches = [r for r in rows if kw in r["id"].lower()]
    if not matches:
        print(f"'{keyword}'와 일치하는 서열이 없습니다.")
        return
    for r in matches:
        print(
            f"{r['id']} | 길이: {r['length']} | 소수성: {r['hydrophobic']} | "
            f"친수성: {r['hydrophilic']} | G/P: {r['special_gp']}"
        )


def main():
    rows = load_results()
    print_overview(rows)

    if len(sys.argv) > 1:
        search_protein(rows, " ".join(sys.argv[1:]))
        return

    if not sys.stdin.isatty():
        return

    while True:
        print("\n조회할 단백질 키워드를 입력하세요 (종료: Enter 또는 q):")
        try:
            user_in = input("> ").strip()
        except EOFError:
            break
        if not user_in or user_in.lower() in {"q", "quit", "exit"}:
            break
        search_protein(rows, user_in)


if __name__ == "__main__":
    main()