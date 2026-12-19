from dataclasses import dataclass
from typing import Any


class EntradaInvalida(ValueError):
    """Se lanza cuando los datos de entrada no son válidos."""


@dataclass(frozen=True)
class Entrada:
    caracteristicas: dict[str, Any]


@dataclass(frozen=True)
class Prediccion:
    etiqueta: str
    confianza: float | None = None


@dataclass(frozen=True)
class InfoModelo:
    nombre: str
    version: str | None = None