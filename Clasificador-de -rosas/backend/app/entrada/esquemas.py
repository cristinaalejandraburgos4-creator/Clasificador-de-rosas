from pydantic import BaseModel


class PrediccionRespuesta(BaseModel):
    etiqueta: str
    confianza: float


class RegistroRespuesta(BaseModel):
    id: str
    fecha: str
    datos: dict[str, float | str]
    etiqueta: str
    confianza: float


class InfoModeloRespuesta(BaseModel):
    algoritmo: str
    campos: dict[str, str]
    opciones: dict[str, list[str]]
    etiquetas: list[str]
    f1: float