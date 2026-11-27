#!/usr/bin/env python3
"""Cliente mínimo para la API CircuitMate (solo librería estándar).

Uso:
    python call_api.py <endpoint> '<json>'
Ejemplo:
    python call_api.py electronics/ohm '{"voltage_v": 12, "resistance_ohm": 100}'

Variable de entorno CIRCUITMATE_URL para cambiar el servidor (def. http://localhost:8000).
"""
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.getenv("CIRCUITMATE_URL", "http://localhost:8000") + "/api/v1/"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    endpoint, payload = sys.argv[1].strip("/"), sys.argv[2]
    try:
        json.loads(payload)
    except json.JSONDecodeError as exc:
        print(f"JSON inválido: {exc}")
        return 2
    req = urllib.request.Request(BASE + endpoint, data=payload.encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(json.dumps(json.load(resp), indent=2, ensure_ascii=False))
            return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode()}")
        return 1
    except urllib.error.URLError as exc:
        print(f"No se pudo conectar con la API ({exc.reason}). ¿Está corriendo uvicorn?")
        return 1


if __name__ == "__main__":
    sys.exit(main())
