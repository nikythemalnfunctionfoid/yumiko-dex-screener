from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict:
    """Liveness check + provider status.

    Returns a JSON body as defined in API_SPEC.md #1:
    { "status": "ok", "provider": "dexscreener", "cached_pairs": 12 }

    ``cached_pairs`` is 0 for now because no cache layer exists yet.
    It will be wired to the 30s TTL price cache (API_SPEC.md "Aturan")
    once that lands.
    """
    return {
        "status": "ok",
        "provider": "dexscreener",
        "cached_pairs": 0,
    }
