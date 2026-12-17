"""Convierte ml/datos_crudos.csv (como lo descargaste) en ml/datos.csv."""
from pathlib import Path

import pandas as pd

from config import CAMPOS, OBJETIVO

CARPETA = Path(__file__).resolve().parent

# Nombre en el archivo crudo  →  clave de CAMPOS (o OBJETIVO)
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
datos = pd.read_csv(CARPETA / "datos_crudos.csv", dtype=str)
print(f"Filas crudas: {len(datos)}")

# 1. Renombrar y quedarse solo con las columnas que usa el modelo
datos = datos.rename(columns=RENOMBRAR)[list(RENOMBRAR.values())]

# 2. Limpiar cada columna según su tipo

# Etiquetas escritas de varias formas → una sola forma
datos[OBJETIVO] = datos[OBJETIVO].replace({"si": "Sí", "SI": "Sí", "no": "No"})

# Quitar valores imposibles (por ejemplo, edades fuera de rango)
datos = datos[datos["edad"].between(18, 80)]

# Archivo separado por punto y coma (Excel en español)
datos = pd.read_csv(CARPETA / "datos_crudos.csv", sep=";", dtype=str)

# Archivo con acentos raros (Ã¡ en lugar de á)
datos = pd.read_csv(CARPETA / "datos_crudos.csv", encoding="latin-1", dtype=str)
for clave, tipo in CAMPOS.items():
    if tipo == "numero":
        # "$12,000" → 12000 ; lo que no sea número queda vacío
        limpio = datos[clave].astype(str).str.replace(r"[$,\s]", "", regex=True)
        datos[clave] = pd.to_numeric(limpio, errors="coerce")
    elif tipo == "categoria":
        # " formal " → "Formal"
        datos[clave] = datos[clave].str.strip().str.capitalize()
    else:
        datos[clave] = datos[clave].str.strip()

# 3. Quitar filas sin respuesta y filas repetidas
datos[OBJETIVO] = datos[OBJETIVO].str.strip()
datos = datos.dropna(subset=[OBJETIVO]).drop_duplicates()

datos.to_csv(CARPETA / "datos.csv", index=False)
print(f"Filas limpias: {len(datos)} -> guardadas en ml/datos.csv")