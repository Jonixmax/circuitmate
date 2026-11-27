from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.config import settings
from app.routers import electronics, robotics

app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="Cálculos fiables de electrónica y robótica para usuarios y agentes de IA.",
)

app.include_router(electronics.router, prefix=settings.api_prefix)
app.include_router(robotics.router, prefix=settings.api_prefix)


@app.exception_handler(ValueError)
async def value_error_handler(_: Request, exc: ValueError):
    """Los errores de dominio (p. ej. Vs <= Vf) se devuelven como 422 legibles."""
    return JSONResponse(status_code=422, content={"detail": str(exc)})


@app.get("/health", tags=["Sistema"])
def health():
    return {"status": "ok", "version": settings.version}
