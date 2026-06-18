import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parents[1]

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


@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Model bulunamadı. Önce train_model.py çalıştırılmalıdır."
        )

    return joblib.load(MODEL_PATH)


def load_metadata():
    if not METADATA_PATH.exists():
        return None

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def check_training_ranges(input_data, metadata):
    warnings = []

    if metadata is None:
        return warnings

    training_ranges = metadata.get("training_ranges", {})

    for feature, value in input_data.items():
        feature_range = training_ranges.get(feature)

        if feature_range is None:
            continue

        minimum = feature_range["min"]
        maximum = feature_range["max"]

        if value < minimum or value > maximum:
            warnings.append(
                f"{feature} değeri eğitim aralığının dışında. "
                f"Eğitim aralığı: {minimum} - {maximum}"
            )

    return warnings


st.set_page_config(
    page_title="Biyomürekkep Tahmin Sistemi",
    page_icon="🧪",
    layout="centered",
)

st.title("Yapay Zekâ Destekli Biyomürekkep Tahmin Sistemi")

st.write(
    "Bu prototip, biyomürekkebin Bioglass oranı ve viskozite "
    "değerlerine göre yazdırılabilirlik skorunu tahmin eder."
)

st.warning(
    "Model yalnızca 5 satırlık GAH-BG literatür verisiyle "
    "eğitilmiştir. Sonuçlar deneysel veya klinik karar amacıyla "
    "kullanılmamalıdır."
)

try:
    model = load_model()
    metadata = load_metadata()

except Exception as error:
    st.error(str(error))
    st.stop()


st.subheader("Girdi değerleri")

bioglass_percent = st.number_input(
    "Bioglass oranı (%)",
    min_value=0.0,
    max_value=100.0,
    value=5.0,
    step=0.5,
)

low_shear_viscosity = st.number_input(
    "Düşük kayma hızındaki viskozite (Pa.s)",
    min_value=0.0,
    value=1300.0,
    step=10.0,
)

printing_shear_viscosity = st.number_input(
    "Baskı koşulundaki viskozite (Pa.s)",
    min_value=0.0,
    value=25.0,
    step=1.0,
)


if st.button("Printability Tahmini Yap"):
    input_data = {
        "bioglass_percent": bioglass_percent,
        "low_shear_viscosity_mean_Pa_s": low_shear_viscosity,
        "printing_shear_viscosity_mean_Pa_s": printing_shear_viscosity,
    }

    warnings = check_training_ranges(input_data, metadata)

    for warning in warnings:
        st.warning(warning)

    input_df = pd.DataFrame([input_data])

    raw_prediction = float(model.predict(input_df)[0])
    prediction = float(np.clip(raw_prediction, 0.0, 1.0))

    st.subheader("Tahmin sonucu")

    st.metric(
        label="Tahmini printability skoru",
        value=f"{prediction:.4f}",
    )

    st.progress(prediction)

    st.write("Modele verilen değerler:")

    display_df = pd.DataFrame(
        {
            "Değişken": [
                "Bioglass oranı (%)",
                "Düşük kayma viskozitesi (Pa.s)",
                "Baskı koşulundaki viskozite (Pa.s)",
            ],
            "Değer": [
                bioglass_percent,
                low_shear_viscosity,
                printing_shear_viscosity,
            ],
        }
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
    )

    st.info(
        "Bu değer, deney sonucunun yerine geçmez. "
        "Modelin mevcut küçük veri setinden ürettiği prototip tahmindir."
    )