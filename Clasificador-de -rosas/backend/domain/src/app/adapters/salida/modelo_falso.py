from backend.domain.src.app.domain.modelos import Entrada, InfoModelo, Prediccion
from backend.domain.src.app.domain.puertos import ModeloPredictivo

# Los mismos campos de ml/config.py
CAMPOS = {
    "edad": "numero",
    "ingreso": "numero",
    "deuda": "numero",
    "antiguedad": "numero",
    "tipo_empleo": "categoria",
    "motivo": "texto",
}


class ModeloFalso(ModeloPredictivo):
    """Adaptador de salida para pruebas: siempre responde lo mismo."""

    def campos_requeridos(self) -> list[str]:
        return list(CAMPOS)

    def predecir(self, entrada: Entrada) -> Prediccion:
        return Prediccion(etiqueta="Bajo", confianza=0.9)

    def info(self) -> InfoModelo:
        return InfoModelo(
            algoritmo="Falso",
            campos=CAMPOS,
            opciones={"tipo_empleo": ["Formal", "Independiente", "Informal"]},
            etiquetas=["Alto", "Bajo", "Medio"],
            f1=1.0,
        )