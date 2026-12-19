from pathlib import Path

import joblib
import pandas as pd

from backend.domain.src.app.domain.modelos import Entrada, EntradaInvalida, InfoModelo, Prediccion
from backend.domain.src.app.domain.puertos import ModeloPredictivo


class ModeloSklearn(ModeloPredictivo):
    """Adaptador de salida: usa un modelo entrenado con scikit-learn."""

    def __init__(self, ruta: Path):
        paquete = joblib.load(ruta)
        self._pipeline = paquete["pipeline"]
        self._campos: dict[str, str] = paquete["campos"]  # clave -> tipo
        self._opciones: dict[str, list[str]] = paquete.get("categorias", {})
        self._info: dict = paquete.get("info", {})

    def campos_requeridos(self) -> list[str]:
        return list(self._campos)

    def predecir(self, entrada: Entrada) -> Prediccion:
        fila = {}
        for clave, tipo in self._campos.items():
            valor = entrada.datos[clave]
            if tipo == "numero":
                try:
                    fila[clave] = float(valor)
                except ValueError:
                    raise EntradaInvalida(f"{clave} debe ser un número")
            elif tipo == "categoria":
                fila[clave] = self._opcion_valida(clave, valor)
            else:
                fila[clave] = str(valor)

        probabilidades = self._pipeline.predict_proba(pd.DataFrame([fila]))[0]
        i = int(probabilidades.argmax())
        return Prediccion(
            etiqueta=str(self._pipeline.classes_[i]),
            confianza=round(float(probabilidades[i]), 2),
        )

    def _opcion_valida(self, clave: str, valor) -> str:
        """Acepta 'formal', ' FORMAL ', etc. y regresa la opción original."""
        opciones = {str(o).lower(): str(o) for o in self._opciones.get(clave, [])}
        texto = str(valor).strip().lower()
        if texto not in opciones:
            raise EntradaInvalida(
                f"{clave} debe ser una de: {', '.join(opciones.values())}")
        return opciones[texto]

    def info(self) -> InfoModelo:
        return InfoModelo(
            algoritmo=self._info.get("algoritmo", "desconocido"),
            campos=self._campos,
            opciones=self._opciones,
            etiquetas=[str(e) for e in self._pipeline.classes_],
            f1=self._info.get("f1", 0.0),
        )