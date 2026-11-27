"""Configuración centralizada (sin dependencias extra: solo variables de entorno)."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "CircuitMate API"
    version: str = "1.0.0"
    api_prefix: str = "/api/v1"
    # Límites de seguridad usados por los servicios
    led_max_safe_ma: float = float(os.getenv("LED_MAX_SAFE_MA", "20"))
    resistor_power_rating_w: float = float(os.getenv("RESISTOR_POWER_W", "0.25"))
    servo_min_us: int = int(os.getenv("SERVO_MIN_US", "500"))
    servo_max_us: int = int(os.getenv("SERVO_MAX_US", "2500"))


settings = Settings()
