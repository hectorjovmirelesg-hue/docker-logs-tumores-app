import json
import math
import sys
from collections import defaultdict


registros = defaultdict(list)


with open(sys.argv[1], encoding="utf-8") as archivo:
    for linea in archivo:
        try:
            evento = json.loads(linea.strip())
        except json.JSONDecodeError:
            continue


        if not all(
            campo in evento
            for campo in (
                "endpoint",
                "status_http",
                "duracion_ms"
            )
        ):
            continue


        registros[evento["endpoint"]].append(evento)


for endpoint, eventos in sorted(registros.items()):
    duraciones = sorted(
        float(e["duracion_ms"])
        for e in eventos
    )


    total = len(eventos)


    errores = sum(
        int(e["status_http"]) >= 500
        for e in eventos
    )


    promedio = sum(duraciones) / total


    indice_p95 = math.ceil(0.95 * total) - 1
    p95 = duraciones[indice_p95]


    print(f"\nEndpoint: {endpoint}")
    print(f"Solicitudes: {total}")
    print(f"Errores HTTP 5xx: {errores}")
    print(f"Tasa de errores: {errores / total * 100:.2f}%")
    print(f"Latencia promedio: {promedio:.2f} ms")
    print(f"Latencia P95: {p95:.2f} ms")