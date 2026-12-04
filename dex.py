import httpx

DEXSCREENER_TOKEN_PAIRS_URL = (
    "https://api.dexscreener.com/token-pairs/v1/{chain_id}/{token_address}"
)
REQUEST_TIMEOUT_SECONDS = 10.0  # Timeout wajar; DexScreener biasanya cepat


class ProviderError(Exception):
    """Provider DexScreener gagal (network error / timeout / status non-2xx).

    Dibuat terpisah supaya router bisa memetakan ke 503, bukan 500:
    ini bukan kesalahan server kita.
    """


def fetch_token_pools(chain_id: str, token_address: str) -> list[dict]:
    """Ambil semua pool untuk satu token dari DexScreener.

    Catatan penting: DexScreener membalas 200 + [] kalau chain/token tidak
    ada (tidak pernah 404). Jadi list kosong berarti token tidak ditemukan.
    """
    url = DEXSCREENER_TOKEN_PAIRS_URL.format(
        chain_id=chain_id,
        token_address=token_address,
    )

    try:
        response = httpx.get(url, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
    except httpx.HTTPError as exc:
        # httpx.HTTPError mencakup timeout, connection error, dan status non-2xx.
        raise ProviderError(str(exc)) from exc

    payload = response.json()

    # Jaga-jaga: kalau provider balas bukan list, anggap tidak ada pool.
    if not isinstance(payload, list):
        return []

    return payload
