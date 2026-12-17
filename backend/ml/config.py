# Configuración de TU modelo. La usan preparar.py, explorar.py,
# entrenar.py y probar.py, así que solo la escribes una vez.

# Los MISMOS campos que la app (mobile/src/models/campos.ts)
#   "numero"    → cantidades: edad, precio, horas...
#   "texto"     → frases libres: comentario, motivo...
#   "categoria" → pocas opciones fijas: tipo de empleo, ciudad...
CAMPOS = {
    "edad": "numero",
    "ingreso": "numero",
    "deuda": "numero",
    "antiguedad": "numero",
    "tipo_empleo": "categoria",
    "motivo": "texto",
}

# Columna con la respuesta correcta
OBJETIVO = "etiqueta"