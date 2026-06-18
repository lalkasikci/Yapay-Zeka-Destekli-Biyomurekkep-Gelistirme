import pandas as pd
from pathlib import Path
import re

INPUT_PATH = Path("data/raw/mendeley_bioink/printability_assay/Printability and diameter.ods")
OUTPUT_PATH = Path("data/processed/literature_printability_data.csv")


def extract_bioglass_percent(sample_name):
    sample_name = str(sample_name)

    match = re.search(r"(\d+)%", sample_name)

    if match:
        return float(match.group(1))

    return 0.0


def clean_printability_data():
    df = pd.read_excel(INPUT_PATH, engine="odf")

    print("Ham veri:")
    print(df)

    formulation_columns = [col for col in df.columns if col != "Unnamed: 0"]

    clean_rows = []

    for formulation in formulation_columns:
        clean_rows.append(
            {
                "formulation_name": formulation,
                "material_system": "GAH-BG",
                "bioglass_percent": extract_bioglass_percent(formulation),
                "printability_mean": df.loc[0, formulation],
                "printability_std": df.loc[1, formulation],
                "filament_diameter_mean_um": df.loc[2, formulation],
                "filament_diameter_std_um": df.loc[3, formulation],
            }
        )

    clean_df = pd.DataFrame(clean_rows)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(OUTPUT_PATH, index=False)

    print("\nTemizlenmiş printability verisi:")
    print(clean_df)

    print(f"\nDosya kaydedildi: {OUTPUT_PATH}")


if __name__ == "__main__":
    clean_printability_data()