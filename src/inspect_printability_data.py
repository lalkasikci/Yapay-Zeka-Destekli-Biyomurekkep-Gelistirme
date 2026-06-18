import pandas as pd
from pathlib import Path

PRINTABILITY_DIR = Path("data/raw/mendeley_bioink/printability_assay")


def read_csv_safely(file_path: Path) -> pd.DataFrame:
    """
    CSV dosyasını farklı ayırıcı ve encoding ihtimallerine karşı güvenli okur.
    """
    try:
        return pd.read_csv(file_path, sep=None, engine="python")
    except UnicodeDecodeError:
        return pd.read_csv(file_path, sep=None, engine="python", encoding="latin1")


def inspect_csv_file(file_path: Path):
    print("\n" + "=" * 100)
    print(f"CSV dosyası: {file_path}")
    print("=" * 100)

    try:
        df = read_csv_safely(file_path)
    except Exception as e:
        print(f"Dosya okunamadı: {e}")
        return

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
    if not PRINTABILITY_DIR.exists():
        print(f"Klasör bulunamadı: {PRINTABILITY_DIR}")
        return

    csv_files = list(PRINTABILITY_DIR.rglob("*.csv"))

    print(f"Bulunan CSV dosyası sayısı: {len(csv_files)}")

    if len(csv_files) == 0:
        print("CSV dosyası bulunamadı.")
        return

    for file_path in csv_files:
        inspect_csv_file(file_path)


if __name__ == "__main__":
    main()