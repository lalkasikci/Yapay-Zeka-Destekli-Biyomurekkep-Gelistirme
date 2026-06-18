from pathlib import Path

import joblib
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "bioink_printability_ridge.joblib"
)


def main():
    if not MODEL_PATH.exists():
        print("Model dosyası bulunamadı:")
        print(MODEL_PATH)
        print("Önce python src\\train_model.py komutunu çalıştır.")
        return

    print("Model yükleniyor...")

    model = joblib.load(MODEL_PATH)

    input_data = pd.DataFrame(
        [
            {
                "bioglass_percent": 5.0,
                "low_shear_viscosity_mean_Pa_s": 1300.0,
                "printing_shear_viscosity_mean_Pa_s": 25.0,
            }
        ]
    )

    print("\nGirilen değerler:")
    print(input_data.to_string(index=False))

    raw_prediction = float(model.predict(input_data)[0])
    prediction = float(np.clip(raw_prediction, 0.0, 1.0))

    print("\nTahmin tamamlandı.")
    print(f"Tahmini printability skoru: {prediction:.4f}")

    print(
        "\nNot: Bu yalnızca 5 satırlık literatür verisiyle "
        "eğitilmiş prototip modeldir."
    )


if __name__ == "__main__":
    main()