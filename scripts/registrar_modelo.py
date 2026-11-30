import hashlib
import json
import platform
from pathlib import Path


import joblib
import mlflow
import mlflow.sklearn
import sklearn


BASE = Path(__file__).resolve().parents[1]


RUTA_MODELO = BASE / "modelo_tumores.joblib"
RUTA_CONFIG = BASE / "configuracion_modelo.json"


# Almacenar experimentos y versiones localmente.
mlflow.set_tracking_uri(
    f"sqlite:///{BASE / 'mlflow.db'}"
)


mlflow.set_experiment("clasificacion_tumores")


with open(RUTA_CONFIG, encoding="utf-8") as archivo:
    configuracion = json.load(archivo)


modelo = joblib.load(RUTA_MODELO)


# Huella digital para identificar el archivo exacto.
hash_modelo = hashlib.sha256(
    RUTA_MODELO.read_bytes()
).hexdigest()


with mlflow.start_run(
    run_name="registro_modelo_existente"
) as ejecucion:


    mlflow.log_param(
        "tipo_modelo", "Regresion logistica"
    )
    mlflow.log_param(
        "umbral", configuracion["umbral"]
    )
    mlflow.log_param(
        "numero_variables",
        len(configuracion["columnas"])
    )
    mlflow.log_param(
        "python", platform.python_version()
    )
    mlflow.log_param(
        "scikit_learn", sklearn.__version__
    )


    mlflow.set_tag(
        "sha256_modelo_original", hash_modelo
    )
    mlflow.set_tag(
        "origen", "modelo_previamente_entrenado"
    )


    mlflow.log_artifact(
        str(RUTA_MODELO), artifact_path="original"
    )
    mlflow.log_artifact(
        str(RUTA_CONFIG), artifact_path="configuracion"
    )


    mlflow.sklearn.log_model(
        sk_model=modelo,
        name="modelo_tumores",
        registered_model_name="ClasificadorTumores"
    )


    print("Modelo registrado correctamente")
    print("Run ID:", ejecucion.info.run_id)
    print("SHA256:", hash_modelo)