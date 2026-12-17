from dataclasses import asdict

from fastapi import FastAPI

from backend.domain.src.app.adapters.entrada.esquemas import InfoModeloRespuesta

app = FastAPI()


@app.get("/modelo", response_model=InfoModeloRespuesta)
def modelo():
    servicio = app.state.servicio
    return InfoModeloRespuesta(**asdict(servicio.info_modelo()))