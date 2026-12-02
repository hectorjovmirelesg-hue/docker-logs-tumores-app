import json
import logging
import os
import time
import uuid
from datetime import datetime, timezone


from fastapi import FastAPI, Request


logger = logging.getLogger("auditoria_tumores")
logger.setLevel(logging.INFO)


if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)


logger.propagate = False


MODEL_VERSION = os.getenv("MODEL_VERSION", "v1")




def activar_monitoreo(app: FastAPI):


    @app.middleware("http")
    async def registrar_solicitud(
        request: Request,
        call_next
    ):
        inicio = time.perf_counter()
        request_id = str(uuid.uuid4())
        status = 500


        try:
            respuesta = await call_next(request)
            status = respuesta.status_code
            respuesta.headers["X-Request-ID"] = request_id
            return respuesta


        finally:
            duracion_ms = round(
                (time.perf_counter() - inicio) * 1000,
                2
            )


            evento = {
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
                "request_id": request_id,
                "metodo": request.method,
                "endpoint": request.url.path,
                "status_http": status,
                "duracion_ms": duracion_ms,
                "modelo_version": MODEL_VERSION
            }


            logger.info(
                json.dumps(evento, ensure_ascii=False)
            )