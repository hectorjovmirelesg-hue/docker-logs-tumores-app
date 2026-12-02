import time


import requests
from sklearn.datasets import load_breast_cancer


URL = "http://127.0.0.1:8002/predict"


datos = load_breast_cancer()


caracteristicas = {
    nombre: float(valor)
    for nombre, valor in zip(
        datos.feature_names,
        datos.data[0]
    )
}


payload = {
    "caracteristicas": caracteristicas
}


exitosas = 0
fallidas = 0


inicio = time.perf_counter()


for i in range(20):
    try:
        respuesta = requests.post(
            URL,
            json=payload,
            timeout=10
        )


        if respuesta.status_code == 200:
            exitosas += 1
        else:
            fallidas += 1


    except requests.RequestException:
        fallidas += 1


duracion = time.perf_counter() - inicio


print("Total de solicitudes:", 20)
print("Exitosas:", exitosas)
print("Fallidas:", fallidas)
print("Tiempo total:", round(duracion, 2), "segundos")