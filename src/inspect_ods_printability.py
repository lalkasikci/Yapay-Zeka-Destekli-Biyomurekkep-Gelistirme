import pandas as pd
from pathlib import Path

ODS_PATH = Path("data/raw/mendeley_bioink/printability_assay/Printability and diameter.ods")


def main():
    if not ODS_PATH.exists():
        print(f"Dosya bulunamadı: {ODS_PATH}")
        return

    excel_file = pd.ExcelFile(ODS_PATH, engine="odf")

    print("Sheet isimleri:")
    print(excel_file.sheet_names)

    for sheet_name in excel_file.sheet_names:
        print("\n" + "=" * 100)
        print(f"Sheet: {sheet_name}")
        print("=" * 100)

        df = pd.read_excel(ODS_PATH, sheet_name=sheet_name, engine="odf")

        print("\nVeri boyutu:")
        print(df.shape)

        print("\nSütun isimleri:")
        for col in df.columns:
            print(f"- {col}")

        print("\nİlk 20 satır:")
        print(df.head(20).to_string())

        print("\nSon 10 satır:")
        print(df.tail(10).to_string())


if __name__ == "__main__":
    main()