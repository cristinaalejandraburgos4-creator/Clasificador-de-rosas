from pydantic import BaseModel

class InfoModeloRespuesta(BaseModel):
    algoritmo: str
    campos: dict[str, str]
    opciones: dict[str, list[str]]
    etiquetas: list[str]
    f1: float