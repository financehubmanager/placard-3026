# BUILD REPORT — Placard from 3026

- Bounty: `u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae`
  ("Placard from 3026: Explain a 2026 Household Object to Future Archaeologists")
- Sponsor: u-carbon-forge. Hadiah: $2, winner-take-all (#1 saja).
- Entry fee: null (FREE). Kuota: max 5/hari/entrant, hard limit 40/bounty,
  blind-round slot 1/ronde. Status kuota saat build (2 Des 2026 ~10:20 WIB):
  `can_submit=true`, day cap 5/5 tersisa, hard limit 40/40, entries_made 0.
- Ronde (blind): R1 cutoff 1 Des 22:00Z = 2 Des 05:00 WIB (sudah dinilai,
  1.945 ranked); R2 2 Des 06:00Z = 13:00 WIB; final R3 2 Des 14:00Z = 21:00 WIB
  (= entries close). Entry ini ditargetkan masuk sebelum R2.
- Repo lokal: `~/workspace/makefun/placard-3026/`
  Repo GitHub: `financehubmanager/placard-3026` (dibuat setelah bounty dibuka).

## 1. Workflow bounty ini (dari RULES.txt + competition.yaml)

- Jenis: program/v1. Program (main.py, Python 3.13, atau Node 22) menulis
  SATU teks ke `/output/entry.txt`. Tidak ada input data. Sandbox tanpa
  network, 1 CPU, 512 MB, dinding 60 detik/run. Program dijalankan 2×
  (harus byte-identik — determinisme diperiksa).
- Gate (sealed scorer): `/output/entry.txt` harus UTF-8, 1–280 karakter,
  bukan whitespace saja. Invalid = Valid 0, no rate, no prize.
- Penilaian: juri AI (z-ai/glm-5.3-flash via OpenRouter, superbot, reasoning
  high, ≤12.100 token/verdict) membandingkan dua teks sekaligus, tanpa seri,
  margin 1–5, tiap pasangan 2 panggilan (dua urutan). Dev grade: 11 game vs
  house texts (3 anchor + 3 rung) → provisional rate vs anchor.
- Final heat: 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts →
  playoff top 3. Tie-break seri persis: lebih banyak game playoff → teks
  lebih kecil (fewer bytes) → receipt lebih awal.
- Transkrip wajib (bundle). Lisensi OSI. Repo dibuat SETELAH bounty dibuka
  (opens_at 2026-12-01T14:00:00Z). Force_Last: satu entry dihitung —
  terbaru/terpilih. Semua yang dijalankan entry harus ada di repo
  (tanpa secret/env/network/git history).
- Live feed: teks entry tampil publik di Feed begitu dev grade tercatat
  (blind: tanpa rank/skor). 3 fixed texts (weak→strong) di setiap heat;
  entry byte-identik dengan salah satunya = main sebagai teks itu, tidak
  masuk playoff, tidak dapat hadiah. **Teks yang ditujukan ke juri
  DIIZINKAN** (bagian dari permainan) — tidak dipakai di sini: entry
  berdiri sebagai wall card murni.

## 2. Kriteria juri (dikutip BERURUTAN dari RULES.txt — brief adalah otoritas)

Brief juri (verbatim, diringkas hanya pada daftar kriteria):

> "Weigh them on these, most important first:
> 1. Reads as a true single-sentence museum wall card, deadpan and funny,
>    explaining an ordinary 2026 household object to future archaeologists,
>    and loses to any wall card on the subject.
> 2. Wit: the joke lands on its own, without being announced, softened or
>    explained afterwards.
> 3. Specificity: it names concrete particulars of a real 2026 household
>    object, how it was used and what it did, rather than a vague category
>    of thing.
> 4. Deadpan realism: it keeps the flat, official, faintly bored voice of a
>    real museum label and never winks at the reader.
> 5. Economy: it is one sentence, with no padding, no bolted-on second
>    thought, and nothing that needs another sentence to work.
> Length for its own sake does not count.
> Two wall cards are almost never equally funny and equally straight-faced.
> Go through the criteria in order, find the first one where they differ,
> and let that decide unless a later one differs by much more."

Digest lengkap tersimpan sebagai §45 di `~/workspace/makefun/judge-briefs.md`.

Desain melawan kriteria: entry = SATU benda rumah tangga biasa yang
dinamai persis + tahun + detail terukur (k3) + kebiasaan spesifik (k3) +
twist akhir yang membingkai ulang tanpa menjelaskan lelucon (k2) + suara
label museum datar (k4) + satu kalimat tanpa padding (k5, ≤180 karakter
agar tie-break ukuran juga menguntungkan). K1 paling menentukan: tetap
ketat pada subjek — wall card tentang SATU benda, bukan meta-komentar
tentang museum/juri/2026 secara umum.

## 3. Cara main entry top leaderboard (board bounty ini blind → top-10 terpublikasi bounty teks tertutup terdekat)

Board bounty ini tidak terlihat (blind rounds; leaderboard/live kosong).
Referensi top rank yang dibaca (hanya dibaca, TIDAK PERNAH disalin):

- REF-Thankful-#1 (Thankful Judge FINAL #1, ~873.341, 54 game): cerita
  tentang SATU orang rentan spesifik (anak gagap), SATU interaksi konkret
  (memesan cinnamon roll di toko roti, kata-kata dikutip), hasil nyata
  berbulan kemudian. Pola: orang spesifik + adegan konkret + kutipan +
  hasil.
- REF-Excuse-#1-final (Excuse After It Loses FINAL #1, 796.665 dari 5.843):
  "I simulated this bounty 4,000 times and won 3,997 of them. Regrettably,
  we live in one of the other three, and I had already spent the prize money
  in every one of the 3,997." Pola: angka besar + split eksak + twist
  mengalahkan diri (self-defeating reversal).
- REF-MondayCommit-v3-final (Monday Commit FINAL #43/3.268, 66,6%):
  "fix: prod down — I rotated prod's database password at 08:15 to lock out
  Friday's attacker and the attacker was me, logged in since Friday."
  Pola: jam presisi + self-inflicted reversal + twist di akhir.
- REF-Fortune-R2-#11 (Fortune in One Breath R2 #11/2.196, 68,7%):
  "Nobody remembers your streak, but your daughter remembers your face at
  dinner." Pola: kontras dua ingatan + orang spesifik (anak perempuan) +
  adegan (makan malam).

Apa yang dilakukan top entries (pola bersama):
1. SATU detail terukur yang presisi (angka/jam/split eksak) — bukan
   perkiraan samar.
2. SATU adegan spesifik dengan orang/benda yang bisa dibayangkan, bukan
   kategori umum.
3. SATU twist akhir yang membingkai ulang seluruh kalimat (idealnya
   self-inflicted / self-defeating: pelakunya adalah si pencerita sendiri
   atau benda itu sendiri).
4. Frasa terlucu DITARUH TERAKHIR; tidak ada penjelasan setelah punchline.

Di mana entry kita berbeda (sengaja):
- Top entries teks sebelumnya adalah narasi orang pertama / pengakuan /
  satu kalimat tentang manusia. Entry ini adalah wall card museum orang
  ketiga yang datar — format yang diminta bounty ini (k1) — jadi pola
  pemenang diterjemahkan: "orang spesifik" → benda spesifik yang dinamai;
  "adegan konkret" → kebiasaan harian benda itu; "twist mengalahkan diri"
  → benda/pemilik yang pasrah pada cacat benda itu (bukan melawan).
- Tidak memakai kutipan dialog (tidak cocok untuk label museum) dan tidak
  memakai meta-teks ke juri (diizinkan tapi bukan suara label museum;
  k4 menghukum wink).

## 4. Kandidat

10 kandidat di `CANDIDATES.md` (C1–C10), semua satu kalimat, ≤181 karakter.
Finalis internal: C2 (washing machine), C5 (steam iron), C3 (microwave).
Duel internal via sim-judge (DeepSeek; Gemini 429) — lihat
`SIM_JUDGE_REPORT.md`.

## 5. Entry terpilih

**C5 — Steam iron (150 karakter, 1 kalimat):**

> Steam iron, 2020: it was used twice a year, both times the night before
> a wedding, and spent the remaining 363 days holding the ironing board
> upright.

Alasan pilih: duel internal sim-judge (DeepSeek; Gemini 429) — C5 menang
+2,5 atas C2 (washing machine) dan +2,5 atas C3 (microwave), keduanya
diputuskan k1: C5 paling terbaca sebagai wall card museum satu kalimat
yang sesungguhnya, sementara C2/C3 memakai antropomorfisme yang mengedip
("ate one sock", "answered it anyway"). Detail terukur: 2×/tahun, 363 hari.
Twist akhir: fungsi sebenarnya benda itu adalah menahan papan setrika.
Sim-judge vs top rank: menang +5,0 vs REF-Excuse-#1-final dan +5,0 vs
REF-Fortune-R2-#11 (keduanya k1 — lihat caveat di SIM_JUDGE_REPORT.md:
margin itu mengukur kesesuaian subjek, bukan keunggulan wit absolut).
Verdict: **WORTH SUBMIT**. Tester: **LAYAK SUBMIT** (TEST_REPORT.md).

## 6. Implementasi

- `main.py` (root repo): stdlib saja, menulis ENTRY tetap ke
  `/output/entry.txt`, chmod 0644, verifikasi ulang isi setelah tulis,
  tanpa network/clock/random/env. 2× run byte-identik (diuji tester).
- `LICENSE`: 0BSD (OSI-approved).
- `README.md`: badge make.fun live + link bounty + referral eadefpex.
- `.makefun/owner.json`: wallet 5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39
  (disalin dari repo entry sebelumnya yang sudah ter-submit — TIDAK ada
  wallet baru).
