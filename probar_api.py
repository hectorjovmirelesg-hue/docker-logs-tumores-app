# PASO 2.8: Probar el endpoint /predict


import json
from urllib.request import Request, urlopen


from sklearn.datasets import load_breast_cancer


# Cargar un ejemplo del dataset
datos = load_breast_cancer()


# Obtener el primer registro
caracteristicas = {
    nombre: float(valor)
    for nombre, valor in zip(
        datos.feature_names,
        datos.data[0]
    )
}


# Preparar el cuerpo JSON
payload = {
    "caracteristicas": caracteristicas
}


# Crear solicitud POST
solicitud = Request(
    "http://127.0.0.1:8000/predict",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)


# Enviar solicitud
with urlopen(solicitud) as respuesta:
    resultado = json.load(respuesta)


print(json.dumps(resultado, indent=4, ensure_ascii=False))