import pandas as pd
from pathlib import Path

RAW_DATA_DIR = Path("data/raw")


def inspect_excel_file(file_path: Path):
    print("\n" + "=" * 100)
    print(f"Excel dosyası bulundu: {file_path}")
    print("=" * 100)

    try:
        excel_file = pd.ExcelFile(file_path)
    except Exception as e:
        print(f"Excel dosyası okunamadı: {e}")
        return

    print("\nSheet isimleri:")
    print(excel_file.sheet_names)

    for sheet_name in excel_file.sheet_names:
        print("\n" + "-" * 80)
        print(f"Sheet adı: {sheet_name}")
        print("-" * 80)

        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
        except Exception as e:
            print(f"Sheet okunamadı: {e}")
            continue

        print("\nVeri boyutu:")
        print(df.shape)

        print("\nSütun isimleri:")
        for col in df.columns:
            print(f"- {col}")

        print("\nİlk 10 satır:")
        print(df.head(10))

        print("\nEksik değer sayıları:")
        print(df.isnull().sum())


def main():
    if not RAW_DATA_DIR.exists():
        print(f"Klasör bulunamadı: {RAW_DATA_DIR}")
        return

    excel_files = list(RAW_DATA_DIR.rglob("*.xlsx")) + list(RAW_DATA_DIR.rglob("*.xls"))

    print(f"Bulunan Excel dosyası sayısı: {len(excel_files)}")

    if len(excel_files) == 0:
        print("Excel dosyası bulunamadı.")
        print("Dosyayı şu klasöre koyduğundan emin ol:")
        print(RAW_DATA_DIR)
        return

    for file_path in excel_files:
        inspect_excel_file(file_path)


if __name__ == "__main__":
    main()