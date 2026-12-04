# yumiko-dex-screener — API Spec v0.1

## Prinsip
- Data & analisis saja. TIDAK ada sinyal beli/jual.
- Semua response JSON.
- Semua error punya bentuk konsisten.

## Endpoints

### 1. GET /health
Cek server hidup + status provider.
200 → { "status": "ok", "provider": "dexscreener", "cached_pairs": 12 }

### 2. GET /tokens/{chain_id}/{token_address}
Data satu token (pool likuiditas terbesar).
200 → {
  "chain_id": "solana",
  "symbol": "JUP",
  "name": "Jupiter",
  "price_usd": 0.85,
  "liquidity_usd": 1200000.0,
  "volume_h24": 3400000.0,
  "price_change_h24": -2.3,
  "txns_h24": { "buys": 1200, "sells": 1500 },
  "pools_count": 7,
  "fetched_at": "2026-12-04T13:00:00Z"
}
404 → token tidak ditemukan

### 3. GET /tokens/{chain_id}/{token_address}/summary
Data token + analisis AI.
200 → { "data": { ...sama seperti #2... },
        "summary": "...",
        "flags": ["low_liquidity", "sell_pressure"],
        "disclaimer": "Bukan nasihat finansial." }
503 → provider LLM down (data tetap dikirim, summary: null)

### 4. GET /trending
Token yang lagi ramai. Pakai /tokens/v1 (max 30 sekaligus).
200 → { "tokens": [ ...ringkas... ], "fetched_at": "..." }

## Bentuk error (semua endpoint)
{ "error": { "code": "TOKEN_NOT_FOUND", "message": "..." } }

## Aturan
- Semua angka uang pakai float USD, BUKAN string.
- Field yang tidak tersedia di provider → null, jangan 0.
- Cache TTL: 30 detik untuk harga.
