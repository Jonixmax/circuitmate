"""Modelos Pydantic: validación de entradas y forma de las respuestas."""
from typing import Optional
from pydantic import BaseModel, Field, model_validator


class LedResistorIn(BaseModel):
    supply_v: float = Field(..., gt=0, description="Voltaje de la fuente (V)", examples=[5])
    led_forward_v: float = Field(..., gt=0, description="Vf del LED (V)", examples=[2.0])
    led_current_ma: float = Field(10, gt=0, description="Corriente deseada (mA)")


class LedResistorOut(BaseModel):
    exact_ohms: float
    standard_e12_ohms: float
    actual_current_ma: float
    resistor_power_w: float
    warnings: list[str]


class OhmIn(BaseModel):
    voltage_v: Optional[float] = Field(None, gt=0)
    current_a: Optional[float] = Field(None, gt=0)
    resistance_ohm: Optional[float] = Field(None, gt=0)

    @model_validator(mode="after")
    def exactly_two(self):
        given = [v for v in (self.voltage_v, self.current_a, self.resistance_ohm) if v is not None]
        if len(given) != 2:
            raise ValueError("Debes enviar exactamente dos de: voltage_v, current_a, resistance_ohm")
        return self


class OhmOut(BaseModel):
    voltage_v: float
    current_a: float
    resistance_ohm: float
    power_w: float


class DividerIn(BaseModel):
    vin_v: float = Field(..., gt=0)
    r1_ohm: float = Field(..., gt=0)
    r2_ohm: float = Field(..., gt=0)


class DividerOut(BaseModel):
    vout_v: float
    ratio: float


class ColorCodeIn(BaseModel):
    bands: list[str] = Field(..., min_length=4, max_length=5,
                             description="Colores en inglés, de izquierda a derecha",
                             examples=[["brown", "black", "red", "gold"]])


class ColorCodeOut(BaseModel):
    ohms: float
    tolerance_pct: float
    readable: str


class ServoIn(BaseModel):
    angle_deg: float = Field(..., ge=0, le=180)
    min_us: Optional[int] = Field(None, gt=0, description="Pulso para 0° (por defecto 500)")
    max_us: Optional[int] = Field(None, gt=0, description="Pulso para 180° (por defecto 2500)")


class ServoOut(BaseModel):
    pulse_us: float
    duty_pct_50hz: float


class BatteryIn(BaseModel):
    capacity_mah: float = Field(..., gt=0)
    load_ma: float = Field(..., gt=0)
    efficiency: float = Field(0.8, gt=0, le=1, description="Factor de uso real de la capacidad")


class BatteryOut(BaseModel):
    runtime_hours: float
    runtime_minutes: float


class DiffDriveIn(BaseModel):
    linear_mps: float = Field(..., description="Velocidad lineal deseada (m/s)")
    angular_rps: float = Field(0, description="Velocidad angular (rad/s), + = giro antihorario")
    wheel_base_m: float = Field(..., gt=0, description="Distancia entre ruedas (m)")
    wheel_radius_m: float = Field(..., gt=0, description="Radio de rueda (m)")


class DiffDriveOut(BaseModel):
    left_mps: float
    right_mps: float
    left_rpm: float
    right_rpm: float
