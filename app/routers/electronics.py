from fastapi import APIRouter
from app import schemas
from app.services import electronics as svc

router = APIRouter(prefix="/electronics", tags=["Electrónica"])


@router.post("/led-resistor", response_model=schemas.LedResistorOut, summary="Resistencia para un LED")
def led_resistor(body: schemas.LedResistorIn):
    """Calcula R = (Vs − Vf) / I, la sube al valor E12 comercial y verifica potencia y corriente."""
    return svc.led_resistor(**body.model_dump())


@router.post("/ohm", response_model=schemas.OhmOut, summary="Ley de Ohm")
def ohm(body: schemas.OhmIn):
    """Envía dos magnitudes (V, I, R) y obtén la tercera más la potencia."""
    return svc.ohm(**body.model_dump())


@router.post("/voltage-divider", response_model=schemas.DividerOut, summary="Divisor de voltaje")
def divider(body: schemas.DividerIn):
    """Vout = Vin · R2 / (R1 + R2)."""
    return svc.voltage_divider(**body.model_dump())


@router.post("/resistor-color-code", response_model=schemas.ColorCodeOut, summary="Código de colores")
def color_code(body: schemas.ColorCodeIn):
    """Decodifica resistencias de 4 o 5 bandas (colores en inglés)."""
    return svc.decode_color_code(body.bands)


@router.post("/battery-runtime", response_model=schemas.BatteryOut, summary="Autonomía de batería")
def battery(body: schemas.BatteryIn):
    """Horas = capacidad · eficiencia / consumo."""
    return svc.battery_runtime(**body.model_dump())
