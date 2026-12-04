<div align="center">

![Yumiko](https://media.giphy.com/media/BSx6mzbW1ew7K/giphy.gif)

# 🌸 yumiko-dex-screener

**A DEX token screener API — dibungkus rapi, dianalisis AI.**

<sub>Signal? No. Data & analysis? Yes. 🍡</sub>

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![License](https://img.shields.io/badge/license-MIT-pink?style=flat-square)](#-license)
[![Status](https://img.shields.io/badge/status-wip-ff69b4?style=flat-square)](#-roadmap)

<sub><i>"Senpai, your liquidity is a little thin... 🥺"</i></sub>

</div>

---

## 🌙 Apa ini?

`yumiko-dex-screener` adalah **API proxy** yang membungkus data publik
[DexScreener](https://dexscreener.com) jadi bentuk yang bersih, konsisten,
dan siap dipakai — plus **lapisan analisis AI** yang menjelaskan kondisi
token dalam bahasa manusia.

**Bukan** trading bot. **Bukan** sinyal beli/jual.
Tidak ada rekomendasi. Cuma data yang dirapikan dan dijelaskan.

```text
DexScreener (JSON berantakan)
        │
        ▼
   yumiko-dex-screener
   ├── validasi input
   ├── normalisasi tipe
   ├── pilih pool paling likuid
   └── ringkasan AI
        │
        ▼
   JSON rapi + penjelasan 🍵
