from pathlib import Path

from .application.servicio_prediccion import ServicioPrediccion
from .adapters.salida.modelo_sklearn import ModeloSklearn
from .adapters.salida.repositorio_memoria import RepositorioMemoria
from .entrada.api import crear_app

RAIZ = Path(__file__).resolve().parent.parent.parent
modelo = ModeloSklearn(RAIZ / "ml" / "modelo.joblib")
servicio = ServicioPrediccion(modelo, RepositorioMemoria())
app = crear_app(servicio)