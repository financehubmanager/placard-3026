# TEST REPORT — Placard from 3026 (tester independen)

- Entry: C5 — "Steam iron, 2020: it was used twice a year, both times the
  night before a wedding, and spent the remaining 363 days holding the
  ironing board upright."
- Repo: `~/workspace/makefun/placard-3026/`, file `main.py`.
- Tanggal uji: 2 Des 2026 ~10:50 WIB. Tester: verifikasi independen
  (langkah terpisah dari builder).

## Pemeriksaan

| # | Uji | Hasil |
|---|-----|-------|
| 1 | `python3 main.py` 2×, bandingkan byte | BYTE-IDENTIK (cmp bersih) |
| 2 | Gate panjang: 1–280 karakter UTF-8 | 150 karakter / 150 byte — LULUS |
| 3 | Bukan whitespace saja | LULUS (strip non-empty) |
| 4 | Satu kalimat | 1 tanda titik — LULUS |
| 5 | Mode file output | 0644 — LULUS |
| 6 | Tanpa trailing newline | Tidak ada — LULUS (byte-identik dengan ENTRY) |
| 7 | `py_compile main.py` | OK |
| 8 | Tanpa network/clock/random/env | Hanya `import os` (makedirs/chmod) + open() ke /output — LULUS |
| 9 | Entry ≠ 3 fixed texts house (bukan salinan) | Teks orisinal, bukan dari referensi mana pun — LULUS |
| 10 | Karakter non-ASCII | Tidak ada (murni ASCII) — aman untuk gate UTF-8 |

## Cacat

Tidak ada. Tidak ada FIX_REPORT yang diperlukan.

## Verdict tester

**LAYAK SUBMIT.** Entry memenuhi gate (150 karakter, satu kalimat,
deterministik byte-identik 2× run) dan tidak melanggar aturan kit
(tanpa network/clock/random/env; semua yang dijalankan ada di repo).
