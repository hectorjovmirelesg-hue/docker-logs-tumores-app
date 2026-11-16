# Clasificación de Tumores con Machine Learning


## Descripción


En este proyecto desarrollé una aplicación web para
clasificar tumores mamarios como benignos o malignos
utilizando un modelo de regresión logística.


Utilicé el dataset Breast Cancer Wisconsin, que contiene
569 registros y 30 características.


La aplicación integra un frontend en HTML, CSS y JavaScript
con un backend en FastAPI, permitiendo realizar predicciones
mediante una API REST.


También utilicé Docker para facilitar su ejecución local
y preparar su despliegue en la nube.


## Tecnologías


Python 3.11
Scikit-learn 1.6.1
FastAPI
HTML, CSS y JavaScript
Docker
Git y GitHub
## Arquitectura


Frontend (HTML, CSS y JavaScript)
        |
        | HTTP / JSON
        v
Backend (FastAPI)
        |
        v
Modelo (Pipeline de regresión logística)
        |
        v
Predicción y probabilidad estimada


## Endpoints


| Método | Endpoint | Descripción |
|---|---|---|
| GET | /health | Verifica el estado de la API |
| GET | /config | Consulta la configuración |
| GET | /example | Obtiene un ejemplo |
| POST | /predict | Genera una predicción |
| GET | /docs | Documentación interactiva |


## Ejecución local con Python


Crear y activar un entorno virtual:


bash
python3 -m venv .venv
source .venv/bin/activate


Instalar las dependencias:


bash
pip install -r requirements.txt


Iniciar la aplicación:


bash
python -m uvicorn main:app --reload


Abrir:


http://127.0.0.1:8000


## Ejecución con Docker


Construir la imagen:


bash
docker build -t clasificacion-tumores:v1 .


Ejecutar el contenedor:


bash
docker run -d \
  --name tumores-app \
  -p 127.0.0.1:8001:8000 \
  clasificacion-tumores:v1


Abrir:


http://127.0.0.1:8001


Verificar los registros:


bash
docker logs tumores-app


Detener el contenedor:


bash
docker stop tumores-app




## Resultados del modelo


En la evaluación previa del modelo obtuve:


Accuracy: 96.49 %
AUC: 0.9960
Umbral seleccionado: 0.70
Recall con umbral 0.70: 90.48 %
El modelo superó a un baseline basado en la clase
mayoritaria. Sin embargo, no alcanzó la meta de
recall del 95 % en la evaluación final.


## Limitaciones


Esta aplicación fue desarrollada con fines académicos.


No sustituye una valoración médica ni debe utilizarse
para tomar decisiones clínicas.


El modelo requiere validación externa y pruebas adicionales
antes de cualquier aplicación real.