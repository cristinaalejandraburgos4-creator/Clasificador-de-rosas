from abc import ABC, abstractmethod

from backend.domain.src.app.domain.modelos import Entrada, InfoModelo, Prediccion, Registro


class ModeloPredictivo(ABC):
    """Puerto de salida: cualquier modelo de IA que sepa predecir."""

    @abstractmethod
    def campos_requeridos(self) -> list[str]:
        """Claves que el modelo necesita para predecir."""

    @abstractmethod
    def predecir(self, entrada: Entrada) -> Prediccion:
        """Regresa la etiqueta predicha y su confianza."""

    @abstractmethod
    def info(self) -> InfoModelo:
        """Regresa la ficha del modelo."""


class RepositorioPredicciones(ABC):
    """Puerto de salida: dónde se guardan las predicciones."""

    @abstractmethod
    def guardar(self, registro: Registro) -> None: ...

    @abstractmethod
    def listar(self) -> list[Registro]: ...