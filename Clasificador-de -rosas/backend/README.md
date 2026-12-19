# Backend — Clasificador de rosas

Servicio backend del proyecto **Clasificador de rosas**, organizado con separación entre capa de aplicación, dominio, modelo de Machine Learning y pruebas.

## Estructura de carpetas

- `app/` — Endpoints, esquemas y configuración de la API.
- `domain/` — Reglas de negocio y entidades del dominio.
- `ml/` — Carga del modelo, preprocesamiento e inferencia.
- `tests/` — Pruebas automatizadas (`pytest.ini`).
- `requirements.txt` — Dependencias de Python.

## Requisitos previos

- Python 3.x
- Entorno virtual (`.venv`)

## Instalación y ejecución (Windows / Git Bash)

Desde la raíz del proyecto donde vive el entorno virtual:

```bash
source .venv/Scripts/activate
cd "Clasificador-de -rosas/backend"
pip install -r requirements.txt