import csv
from pathlib import Path
from tools import analyze_protein_sequence, get_amino_acid_info, read_fasta_sequences


def main():
    fasta_path = Path("data/proteins.fasta")
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)

    aa_info = get_amino_acid_info()
    records = read_fasta_sequences(fasta_path)

    rows = []
    for rec in records:
        res = analyze_protein_sequence(rec["sequence"], aa_info)
        rows.append(
            {
                "id": rec["id"],
                "length": res["length"],
                "hydrophobic_ratio": round(res["hydrophobic_ratio"], 4),
                "hydrophilic_ratio": round(res["hydrophilic_ratio"], 4),
                "special_gp_ratio": round(res["special_ratio"], 4),
            }
        )

    csv_path = results_dir / "composition_summary.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "id",
                "length",
                "hydrophobic_ratio",
                "hydrophilic_ratio",
                "special_gp_ratio",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)
    print("Saved CSV:", csv_path)

    try:
        import matplotlib.pyplot as plt

        labels = [r["id"].split("_")[0] + "_" + "_".join(r["id"].split("_")[1:2]) for r in rows]
        x = range(len(rows))
        hydro = [r["hydrophobic_ratio"] for r in rows]
        philic = [r["hydrophilic_ratio"] for r in rows]

        plt.figure(figsize=(14, 5))
        plt.bar(x, hydro, width=0.42, label="Hydrophobic (AVILMFYW)")
        plt.bar([i + 0.42 for i in x], philic, width=0.42, label="Hydrophilic (STNQDEKR)")
        plt.xticks([i + 0.21 for i in x], labels, rotation=75, ha="right", fontsize=8)
        plt.ylabel("Residue Ratio")
        plt.title("Hydrophobic vs. Hydrophilic Ratio Across Sequences")
        plt.legend()
        plt.tight_layout()

        png_path = results_dir / "hydrophobic_vs_hydrophilic.png"
        plt.savefig(png_path, dpi=200)
        print("Saved plot:", png_path)
    except ImportError:
        print("matplotlib not installed; saved CSV only.")


if __name__ == "__main__":
    main()