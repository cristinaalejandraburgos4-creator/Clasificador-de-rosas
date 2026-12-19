"""Convierte ml/datos_crudos.csv (como lo descargaste) en ml/datos.csv."""
from pathlib import Path

import pandas as pd

from config import CAMPOS, OBJETIVO

CARPETA = Path(__file__).resolve().parent

# Nombre en el archivo crudo → clave de CAMPOS (o OBJETIVO)
RENOMBRAR = {
    "Edad": "edad",
    "Ingreso mensual": "ingreso",
    "Deuda actual": "deuda",
    "Años en el empleo": "antiguedad",
    "Tipo de empleo": "tipo_empleo",
    "Motivo del préstamo": "motivo",
    "Riesgo": OBJETIVO,
}

# dtype=str: todo se lee como texto; cada columna se convierte abajo según su tipo
datos = pd.read_csv(CARPETA / "datos_crudos.csv", sep=None, engine="python", dtype=str)
print(f"Filas crudas: {len(datos)}")

# 1. Renombrar y quedarse solo con las columnas que usa el modelo
datos = datos.rename(columns=RENOMBRAR)[list(RENOMBRAR.values())]

# 2. Limpiar cada columna según su tipo

# Etiquetas escritas de varias formas → una sola forma
datos[OBJETIVO] = datos[OBJETIVO].replace({"si": "Sí", "SI": "Sí", "no": "No"})

for clave, tipo in CAMPOS.items():
  for campo, tipo in CAMPOS.items():
    if tipo == "numero":
        datos[campo] = pd.to_numeric(
            datos[campo].astype(str).str.replace(",", "", regex=False).str.strip(),
            errors="coerce",
        )
    elif tipo == "categoria":
        datos[campo] = datos[campo].astype(str).str.strip()
    elif tipo == "texto":
        datos[campo] = datos[campo].fillna("").astype(str).str.strip()

datos = datos.dropna(subset=["edad"])
datos = datos[datos["edad"].between(18, 80)]
datos = datos.dropna(subset=["edad"])
datos = datos[datos["edad"].between(18, 80)]

# Quitar valores imposibles (por ejemplo, edades fuera de rango)
datos["edad"] = pd.to_numeric(datos["edad"], errors="coerce")
datos = datos.dropna(subset=["edad"])
datos = datos[datos["edad"].between(18, 80)]

# 3. Quitar filas sin respuesta y filas repetidas
datos[OBJETIVO] = datos[OBJETIVO].str.strip()
datos = datos.dropna(subset=[OBJETIVO]).drop_duplicates()

datos.to_csv(CARPETA / "datos.csv", index=False)
print(f"Filas limpias: {len(datos)} -> guardadas en ml/datos.csv")