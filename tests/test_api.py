# Pruebas funcionales de la API


import json
from pathlib import Path


import pytest
from fastapi.testclient import TestClient
from sklearn.datasets import load_breast_cancer


from main import app


client = TestClient(app)


BASE_DIR = Path(__file__).resolve().parents[1]


with open(
    BASE_DIR / "configuracion_modelo.json",
    encoding="utf-8"
) as archivo:
    configuracion = json.load(archivo)


COLUMNAS = configuracion["columnas"]




def obtener_ejemplo():
    datos = load_breast_cancer()


    return {
        nombre: float(valor)
        for nombre, valor in zip(
            datos.feature_names,
            datos.data[0]
        )
    }




# PRUEBA 1: Verificar el estado de la API
def test_health():
    respuesta = client.get("/health")


    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"
    assert respuesta.json()["variables"] == 30




# PRUEBA 2: Verificar el frontend
def test_frontend():
    respuesta = client.get("/")


    assert respuesta.status_code == 200
    assert "Clasificación de Tumores" in respuesta.text




# PRUEBA 3: Verificar configuración
def test_config():
    respuesta = client.get("/config")


    assert respuesta.status_code == 200
    assert len(respuesta.json()["columnas"]) == 30




# PRUEBA 4: Predicción válida
def test_prediccion_valida():
    respuesta = client.post(
        "/predict",
        json={"caracteristicas": obtener_ejemplo()}
    )


    assert respuesta.status_code == 200


    resultado = respuesta.json()


    assert resultado["prediccion"] in [0, 1]


    assert resultado["clasificacion"] in [
        "Benigno", "Maligno"
    ]


    assert 0 <= resultado["probabilidad_malignidad"] <= 1
    assert resultado["umbral"] == 0.7




# PRUEBA 5: Característica faltante
def test_caracteristica_faltante():
    ejemplo = obtener_ejemplo()
    ejemplo.pop(COLUMNAS[0])


    respuesta = client.post(
        "/predict",
        json={"caracteristicas": ejemplo}
    )


    assert respuesta.status_code == 422




# PRUEBA 6: Característica adicional
def test_caracteristica_extra():
    ejemplo = obtener_ejemplo()
    ejemplo["variable_inexistente"] = 100


    respuesta = client.post(
        "/predict",
        json={"caracteristicas": ejemplo}
    )


    assert respuesta.status_code == 422




# PRUEBA 7: Valor no numérico
def test_valor_invalido():
    ejemplo = obtener_ejemplo()
    ejemplo[COLUMNAS[0]] = "texto"


    respuesta = client.post(
        "/predict",
        json={"caracteristicas": ejemplo}
    )


    assert respuesta.status_code == 422




# PRUEBA 8: Solicitud sin características
def test_solicitud_vacia():
    respuesta = client.post(
        "/predict",
        json={}
    )


    assert respuesta.status_code == 422




# PRUEBA 9: Endpoint inexistente
def test_endpoint_inexistente():
    respuesta = client.get("/ruta_inexistente")


    assert respuesta.status_code == 404




# PRUEBA 10: Valores extremos no finitos
# PRUEBA 10: Valores no finitos


@pytest.mark.parametrize("valor", [
    float("inf"),
    float("-inf"),
    float("nan")
])
def test_valores_no_finitos(valor):


    ejemplo = obtener_ejemplo()


    # Enviar el valor como texto.
    # La API debe rechazarlo.
    ejemplo[COLUMNAS[0]] = str(valor)


    respuesta = client.post(
        "/predict",
        json={"caracteristicas": ejemplo}
    )


    assert respuesta.status_code == 422