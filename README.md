# ⚡ CircuitMate API — FastAPI + Agent Skills

API de cálculos de **electrónica y robótica** pensada para que un agente de IA (GitHub Copilot, Claude, etc.) deje de "adivinar" valores de circuitos y use un servicio determinista y verificable.

## 1. Funcionalidad de la API
| Endpoint (`/api/v1`) | Qué hace |
|---|---|
| `POST /electronics/led-resistor` | R para un LED, ajustada a serie E12, con corriente real, potencia y advertencias |
| `POST /electronics/ohm` | Dadas 2 magnitudes (V, I, R) calcula la 3.ª y la potencia |
| `POST /electronics/voltage-divider` | Vout de un divisor resistivo |
| `POST /electronics/resistor-color-code` | Decodifica bandas de 4/5 colores |
| `POST /electronics/battery-runtime` | Autonomía de batería con factor de eficiencia |
| `POST /robotics/servo-pulse` | Ángulo → pulso PWM (µs) y ciclo útil a 50 Hz |
| `POST /robotics/differential-drive` | Velocidades y RPM de cada rueda de un robot diferencial |
| `GET /health` | Estado del servicio |

Documentación interactiva: `http://localhost:8000/docs`

### Arquitectura (separación de responsabilidades)
```
app/
├── main.py          # Ensambla la app, manejo global de errores
├── config.py        # Configuración y límites (variables de entorno)
├── schemas.py       # Validación de entradas/salidas (Pydantic)
├── routers/         # Capa HTTP (electronics.py, robotics.py)
└── services/        # Lógica pura, sin dependencias de FastAPI
tests/test_api.py    # 13 pruebas (pytest)
.github/
├── copilot-instructions.md
└── skills/electronics-robotics-assistant/
    ├── SKILL.md
    ├── references/ (formulas.md, safety.md)
    └── scripts/call_api.py
```

## 2. Ejecución
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
pytest -q
```

## 3. Propósito y funcionamiento de la skill
`electronics-robotics-assistant` sigue el estándar **Agent Skills**: carpeta con `SKILL.md` (frontmatter `name` + `description`), más `references/` y `scripts/` cargados bajo demanda (*progressive disclosure*).

- **Descripción semántica**: enumera los casos concretos (qué resistencia uso, autonomía, pulso de servo…) y también cuándo *no* usarla, para activarse con precisión.
- **Contenido**: flujo obligatorio, tabla de endpoints, formato de respuesta y reglas de seguridad.

## 4. Cómo modifica el comportamiento del agente
| Sin la skill | Con la skill |
|---|---|
| Calcula de memoria; puede errar o no usar valores comerciales | Llama a la API y entrega valor E12 verificado |
| Asume datos faltantes (ej. Vf del LED) | Pregunta o declara explícitamente el supuesto |
| Ignora límites de potencia/corriente | Revisa `warnings` y `references/safety.md` |
| Formato de respuesta variable | Formato fijo: resultado → procedimiento → componente → seguridad |
| Si falla la fuente, inventa | Informa el fallo y marca la fórmula como *no verificada* |

**Prueba sugerida**: pedir al agente *"¿Qué resistencia necesito para un LED rojo con 5 V a 10 mA?"* con y sin la skill (ver sección 5).

