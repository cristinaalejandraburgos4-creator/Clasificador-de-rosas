"""Revisa ml/datos.csv antes de entrenar."""
from pathlib import Path

import pandas as pd

from config import CAMPOS, OBJETIVO

CARPETA = Path(__file__).resolve().parent
# Categorías y textos siempre como texto (un código postal no es un número)
datos = pd.read_csv(CARPETA / "datos.csv",
                    dtype={c: str for c, t in CAMPOS.items() if t != "numero"})

print(f"Filas: {len(datos)}   Columnas: {len(datos.columns)}")

faltan = [c for c in [*CAMPOS, OBJETIVO] if c not in datos.columns]
if faltan:
    raise SystemExit(f"ERROR: datos.csv no tiene las columnas {faltan}")

print("\n1) ¿Cada columna tiene el tipo correcto?")
for clave, tipo in CAMPOS.items():
    es_numero = pd.api.types.is_numeric_dtype(datos[clave])
    ok = es_numero if tipo == "numero" else not es_numero
    print(f"   {'OK ' if ok else 'MAL'} {clave:<15} {tipo}")

print("\n2) Celdas vacías por columna")
print(datos.isna().sum().to_string())

print(f"\n3) Filas repetidas: {datos.duplicated().sum()}")

print("\n4) Filas por etiqueta")
conteo = datos[OBJETIVO].value_counts()
print(pd.DataFrame({"filas": conteo,
                    "%": (conteo / len(datos) * 100).round(1)}).to_string())

numeros = [c for c, t in CAMPOS.items() if t == "numero"]
if numeros:
    print("\n5) Resumen de los números")
    print(datos[numeros].describe().round(1).to_string())

for clave in [c for c, t in CAMPOS.items() if t == "categoria"]:
    print(f"\n6) Opciones de {clave}")
    print(datos[clave].value_counts().to_string())

print("\nAvisos:")
if len(datos) < 100:
    print("   - Menos de 100 filas: el modelo será poco confiable.")
if conteo.min() / len(datos) < 0.15:
    print(f"   - La etiqueta '{conteo.idxmin()}' tiene muy pocas filas.")
print("   (si no hay avisos arriba de esta línea, todo bien)")