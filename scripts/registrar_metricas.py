from pathlib import Path
import mlflow


BASE = Path(__file__).resolve().parents[1]


mlflow.set_tracking_uri(
    f"sqlite:///{BASE / 'mlflow.db'}"
)


# Identificador de la ejecución que aparece
# en tu captura de MLflow.
RUN_ID = "0548c0c5302841d6b59f409133794897"


metricas = {
    "accuracy_test": 0.9649,
    "precision_test": 1.0,
    "recall_test": 0.9048,
    "f1_test": 0.95,
    "auc_roc_test": 0.9960
}


with mlflow.start_run(run_id=RUN_ID):
    mlflow.log_metrics(metricas)
    mlflow.set_tag(
        "origen_metricas",
        "evaluacion_historica_umbral_0.7"
    )


print("Metricas registradas correctamente")