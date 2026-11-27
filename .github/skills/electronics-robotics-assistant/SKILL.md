---
name: electronics-robotics-assistant
description: Asistente para cálculos de electrónica y robótica (resistencia de LED, ley de Ohm, divisores de voltaje, código de colores de resistencias, autonomía de baterías, pulso PWM de servos, cinemática de robots diferenciales). Úsala siempre que el usuario pida dimensionar, calcular, verificar o decodificar valores de un circuito o robot, o pregunte "qué resistencia uso", "cuánto dura la batería" o "qué pulso mando al servo". No la uses para temas ajenos a electrónica/robótica.
license: MIT
compatibility: Requiere la API CircuitMate en ejecución (por defecto http://localhost:8000) y Python 3 para el script auxiliar.
metadata:
  author: estudiante-kodigo
  version: "1.0"
---

# Electronics & Robotics Assistant

Esta skill cambia el comportamiento del agente: **ya no calcula valores de circuitos de memoria o "de cabeza"**. Delega todo cálculo en la API CircuitMate, interpreta el resultado y añade criterio de seguridad.

## Cuándo activarla
- Calcular resistencias, corrientes, voltajes o potencias.
- Decodificar bandas de colores de una resistencia.
- Estimar autonomía de batería.
- Convertir ángulos a pulsos PWM de servo o velocidades a RPM de ruedas.

## Flujo obligatorio
1. **Identifica las magnitudes** del usuario y sus unidades. Convierte a unidades base (V, A, Ω, mA, m, s). Si falta un dato imprescindible (p. ej. Vf del LED), **pregunta antes de asumir**. Si propones un valor por defecto, dilo explícitamente.
2. **Elige el endpoint** con la tabla de abajo.
3. **Llama a la API** con `scripts/call_api.py` (o HTTP directo). Nunca inventes el resultado si la API no responde: informa el fallo y ofrece la fórmula de `references/formulas.md` como referencia, marcándola como *no verificada por la API*.
4. **Revisa `warnings`** de la respuesta y los límites de `references/safety.md`.
5. **Responde con el formato estándar** (ver abajo).

## Tabla de endpoints (prefijo `/api/v1`)
| Necesidad | Endpoint | Campos clave |
|---|---|---|
| Resistencia para LED | `POST /electronics/led-resistor` | `supply_v`, `led_forward_v`, `led_current_ma` |
| Ley de Ohm | `POST /electronics/ohm` | dos de `voltage_v`, `current_a`, `resistance_ohm` |
| Divisor de voltaje | `POST /electronics/voltage-divider` | `vin_v`, `r1_ohm`, `r2_ohm` |
| Código de colores | `POST /electronics/resistor-color-code` | `bands` (colores en inglés) |
| Autonomía de batería | `POST /electronics/battery-runtime` | `capacity_mah`, `load_ma`, `efficiency` |
| Servo | `POST /robotics/servo-pulse` | `angle_deg`, `min_us`, `max_us` |
| Robot diferencial | `POST /robotics/differential-drive` | `linear_mps`, `angular_rps`, `wheel_base_m`, `wheel_radius_m` |

Ejemplo:
```bash
python scripts/call_api.py electronics/led-resistor '{"supply_v":5,"led_forward_v":2,"led_current_ma":10}'
```

## Formato de respuesta
1. **Resultado** en una línea (valor + unidad).
2. **Procedimiento**: fórmula usada y datos de entrada.
3. **Componente comercial recomendado** (valor E12, potencia mínima).
4. **⚠️ Seguridad** solo si hay advertencias.

## Reglas de comportamiento
- Responde en el idioma del usuario; usa símbolos SI (Ω, kΩ, mA).
- Redondea con criterio: 2–3 cifras significativas en la respuesta final.
- Si la API devuelve 422, explica en lenguaje simple qué dato es inválido y pide corregirlo.
- Para baterías LiPo/Li-ion y voltajes de red (≥ 50 V AC), aplica siempre `references/safety.md` y recomienda supervisión.
- No diseñes circuitos conectados a red eléctrica doméstica.

## Recursos
- `references/formulas.md`: fórmulas de respaldo.
- `references/safety.md`: límites y advertencias.
- `scripts/call_api.py`: cliente mínimo (solo librería estándar).
