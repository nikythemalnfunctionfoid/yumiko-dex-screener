from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException

from app.schemas.token import TokenResponse, TxnsH24
from app.services.dex import ProviderError, fetch_token_pools

router = APIRouter(tags=["tokens"])


def _as_float(value: object) -> float | None:
    """Konversi aman ke float. Provider kirim string ("0.2285") atau None."""
    if value is None or value == "":
        return None
    try:
        return float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None


def _liquidity_usd(pool: dict) -> float | None:
    """liquidity itu objek {base, quote, usd}, bukan angka. Ambil .usd."""
    liquidity = pool.get("liquidity")
    if not isinstance(liquidity, dict):
        return None  # liquidity kosong/null -> null, JANGAN 0
    return _as_float(liquidity.get("usd"))


def _select_primary_pool(pools: list[dict]) -> dict:
    """Pilih pool dengan liquidity.usd terbesar.

    Pool tanpa liquidity pakai sort key -1 supaya tidak menang dan tidak
    bikin TypeError waktu membandingkan.
    """
    def sort_key(pool: dict) -> float:
        value = _liquidity_usd(pool)
        return value if value is not None else -1.0

    return max(pools, key=sort_key)


def _build_txns_h24(pool: dict) -> TxnsH24:
    """txns itu nested 2 level: {h24: {buys, sells}}."""
    txns = pool.get("txns") or {}
    h24 = txns.get("h24") or {}
    buys = h24.get("buys")
    sells = h24.get("sells")
    return TxnsH24(
        buys=int(buys) if buys is not None else None,
        sells=int(sells) if sells is not None else None,
    )


def _not_found(chain_id: str, token_address: str) -> HTTPException:
    """404 dengan bentuk error bare sesuai API_SPEC.md."""
    return HTTPException(
        status_code=404,
        detail={
            "code": "TOKEN_NOT_FOUND",
            "message": (
                f"Token {token_address} tidak ditemukan di chain {chain_id}."
            ),
        },
    )


@router.get("/tokens/{chain_id}/{token_address}", response_model=TokenResponse)
def get_token(chain_id: str, token_address: str) -> TokenResponse:
    """Data satu token dari pool likuiditas terbesar (API_SPEC.md #2)."""
    try:
        pools = fetch_token_pools(chain_id, token_address)
    except ProviderError as exc:
        # Provider down/timeout bukan salah kita -> 503, bukan 500.
        raise HTTPException(
            status_code=503,
            detail={
                "code": "PROVIDER_UNAVAILABLE",
                "message": f"DexScreener tidak bisa dihubungi: {exc}",
            },
        ) from exc

    if not pools:
        # DexScreener balas 200 + [] untuk token tidak ada -> kita yang 404.
        raise _not_found(chain_id, token_address)

    primary = _select_primary_pool(pools)
    base_token = primary.get("baseToken") or {}
    volume = primary.get("volume") or {}
    price_change = primary.get("priceChange") or {}

    return TokenResponse(
        chain_id=primary.get("chainId") or chain_id,
        symbol=base_token.get("symbol"),
        name=base_token.get("name"),
        price_usd=_as_float(primary.get("priceUsd")),
        liquidity_usd=_liquidity_usd(primary),
        volume_h24=_as_float(volume.get("h24")),
        price_change_h24=_as_float(price_change.get("h24")),
        txns_h24=_build_txns_h24(primary),
        pools_count=len(pools),
        fetched_at=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    )
