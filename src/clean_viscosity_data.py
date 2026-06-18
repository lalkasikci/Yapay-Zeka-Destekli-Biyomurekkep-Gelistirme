import pandas as pd
from pathlib import Path
import re

INPUT_PATH = Path(
    "data/raw/mendeley_bioink/2020.4.17 Inks Viscosity.xlsx")
OUTPUT_PATH = Path("data/processed/literature_viscosity_data.csv")


def parse_mean_std(value):
    """
    '1,682 ± 129' veya '1503 ± 118' gibi değerleri
    ortalama ve standart sapma olarak ayırır.
    """
    value = str(value).strip()

    if "±" in value:
        mean_text, std_text = value.split("±")
    else:
        mean_text, std_text = value, None

    mean = clean_number(mean_text)
    std = clean_number(std_text) if std_text is not None else None

    return mean, std


def clean_number(text):
    """
    Sayısal ifadeleri float'a çevirir.
    Örnek:
    '1,682' -> 1682
    '1503' -> 1503
    """
    if text is None:
        return None

    text = str(text).strip()

    # Sayı dışı karakterleri temizle
    text = re.sub(r"[^0-9,.\-]", "", text)

    # 1,682 gibi binlik ayracı varsa virgülü kaldır
    if "," in text and len(text.split(",")[-1]) == 3:
        text = text.replace(",", "")
    else:
        text = text.replace(",", ".")

    if text == "":
        return None

    return float(text)


def extract_bioglass_percent(sample_name):
    """
    GAH-BG 2% gibi ifadeden 2 değerini çıkarır.
    GAH için 0 döndürür.
    """
    sample_name = str(sample_name)

    match = re.search(r"(\d+)%", sample_name)

    if match:
        return float(match.group(1))

    return 0.0


def clean_data():
    df = pd.read_excel(INPUT_PATH)

    print("Ham veri:")
    print(df)

    clean_rows = []

    for index, row in df.iterrows():
        sample_name = row["η* (Pa.s)"]

        low_shear_mean, low_shear_std = parse_mean_std(
            row["Low Shear Rate (0.016 1/s)"]
        )

        printing_shear_mean, printing_shear_std = parse_mean_std(
            row["Printing Shear Rate"]
        )

        clean_rows.append(
            {
                "sample_id": f"LIT_{index + 1}",
                "formulation_name": sample_name,
                "material_system": "GAH-BG",
                "bioglass_percent": extract_bioglass_percent(sample_name),
                "low_shear_rate_1_s": 0.016,
                "low_shear_viscosity_mean_Pa_s": low_shear_mean,
                "low_shear_viscosity_std_Pa_s": low_shear_std,
               "printing_shear_viscosity_mean_Pa_s": printing_shear_mean,
"printing_shear_viscosity_std_Pa_s": printing_shear_std,
            }
        )

    clean_df = pd.DataFrame(clean_rows)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(OUTPUT_PATH, index=False)

    print("\nTemizlenmiş veri:")
    print(clean_df)

    print(f"\nTemiz veri kaydedildi: {OUTPUT_PATH}")


if __name__ == "__main__":
    clean_data()