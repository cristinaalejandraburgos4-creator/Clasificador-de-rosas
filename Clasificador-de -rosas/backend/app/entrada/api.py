from fastapi.testclient import TestClient

from app.entrada.api import crear_app
from app.application.servicio_prediccion import ServicioPrediccion
from app.entrada.api import crear_app
# Ajusta la ruta real donde vivan ModeloFalso y RepositorioMemoria (p. ej. bajo adapters o tests)
from ..application.servicio_prediccion import ServicioPrediccion

# En backend/tests/test_api.py
from fastapi.testclient import TestClient

from app.application.servicio_prediccion import ServicioPrediccion
from app.entrada.api import crear_app
# Reemplaza esta línea con el módulo real donde estén definidas:
# from tests.fakes import ModeloFalso, RepositorioMemoria

cliente = TestClient(
    class ModeloFalso:
    def predecir(self, datos):
        return {"resultado": "ok"}

class RepositorioMemoria:
    def guardar(self, registro):
        return registro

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