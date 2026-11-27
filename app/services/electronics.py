"""Lógica pura de electrónica. No depende de FastAPI (fácil de probar y reutilizar)."""
import math
from app.config import settings

E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]

DIGITS = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4,
          "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}
MULTIPLIERS = {**{c: 10 ** d for c, d in DIGITS.items()}, "gold": 0.1, "silver": 0.01}
TOLERANCES = {"brown": 1, "red": 2, "green": 0.5, "blue": 0.25, "violet": 0.1,
              "grey": 0.05, "gold": 5, "silver": 10}


def next_e12(value: float) -> float:
    """Menor valor estándar E12 que sea >= value."""
    exp = math.floor(math.log10(value))
    for e in (exp, exp + 1):
        for base in E12:
            candidate = round(base * 10 ** e, 6)
            if candidate >= value - 1e-9:
                return candidate
    raise ValueError("No se pudo calcular el valor estándar")


def led_resistor(supply_v: float, led_forward_v: float, led_current_ma: float) -> dict:
    if supply_v <= led_forward_v:
        raise ValueError("El voltaje de la fuente debe ser mayor que el Vf del LED")
    i = led_current_ma / 1000
    exact = (supply_v - led_forward_v) / i
    std = next_e12(exact)
    real_i = (supply_v - led_forward_v) / std
    power = real_i ** 2 * std
    warnings = []
    if led_current_ma > settings.led_max_safe_ma:
        warnings.append(f"Corriente {led_current_ma} mA supera {settings.led_max_safe_ma} mA: riesgo para un LED estándar.")
    if power > settings.resistor_power_rating_w:
        warnings.append(f"La resistencia disipa {power:.3f} W: usa una de mayor potencia.")
    return {"exact_ohms": round(exact, 2), "standard_e12_ohms": std,
            "actual_current_ma": round(real_i * 1000, 2),
            "resistor_power_w": round(power, 4), "warnings": warnings}


def ohm(voltage_v=None, current_a=None, resistance_ohm=None) -> dict:
    if voltage_v is None:
        voltage_v = current_a * resistance_ohm
    elif current_a is None:
        current_a = voltage_v / resistance_ohm
    else:
        resistance_ohm = voltage_v / current_a
    return {"voltage_v": round(voltage_v, 6), "current_a": round(current_a, 6),
            "resistance_ohm": round(resistance_ohm, 6),
            "power_w": round(voltage_v * current_a, 6)}


def voltage_divider(vin_v: float, r1_ohm: float, r2_ohm: float) -> dict:
    ratio = r2_ohm / (r1_ohm + r2_ohm)
    return {"vout_v": round(vin_v * ratio, 4), "ratio": round(ratio, 4)}


def decode_color_code(bands: list[str]) -> dict:
    b = [x.strip().lower() for x in bands]
    unknown = [x for x in b if x not in MULTIPLIERS and x not in TOLERANCES]
    if unknown:
        raise ValueError(f"Colores no reconocidos: {unknown}")
    n_digits = len(b) - 2
    try:
        digits = "".join(str(DIGITS[c]) for c in b[:n_digits])
        mult = MULTIPLIERS[b[n_digits]]
        tol = TOLERANCES[b[n_digits + 1]]
    except KeyError as exc:
        raise ValueError(f"Color inválido en esa posición: {exc.args[0]}") from exc
    ohms = int(digits) * mult
    return {"ohms": ohms, "tolerance_pct": tol, "readable": _fmt_ohms(ohms, tol)}


def _fmt_ohms(v: float, tol: float) -> str:
    for div, unit in ((1e6, "MΩ"), (1e3, "kΩ")):
        if v >= div:
            return f"{v / div:g} {unit} ±{tol:g}%"
    return f"{v:g} Ω ±{tol:g}%"


def battery_runtime(capacity_mah: float, load_ma: float, efficiency: float = 0.8) -> dict:
    hours = capacity_mah * efficiency / load_ma
    return {"runtime_hours": round(hours, 2), "runtime_minutes": round(hours * 60, 1)}
