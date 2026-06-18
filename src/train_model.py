import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


# Proje ana klasörü
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "literature_bioink_model_data.csv"
)

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "bioink_printability_ridge.joblib"
)

METADATA_PATH = (
    PROJECT_ROOT
    / "models"
    / "bioink_printability_metadata.json"
)

# Modelin kullanacağı giriş sütunları
FEATURE_COLUMNS = [
    "bioglass_percent",
    "low_shear_viscosity_mean_Pa_s",
    "printing_shear_viscosity_mean_Pa_s",
]

# Modelin tahmin edeceği sütun
TARGET_COLUMN = "printability_mean"


def load_and_validate_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Model veri dosyası bulunamadı: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    required_columns = FEATURE_COLUMNS + [TARGET_COLUMN]
    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Eksik sütunlar var: {missing_columns}"
        )

    # İlgili sütunları sayıya dönüştür
    model_df = df[required_columns].copy()

    for column in required_columns:
        model_df[column] = pd.to_numeric(
            model_df[column],
            errors="coerce",
        )

    model_df = model_df.dropna()

    if len(model_df) < 4:
        raise ValueError(
            "Model eğitimi için yeterli geçerli satır yok."
        )

    return model_df


def create_model() -> Pipeline:
    """
    Veriler önce ölçeklendirilir, ardından Ridge regresyon uygulanır.

    Ridge seçmemizin nedeni:
    - veri sayısının çok az olması,
    - basit ve kontrol edilebilir olması,
    - aşırı öğrenmeyi bir miktar sınırlandırmasıdır.
    """
    return Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("regressor", Ridge(alpha=1.0)),
        ]
    )


def main():
    df = load_and_validate_data()

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    print("Kullanılan veri sayısı:", len(df))
    print("Girdi sütunları:", FEATURE_COLUMNS)
    print("Tahmin edilen sütun:", TARGET_COLUMN)

    model = create_model()

    # Sadece 5 satır olduğu için Leave-One-Out kullanıyoruz.
    # Her turda 4 satırla eğitim, 1 satırla test yapılır.
    loo = LeaveOneOut()

    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=loo,
    )

    mae = mean_absolute_error(y, predictions)
    rmse = np.sqrt(mean_squared_error(y, predictions))
    r2 = r2_score(y, predictions)

    # Basit karşılaştırma:
    # Model yerine her satıra veri ortalamasını tahmin etseydik ne olurdu?
    baseline_predictions = np.repeat(y.mean(), len(y))
    baseline_mae = mean_absolute_error(
        y,
        baseline_predictions,
    )

    result_df = pd.DataFrame(
        {
            "gercek_printability": y,
            "tahmin_printability": predictions,
            "mutlak_hata": np.abs(y - predictions),
        }
    )

    print("\nLeave-One-Out tahminleri:")
    print(result_df.to_string(index=False))

    print("\nModel değerlendirme sonuçları:")
    print(f"MAE: {mae:.4f}")
    print(f"RMSE: {rmse:.4f}")
    print(f"R²: {r2:.4f}")
    print(f"Ortalama tahmin baseline MAE: {baseline_mae:.4f}")

    print(
        "\nUyarı: Veri yalnızca 5 satır olduğu için "
        "bu ölçümler bilimsel olarak güvenilir bir final sonuç değildir."
    )

    # Son olarak modeli bütün veriyle eğit
    model.fit(X, y)

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(model, MODEL_PATH)

    metadata = {
        "model_type": "Ridge Regression",
        "purpose": "Prototype printability prediction",
        "training_row_count": int(len(df)),
        "features": FEATURE_COLUMNS,
        "target": TARGET_COLUMN,
        "metrics": {
            "mae": float(mae),
            "rmse": float(rmse),
            "r2": float(r2),
            "baseline_mae": float(baseline_mae),
        },
        "training_ranges": {
            column: {
                "min": float(X[column].min()),
                "max": float(X[column].max()),
            }
            for column in FEATURE_COLUMNS
        },
    }

    with open(
        METADATA_PATH,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            metadata,
            file,
            ensure_ascii=False,
            indent=4,
        )

    print(f"\nModel kaydedildi: {MODEL_PATH}")
    print(f"Model bilgileri kaydedildi: {METADATA_PATH}")


if __name__ == "__main__":
    main()