from pathlib import Path
from Bio import SeqIO
from Bio.SeqUtils import IUPACData


def get_amino_acid_info():
    hydrophobic_codes = set("AVILMFYW")
    hydrophilic_codes = set("STNQDEKR")
    special_codes = set("GP")

    aa_info = {}
    for one_letter, three_letter in IUPACData.protein_letters_1to3.items():
        if one_letter in hydrophobic_codes:
            category = "hydrophobic"
        elif one_letter in hydrophilic_codes:
            category = "hydrophilic"
        elif one_letter in special_codes:
            category = "special"
        else:
            category = "other"

        aa_info[one_letter] = {
            "three_letter": three_letter,
            "name": IUPACData.protein_letters_1to3_extended.get(one_letter, three_letter),
            "category": category,
        }
    return aa_info


def read_fasta_sequences(fasta_path):
    records = []
    with open(fasta_path, "r", encoding="utf-8") as handle:
        for record in SeqIO.parse(handle, "fasta"):
            records.append(
                {
                    "id": record.id,
                    "description": record.description,
                    "sequence": str(record.seq),
                }
            )
    return records


def analyze_protein_sequence(sequence, aa_info=None):
    #단백질 서열을 받아 길이, 아미노산별 개수/비율, 친수성/소수성 비율을 계산
    if aa_info is None:
        aa_info = get_amino_acid_info()

    clean_seq = sequence.strip().upper()
    total_length = len(clean_seq)

    counts = {code: 0 for code in aa_info}
    unknown_chars = []
    hydrophobic_count = 0
    hydrophilic_count = 0
    special_count = 0

    for ch in clean_seq:
        if ch in counts:
            counts[ch] += 1
            cat = aa_info[ch]["category"]
            if cat == "hydrophobic":
                hydrophobic_count += 1
            elif cat == "hydrophilic":
                hydrophilic_count += 1
            elif cat == "special":
                special_count += 1
        else:
            unknown_chars.append(ch)

    ratios = {}
    for code, cnt in counts.items():
        ratios[code] = (cnt / total_length) if total_length > 0 else 0.0

    hydrophobic_ratio = (hydrophobic_count / total_length) if total_length > 0 else 0.0
    hydrophilic_ratio = (hydrophilic_count / total_length) if total_length > 0 else 0.0
    special_ratio = (special_count / total_length) if total_length > 0 else 0.0

    return {
        "length": total_length,
        "counts": counts,
        "ratios": ratios,
        "hydrophobic_count": hydrophobic_count,
        "hydrophilic_count": hydrophilic_count,
        "special_count": special_count,
        "hydrophobic_ratio": hydrophobic_ratio,
        "hydrophilic_ratio": hydrophilic_ratio,
        "special_ratio": special_ratio,
        "unknown_chars": unknown_chars,
    }


if __name__ == "__main__":
    fasta_file = Path("data/proteins.fasta")
    info = get_amino_acid_info()
    fasta_records = read_fasta_sequences(fasta_file)

    print("읽은 서열 수:", len(fasta_records))
    for item in fasta_records:
        res = analyze_protein_sequence(item["sequence"], info)
        print(
            f"- {item['id']} | 길이: {res['length']} | "
            f"소수성: {res['hydrophobic_ratio']:.3f} | "
            f"친수성: {res['hydrophilic_ratio']:.3f} | "
            f"특수(G/P): {res['special_ratio']:.3f} | "
            f"기타문자: {res['unknown_chars']}"
        )