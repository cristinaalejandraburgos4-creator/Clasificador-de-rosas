"""Genera datos de PRÁCTICA para el ejemplo de riesgo de crédito.

Simula la exportación de un formulario de Google: nombres de columna
con mayúsculas y espacios, filas repetidas, celdas vacías, etc.
Bórralo cuando tengas tus datos reales.
"""
from pathlib import Path

import numpy as np
import pandas as pd

CARPETA = Path(__file__).resolve().parent
rng = np.random.default_rng(42)
N = 400

EMPLEOS = ["Formal", "Informal", "Independiente"]
MOTIVOS_BUENOS = ["ampliar mi negocio", "comprar equipo de trabajo",
                  "pagar mis estudios", "remodelar mi casa", "comprar un auto para trabajar"]
MOTIVOS_MALOS = ["pagar otras deudas", "cubrir gastos del mes",
                 "pagar la tarjeta atrasada", "una emergencia y no tengo ahorros"]
PESO_EMPLEO = {"Formal": 0.0, "Independiente": 0.4, "Informal": 0.8}

filas = []
for _ in range(N):
    edad = int(rng.integers(18, 70))
    ingreso = int(np.clip(rng.normal(18000, 8000), 3000, 60000) // 100 * 100)
    deuda = int(rng.uniform(0, 1.2) * ingreso // 100 * 100)
    antiguedad = int(rng.integers(0, min(edad - 17, 30) + 1))
    empleo = str(rng.choice(EMPLEOS, p=[0.5, 0.3, 0.2]))
    malo = rng.random() < 0.4
    motivo = str(rng.choice(MOTIVOS_MALOS if malo else MOTIVOS_BUENOS))

    puntos = (2.5 * deuda / ingreso - 0.08 * antiguedad + PESO_EMPLEO[empleo]
              - (ingreso - 18000) / 20000 + (0.6 if malo else -0.3)
              + rng.normal(0, 0.35))
    riesgo = "Bajo" if puntos < 0.9 else "Medio" if puntos < 1.9 else "Alto"

    filas.append({
        "Edad": edad,
        "Ingreso mensual": f"${ingreso:,}" if rng.random() < 0.1 else ingreso,
        "Deuda actual": deuda,
        "Años en el empleo": antiguedad if rng.random() > 0.04 else None,
        "Tipo de empleo": empleo.lower() + " " if rng.random() < 0.1 else empleo,
        "Motivo del préstamo": motivo,
        "Riesgo": riesgo if rng.random() > 0.01 else None,
    })

crudos = pd.DataFrame(filas)
crudos = pd.concat([crudos, crudos.sample(8, random_state=1)])  # filas repetidas
crudos.to_csv(CARPETA / "datos_crudos.csv", index=False)
print(f"{len(crudos)} filas guardadas en ml/datos_crudos.csv")        