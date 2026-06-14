import pandas as pd
from pathlib import Path

columns = [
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

example_data = [
    {
        "sample_id": "S1",
        "PU_ratio": 40,
        "Cas_ratio": 20,
        "BT_ratio": 40,
        "nozzle_diameter_mm": 0.4,
        "print_speed": 10,
        "injection_speed": 5,
        "temperature": 25,
        "shear_rate": 10,
        "viscosity": 1250,
        "shear_stress": 300,
        "printability_score": 0.82,
        "filament_stability": "good",
        "collapse_status": "no",
        "compressive_strength_MPa": 2.5,
        "water_uptake_percent": 45,
        "weight_loss_percent": 12,
        "cell_viability_percent": 88,
        "optimum_label": 1
    },
    {
        "sample_id": "S2",
        "PU_ratio": 30,
        "Cas_ratio": 30,
        "BT_ratio": 40,
        "nozzle_diameter_mm": 0.4,
        "print_speed": 15,
        "injection_speed": 6,
        "temperature": 25,
        "shear_rate": 10,
        "viscosity": 2100,
        "shear_stress": 420,
        "printability_score": 0.60,
        "filament_stability": "medium",
        "collapse_status": "yes",
        "compressive_strength_MPa": 1.8,
        "water_uptake_percent": 55,
        "weight_loss_percent": 18,
        "cell_viability_percent": 74,
        "optimum_label": 0
    }
]

df = pd.DataFrame(example_data, columns=columns)

output_path = Path("data/processed/pu_cas_bt_template.xlsx")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_excel(output_path, index=False)

print("Veri şablonu oluşturuldu:")
print(output_path)