from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.routers import health, tokens

app = FastAPI(
    title="yumiko-dex-screener",
    version="0.1",
    description="Data & analisis token DEX. TIDAK ada sinyal beli/jual.",
)


@app.exception_handler(HTTPException)
def http_exception_handler(
    request: Request, exc: HTTPException
) -> JSONResponse:
    """Ubah HTTPException jadi bentuk bare sesuai API_SPEC.md.

    { "error": { "code": ..., "message": ... } }

    Router sudah mengirim detail berbentuk {code, message}; handler ini
    membungkusnya jadi {"error": detail} supaya konsisten di semua endpoint.
    """
    detail = exc.detail
    if isinstance(detail, dict) and "code" in detail:
        body = {"error": detail}
    else:
        body = {
            "error": {
                "code": "HTTP_ERROR",
                "message": str(detail),
            }
        }
    return JSONResponse(status_code=exc.status_code, content=body)


@app.exception_handler(RequestValidationError)
def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Error validasi Pydantic -> 400 dengan bentuk error yang sama."""
    return JSONResponse(
        status_code=400,
        content={
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Parameter request tidak valid.",
            }
        },
    )


app.include_router(health.router)
app.include_router(tokens.router)
