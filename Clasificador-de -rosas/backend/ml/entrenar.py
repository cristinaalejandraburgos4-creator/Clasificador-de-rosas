from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC

from config import CAMPOS, OBJETIVO

CARPETA = Path(__file__).resolve().parent

# Algoritmos que se van a comparar (agrega o quita los que quieras)
CANDIDATOS = {
    "Regresión logística": LogisticRegression(max_iter=1000),
    "SVM": CalibratedClassifierCV(SVC(random_state=42), ensemble=False),
    "Bosque aleatorio": RandomForestClassifier(random_state=42),
    "Red neuronal": MLPClassifier(hidden_layer_sizes=(16,), max_iter=2000,
                                  random_state=42),
}

# ---------- 1. Leer los datos ----------
numericos = [c for c, t in CAMPOS.items() if t == "numero"]
textos = [c for c, t in CAMPOS.items() if t == "texto"]
categorias = [c for c, t in CAMPOS.items() if t == "categoria"]

# Categorías y textos como texto: así "06700" no se convierte en 6700
datos = pd.read_csv(CARPETA / "datos.csv",
                    dtype={c: str for c in categorias + textos})

datos[textos] = datos[textos].fillna("")   # texto vacío en lugar de NaN
X = datos[list(CAMPOS)]
y = datos[OBJETIVO]


# ---------- 2. Preparación de cada tipo de campo ----------
def crear_pipeline(modelo) -> Pipeline:
    pasos = []
    if numericos:   # vacíos → mediana, luego escalar
        pasos.append(("numeros", make_pipeline(
            SimpleImputer(strategy="median"), StandardScaler()), numericos))
    if categorias:  # vacíos → la opción más común, luego una columna por opción
        pasos.append(("categorias", make_pipeline(
            SimpleImputer(strategy="most_frequent"),
            OneHotEncoder(handle_unknown="ignore")), categorias))
    for c in textos:  # palabras → números
        pasos.append((f"texto_{c}", TfidfVectorizer(), c))
    return Pipeline([("preparacion", ColumnTransformer(pasos)),
                     ("modelo", modelo)])


# ---------- 3. Comparar algoritmos con validación cruzada ----------
X_ent, X_prueba, y_ent, y_prueba = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)

print("Comparando algoritmos (F1 promedio en 5 particiones):")
resultados = {}
for nombre, modelo in CANDIDATOS.items():
    f1 = cross_val_score(crear_pipeline(modelo), X_ent, y_ent,
                         cv=5, scoring="f1_macro").mean()
    resultados[nombre] = f1
    print(f"   {nombre:<22} {f1:.3f}")

mejor = max(resultados, key=resultados.get)
print(f"\nGanador: {mejor}")

# ---------- 4. Evaluar al ganador con datos que nunca vio ----------
pipeline = crear_pipeline(CANDIDATOS[mejor])
pipeline.fit(X_ent, y_ent)
predichas = pipeline.predict(X_prueba)
print("\nReporte con el 25 % de prueba:")
print(classification_report(y_prueba, predichas))
etiquetas = sorted(y.unique())
print("Matriz de confusión (filas = real, columnas = predicho):")
print(pd.DataFrame(confusion_matrix(y_prueba, predichas, labels=etiquetas),
                   index=etiquetas, columns=etiquetas).to_string())

# ---------- 5. Entrenar con todo y guardar ----------
pipeline.fit(X, y)
joblib.dump({
    "pipeline": pipeline,
    "campos": CAMPOS,
    "categorias": {c: sorted(datos[c].dropna().unique()) for c in categorias},
    "info": {
        "algoritmo": mejor,
        "f1": round(float(resultados[mejor]), 3),
        "etiquetas": etiquetas,
        "filas": len(datos),
        "fecha": datetime.now().isoformat(timespec="seconds"),
    },
}, CARPETA / "modelo.joblib")
print("\nModelo guardado en ml/modelo.joblib")