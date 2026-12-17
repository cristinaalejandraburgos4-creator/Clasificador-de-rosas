import pytest

from backend.domain.src.app.adapters.salida.modelo_falso import ModeloFalso
from backend.domain.src.app.adapters.salida.repositorio_memoria import RepositorioMemoria
from backend.domain.src.app.application.servicio_prediccion import ServicioPrediccion
from backend.domain.src.app.domain.modelos import EntradaInvalida

DATOS = {"edad": 30, "ingreso": 15000, "deuda": 4000, "antiguedad": 5,
         "tipo_empleo": "Formal", "motivo": "ampliar mi negocio"}


def crear_servicio():
    return ServicioPrediccion(ModeloFalso(), RepositorioMemoria())


def test_predice_y_guarda_en_historial():
    servicio = crear_servicio()
    p = servicio.predecir(DATOS)
    assert p.etiqueta == "Bajo"
    assert len(servicio.historial()) == 1


def test_faltan_campos():
    with pytest.raises(EntradaInvalida):
        crear_servicio().predecir({"edad": 30})


def test_info_del_modelo():
    info = crear_servicio().info_modelo()
    assert list(info.campos) == list(DATOS)