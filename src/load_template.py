import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed/pu_cas_bt_template.xlsx")
OUTPUT_CSV_PATH = Path("data/processed/pu_cas_bt_template.csv")

required_columns = [
    "sample_id",
    "PU_ratio",
    "Cas_ratio",
    "BT_ratio",
    "nozzle_diameter_mm",
    "print_speed",
    "injection_speed",
    "temperature",
    "shear_rate",
    "viscosity",
    "shear_stress",
    "printability_score",
    "filament_stability",
    "collapse_status",
    "compressive_strength_MPa",
    "water_uptake_percent",
    "weight_loss_percent",
    "cell_viability_percent",
    "optimum_label"
]


def load_data(file_path: Path) -> pd.DataFrame:
    if not file_path.exists():
        raise FileNotFoundError(f"Dosya bulunamadı: {file_path}")

    df = pd.read_excel(file_path)
    return df


def validate_columns(df: pd.DataFrame) -> None:
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise ValueError(f"Eksik sütunlar var: {missing_columns}")

    print("Tüm gerekli sütunlar mevcut.")


def check_basic_info(df: pd.DataFrame) -> None:
    print("\nİlk 5 satır:")
    print(df.head())

    print("\nVeri boyutu:")
    print(df.shape)

    print("\nSütun bilgileri:")
    print(df.info())

    print("\nEksik değer sayıları:")
    print(df.isnull().sum())


def check_ratio_sum(df: pd.DataFrame) -> None:
    ratio_columns = ["PU_ratio", "Cas_ratio", "BT_ratio"]

    if all(col in df.columns for col in ratio_columns):
        df["total_ratio"] = df[ratio_columns].sum(axis=1)

        print("\nPU + Cas + BT toplam oranları:")
        print(df[["sample_id", "PU_ratio", "Cas_ratio", "BT_ratio", "total_ratio"]])

        invalid_rows = df[df["total_ratio"] != 100]

        if len(invalid_rows) > 0:
            print("\nUyarı: Bazı satırlarda PU + Cas + BT toplamı 100 değil.")
            print(invalid_rows[["sample_id", "total_ratio"]])
        else:
            print("\nTüm oran toplamları 100.")


def save_as_csv(df: pd.DataFrame, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"\nCSV dosyası oluşturuldu: {output_path}")


def main():
    df = load_data(DATA_PATH)

    validate_columns(df)
    check_basic_info(df)
    check_ratio_sum(df)
    save_as_csv(df, OUTPUT_CSV_PATH)


if __name__ == "__main__":
    main()
    