from fastapi.testclient import TestClient

from backend.domain.src.app.adapters.entrada.api import crear_app
from backend.domain.src.app.adapters.salida.modelo_falso import ModeloFalso
from backend.domain.src.app.adapters.salida.repositorio_memoria import RepositorioMemoria
from backend.domain.src.app.application.servicio_prediccion import ServicioPrediccion

cliente = TestClient(crear_app(
    ServicioPrediccion(ModeloFalso(), RepositorioMemoria())))

DATOS = {"edad": 30, "ingreso": 15000, "deuda": 4000, "antiguedad": 5,
         "tipo_empleo": "Formal", "motivo": "ampliar mi negocio"}


def test_predict_responde_etiqueta_y_confianza():
    r = cliente.post("/predict", json=DATOS)
    assert r.status_code == 200
    assert r.json() == {"etiqueta": "Bajo", "confianza": 0.9}


def test_predict_sin_campos_responde_422():
    r = cliente.post("/predict", json={"edad": 30})
    assert r.status_code == 422


def test_historial():
    assert cliente.get("/predicciones").status_code == 200


def test_modelo_responde_su_ficha():
    r = cliente.get("/modelo")
    assert r.status_code == 200
    assert r.json()["etiquetas"] == ["Alto", "Bajo", "Medio"]