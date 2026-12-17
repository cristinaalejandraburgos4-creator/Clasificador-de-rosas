from dataclasses import dataclass


@dataclass(frozen=True)
class InfoModelo:
    """Ficha del modelo: qué pide, qué responde y qué tan bueno es."""
    algoritmo: str
    campos: dict[str, str]              # clave -> tipo
    opciones: dict[str, list[str]]      # opciones válidas de cada categoría
    etiquetas: list[str]                # respuestas posibles
    f1: float                           # calidad medida al entrenar (0 a 1)