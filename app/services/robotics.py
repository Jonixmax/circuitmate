"""Lógica pura de robótica."""
import math
from app.config import settings


def servo_pulse(angle_deg: float, min_us: int | None = None, max_us: int | None = None) -> dict:
    lo = min_us or settings.servo_min_us
    hi = max_us or settings.servo_max_us
    if hi <= lo:
        raise ValueError("max_us debe ser mayor que min_us")
    pulse = lo + (hi - lo) * angle_deg / 180
    return {"pulse_us": round(pulse, 1), "duty_pct_50hz": round(pulse / 20000 * 100, 2)}


def diff_drive(linear_mps: float, angular_rps: float, wheel_base_m: float, wheel_radius_m: float) -> dict:
    left = linear_mps - angular_rps * wheel_base_m / 2
    right = linear_mps + angular_rps * wheel_base_m / 2
    to_rpm = lambda v: v / (2 * math.pi * wheel_radius_m) * 60
    return {"left_mps": round(left, 4), "right_mps": round(right, 4),
            "left_rpm": round(to_rpm(left), 1), "right_rpm": round(to_rpm(right), 1)}
