from backend.domain.src.app.domain.modelos import (Entrada, EntradaInvalida, InfoModelo, Prediccion,
                                Registro, Valor)


class ServicioPrediccion:
    def __init__(self, modelo):
        self._modelo = modelo

    def info_modelo(self) -> InfoModelo:
        return self._modelo.info()