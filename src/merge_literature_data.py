import pandas as pd
from pathlib import Path

VISCOSITY_PATH = Path("data/processed/literature_viscosity_data.csv")
PRINTABILITY_PATH = Path("data/processed/literature_printability_data.csv")
OUTPUT_PATH = Path("data/processed/literature_bioink_model_data.csv")


def merge_data():
    viscosity_df = pd.read_csv(VISCOSITY_PATH)
    printability_df = pd.read_csv(PRINTABILITY_PATH)

    merged_df = pd.merge(
        viscosity_df,
        printability_df,
        on=["formulation_name", "material_system", "bioglass_percent"],
        how="inner"
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    merged_df.to_csv(OUTPUT_PATH, index=False)

    print("Birleştirilmiş veri:")
    print(merged_df)

    print("\nVeri boyutu:")
    print(merged_df.shape)

    print(f"\nModel verisi kaydedildi: {OUTPUT_PATH}")


if __name__ == "__main__":
    merge_data()