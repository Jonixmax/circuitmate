from fastapi import APIRouter
from app import schemas
from app.services import robotics as svc

router = APIRouter(prefix="/robotics", tags=["Robótica"])


@router.post("/servo-pulse", response_model=schemas.ServoOut, summary="Ángulo → pulso PWM de servo")
def servo(body: schemas.ServoIn):
    """Convierte 0–180° a ancho de pulso en µs y ciclo útil a 50 Hz."""
    return svc.servo_pulse(**body.model_dump())


@router.post("/differential-drive", response_model=schemas.DiffDriveOut, summary="Cinemática diferencial")
def diff_drive(body: schemas.DiffDriveIn):
    """Velocidades (m/s y RPM) de cada rueda para un v y ω deseados."""
    return svc.diff_drive(**body.model_dump())
