# PASO 2.4: Backend de clasificación de tumores


from pathlib import Path
import json
import math


import joblib
import pandas as pd


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sklearn.datasets import load_breast_cancer
from monitoring import activar_monitoreo




# 1. Localizar los archivos del proyecto
BASE_DIR = Path(__file__).resolve().parent


RUTA_MODELO = BASE_DIR / "modelo_tumores.joblib"
RUTA_CONFIG = BASE_DIR / "configuracion_modelo.json"




# 2. Cargar la configuración
with open(RUTA_CONFIG, "r", encoding="utf-8") as archivo:
    configuracion = json.load(archivo)


COLUMNAS = configuracion["columnas"]
UMBRAL = float(configuracion["umbral"])




# 3. Cargar el modelo entrenado
modelo = joblib.load(RUTA_MODELO)


# Verificar compatibilidad de las características
assert len(COLUMNAS) == 30


if hasattr(modelo, "feature_names_in_"):
    assert list(modelo.feature_names_in_) == COLUMNAS




# 4. Crear nuestra aplicación
app = FastAPI(
    title="API de Clasificación de Tumores",
    description="API académica de Machine Learning",
    version="1.0.0"
)

activar_monitoreo(app)

# Servir archivos del frontend
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)




# Mostrar la página principal
@app.get("/")
def inicio():
    return FileResponse(BASE_DIR / "static" / "index.html")




# Compartir configuración con JavaScript
@app.get("/config")
def obtener_configuracion():
    return {
        "columnas": COLUMNAS,
        "umbral": UMBRAL,
        "modelo": configuracion["modelo"]
    }




# Proporcionar un registro de ejemplo
@app.get("/example")
def obtener_ejemplo():


    datos = load_breast_cancer()


    caracteristicas = {
        nombre: float(valor)
        for nombre, valor in zip(
            datos.feature_names,
            datos.data[0]
        )
    }


    return {
        "caracteristicas": caracteristicas,
        "descripcion": "Registro de ejemplo del dataset"
    }


# 5. Definir la estructura de entrada
class DatosTumor(BaseModel):
    caracteristicas: dict[str, float]


    @field_validator("caracteristicas", mode="before")
    @classmethod
    def validar_caracteristicas(cls, valores):
        if not isinstance(valores, dict):
            raise ValueError("Se requiere un objeto de características")


        if set(valores) != set(COLUMNAS):
            raise ValueError(
                "Se requieren exactamente las 30 características"
            )


        for nombre, valor in valores.items():
            if isinstance(valor, bool) or not isinstance(
                valor, (int, float)
            ):
                raise ValueError(
                    f"Valor numérico inválido: {nombre}"
                )


            if not math.isfinite(valor):
                raise ValueError(
                    f"Valor no finito: {nombre}"
                )


        return valores




# 6. Endpoint para verificar disponibilidad
@app.get("/health")
def health():
    return {
        "estado": "ok",
        "modelo": configuracion["modelo"],
        "variables": len(COLUMNAS)
    }




# 7. Endpoint para realizar predicciones
@app.post("/predict")
def predict(datos: DatosTumor):


    try:
        # Organizar los datos en el orden del entrenamiento
        entrada = pd.DataFrame(
            [[datos.caracteristicas[col] for col in COLUMNAS]],
            columns=COLUMNAS
        )


        # Calcular probabilidad de malignidad
        probabilidad = float(
            modelo.predict_proba(entrada)[0, 1]
        )


        # Aplicar el umbral seleccionado
        clase = int(probabilidad >= UMBRAL)


        diagnostico = (
            "Maligno" if clase == 1 else "Benigno"
        )


        return {
            "prediccion": clase,
            "clasificacion": diagnostico,
            "probabilidad_malignidad": round(
                probabilidad, 4
            ),
            "umbral": UMBRAL,
            "advertencia": "Uso académico. No es un diagnóstico médico."
        }


    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error interno al procesar la predicción"
        )