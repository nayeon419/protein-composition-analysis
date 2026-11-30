from pathlib import Path
from tools import analyze_protein_sequence, get_amino_acid_info, read_fasta_sequences


def run_tests():
    aa_info = get_amino_acid_info()
    assert len(aa_info) == 20

    sample_res = analyze_protein_sequence("ACDE", aa_info)
    assert sample_res["length"] == 4
    assert abs(sample_res["hydrophobic_ratio"] - 0.25) < 1e-6
    assert abs(sample_res["hydrophilic_ratio"] - 0.50) < 1e-6
    assert abs(sample_res["special_ratio"] - 0.0) < 1e-6
    assert sample_res["unknown_chars"] == []

    fasta_path = Path("data/proteins.fasta")
    assert fasta_path.exists()

    records = read_fasta_sequences(fasta_path)
    assert len(records) > 0

    for rec in records:
        res = analyze_protein_sequence(rec["sequence"], aa_info)
        assert res["length"] > 0
        assert res["unknown_chars"] == []

    print(f"Tests passed! Total sequences verified: {len(records)}")


if __name__ == "__main__":
    run_tests()