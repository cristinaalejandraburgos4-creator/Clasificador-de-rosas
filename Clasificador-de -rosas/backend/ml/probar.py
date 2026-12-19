"""Prueba el modelo guardado sin levantar el servidor."""
from pathlib import Path

import joblib
import pandas as pd

CARPETA = Path(__file__).resolve().parent
paquete = joblib.load(CARPETA / "modelo.joblib")
pipeline = paquete["pipeline"]
print("Modelo:", paquete["info"])

# Escribe casos donde TÚ sepas cuál debería ser la respuesta
EJEMPLOS = [
    {"edad": 40, "ingreso": 35000, "deuda": 2000, "antiguedad": 12,
     "tipo_empleo": "Formal", "motivo": "ampliar mi negocio"},
    {"edad": 30, "ingreso": 15000, "deuda": 9000, "antiguedad": 3,
     "tipo_empleo": "Independiente", "motivo": "comprar equipo de trabajo"},
    {"edad": 23, "ingreso": 6000, "deuda": 7000, "antiguedad": 0,
     "tipo_empleo": "Informal", "motivo": "pagar otras deudas"},
]

for ejemplo in EJEMPLOS:
    probabilidades = pipeline.predict_proba(pd.DataFrame([ejemplo]))[0]
    i = probabilidades.argmax()
    print(f"\n{ejemplo}")
    print(f"   -> {pipeline.classes_[i]} (confianza {probabilidades[i]:.2f})")