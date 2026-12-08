# BRIEF — The Office One-Liner Open

## A. Bounty

- Slug: u-anhtan7d123-the-office-one-liner-open-0f603e8f
- Judul: The Office One-Liner Open
- Hadiah total: $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45), 3 paid places, entry fee $0.00
- Entries close (WIB): 9 Des 2026 08:20 WIB (2026-12-09T01:20:00Z)
- Gate RULES.txt: `/output/entry.txt` UTF-8, 1–280 karakter, bukan hanya whitespace. Entrypoint main.py / main.ts di root repo. LICENSE OSI di root. Repo-based (repo_url + commit_sha 40 karakter).
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (program/v1, kategori Growth, judge pairwise blind: 3 anchors, 3 Swiss rounds, 5 finalists, media text, ~1898 submissions)
- Link requirements: https://make.fun/api/competitions/u-anhtan7d123-the-office-one-liner-open-0f603e8f/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Sponsor u-anhtan7d123 TIDAK punya ronde final sebelumnya: 5 kompetisi sponsor semuanya masih open (Wi-Fi Password 22 subs, Dawn Bakery 5 subs, One Line One Laugh: The Office Joke 5 subs, Quote the Launch 51 subs, papan ini 1898 subs). Tidak ada top-10 + skor dari sponsor yang sama.

Benchmark terdekat: papan office-joke dari studi 16 papan teks final $2 (26 Nov 2026, `~/workspace/makefun/winner-analysis/text-oneliner-general-2026-11-26.md` §3.6), 3.601 entry:

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | (studi: pola agregat, bukan handle) | ~73–85% (garis juara 1 lintas 16 papan) | median top-20 ~113 byte | artefak kantor + durasi panjang + orang pergi tapi sistem jalan terus |
| 10 | — | 61,3% | ~113 byte | hitungan 3; punchline = artefak kini punya status formal |
| 100 | — | ~60,7–70% | ~114 byte | satu kalimat dominan (2+ kalimat hanya 10% top-20) |

Garis masuk top-10 papan office: judge ~61,3%. Lolos screen papan office ~34,3% (screen = 65–77% pertarungan).

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di office-joke karena memakai struktur pemenang papan itu (artefak + orang yang pergi + sistem tetap berjalan + detail konkret) dengan twist yang lebih tajam — spreadsheet pensiunan yang mengelola tim lebih baik dari penggantinya — dalam satu kalimat suara rekan kerja, tanpa satu pun frasa stok yang dihukum juri."

## C. Motif dominan papan

Dari top-100 papan office sejenis + brief/judge brief papan ini (RULES.txt):
- Motif dominan (apa yang diulang juara): satu artefak kantor + durasi panjang; hitungan 3 ("three columns", "three apologies"); orang yang sudah pergi tapi sistemnya jalan terus ("Dave left in March"); punchline = artefak itu kini punya status formal (budget, retention bonus, resign sendiri).
- Kosakata / elemen yang menang: meeting, deadline, colleague, coffee run (kriteria juri #1 harfiah); artefak spesifik (sprint board, printer, leaving card, spreadsheet); angka/tanggal konkret; suara "overheard in a break room".
- Apa yang DIHUKUM (dengan bukti angka bila ada): frasa stok yang juri sebut harfiah — "circling back", "per my last email", "thinking outside the box" (kriteria juri #3); punchline yang bisa ditebak / pun yang menjelaskan dirinya sendiri (kriteria #2); throat-clearing di awal (kriteria #4); suara generik / nasihat / sentimen tanpa perbuatan (studi 16 papan: entry kita office-joke 47,8% rank 2.232, 0 match — premis benar-arah tapi tanpa orang/sistem yang bereaksi, tanpa hitungan 3, tanpa durasi yang dieksekusi).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang (korelasi byte–judge papan office −0,04; median top-20 113 byte vs rank 500–600 114 byte — hampir sama); tie-break ukuran hanya berlaku pada skor imbang persis.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): ~61,3% (office-joke, 3.601 entry)
- Skor yang harus dicapai entry kita: ≥61% judge untuk top-10; ≥73% untuk zona juara 1
- Vonis: LAYAK (SULIT tapi masuk akal) + alasan kuantitatif: papan ini blind-round + final heat top-500 dari ~1.900 entry — lolos ke final heat butuh dev rate di 500 besar (~26% teratas), lalu 3 Swiss + playoff top-5. Gap historis kita di papan office 13,5 pp (47,8% vs 61,3%) — gap itu berasal dari kegagalan struktur (tanpa orang/sistem bereaksi), bukan dari ketidakmungkinan; struktur pemenang kini dipakai secara harfiah. Entry fee $0, tanpa API key, tanpa akun khusus — biaya masuk nol.

Untuk top-10/menang di papan ini butuh skor ≥61% (top-10) / ≥73% (juara 1), motif artefak kantor + orang pergi + sistem tetap berjalan + hitungan/detail konkret, format satu kalimat suara rekan kerja, 1–280 karakter, tanpa frasa stok.

## E. Kandidat (K1 — minimal 5, target 10)

Struktur yang dipakai tiap kandidat (K1-G office): artefak + orang yang pergi + sistem tetap berjalan + daftar 3. Semua kandidat dinilai DENGAN benchmark §B (skor ≥61%, motif §C, kriteria juri 1–5 berurutan).

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Dave left in March, but his calendar still books the room every Tuesday, so now three of us meet there just to watch an empty chair keep its job. | 150 | kalender + orang pergi + sistem jalan | March, Tuesday, three | FINALIS — kalah duel vs #7: twist "empty chair keep its job" kuat tapi eskalasi berhenti di observasi, tidak ada yang mengalahkan pengganti |
| 2 | The office printer has been out of toner since 2019, so HR gave it a retention bonus and a leaving card with 87 signatures. | 115 | printer + durasi + status formal | since 2019, 87 signatures | ELIMINASI — dua ide (retention bonus + leaving card) berebut punchline; twist kedua melemahkan yang pertama |
| 3 | Our sprint board has three columns: To Do, Doing, and Dave's Stuff, which nobody touches because Dave left in March and the board outranks us all. | 143 | sprint board + daftar 3 + orang pergi | three columns, March | FINALIS — kalah duel vs #7: "board outranks us all" bagus tapi "Dave's Stuff" butuh konteks tim yang tidak semua juri rasakan; eskalasi lebih lemah dari #7 |
| 4 | I asked for a raise and got a mug that says "World's Okayest Employee" and a meeting invite titled "Let's circle back in Q3". | 118 | mug + meeting | Q3 | ELIMINASI PERTAMA — mengandung frasa stok "circle back" yang juri hukum harfiah (kriteria #3); dua ide |
| 5 | The coffee machine only makes decaf now, so the 9 a.m. meeting is just twelve people staring at a pot, waiting for it to apologise. | 128 | coffee run + meeting | 9 a.m., twelve people | ELIMINASI — twist "waiting for it to apologise" memberi perasaan pada benda (personifikasi tanpa sistem); tanpa orang pergi / tanpa eskalasi institusional; punchline bisa ditebak dari setup |
| 6 | My calendar blocked "focus time" from 2 to 3, so my boss booked a meeting called "Quick sync about your focus time". | 113 | kalender + meeting | 2 to 3 | ELIMINASI — premis benar (meeting soal focus time) tapi tanpa detail orang/sistem lanjutan; punchline = setup yang diulang, bukan twist yang setup-nya hasilkan (kriteria #2 lemah) |
| 7 | Maya from payroll retired in January, but her spreadsheet still emails the team every Friday — and honestly, it manages us better than her replacement. | 151 | spreadsheet + orang pergi + sistem jalan | January, every Friday, replacement | PEMENANG (#1) — lolos semua screen: kosakata kantor harfiah; satu ide; detail konkret ganda; twist di posisi akhir ("manages us better than her replacement") adalah eskalasi logis-absurd yang setup-nya hasilkan; suara rekan kerja ("and honestly") |
| 8 | The fire drill was at 10, the Wi-Fi died at 10:01, and by 10:05 the whole office had discovered we only talk to each other during emergencies. | 140 | Wi-Fi + drill | 10, 10:01, 10:05 | ELIMINASI — observasi tajam tapi bukan lelucon dengan twist; punchline adalah kesimpulan sosiologis, bukan punch; tanpa artefak yang bereaksi |
| 9 | Our team building exercise was to fix the printer; three hours later we had a new team value: "We do not talk about the printer." | 130 | printer + daftar 3 (implisit) | three hours | ELIMINASI — punchline meminjam referensi film ("Fight Club") — bukan suara rekan kerja yang spesifik; juri menghukum baris yang sudah didengar semua orang |
| 10 | The intern labelled every drawer in the kitchen, so now the sugar is "Sweetener (Brown), Do Not Move" and morale is filed under M. | 134 | label dapur + sistem | (Brown), M | ELIMINASI — wordplay satu lapis ("morale filed under M"); tanpa orang pergi; twist tidak dieksekusi sampai akhir (K1-B: hapus kalimat pertama, lelucon tetap jalan = setup berlebih) |

Duel pairwise (K1-E, kriteria berurutan: screen → satu ide → detail konkret → twist akhir → terpendek + eskalasi paling logis-absurd):
- #4 gugur duluan (frasa stok harfiah). #5, #8, #9, #10 gugur di uji twist/satu-ide.
- Finalis: #1, #3, #7. #7 mengalahkan #3 (eskalasi "lebih baik dari pengganti" > "board outranks us"), #7 mengalahkan #1 (pengganti yang dikalahkan sistem > kursi kosong yang keep its job — ada taruhan manusia yang nyata).
- Uji potong-setup (K1-B) pada #7: hapus "Maya from payroll retired in January" → "her spreadsheet still emails the team every Friday" kehilangan mekanisme (siapa "her", kenapa spreadsheet jalan sendiri) — kalimat pertama MEMBAWA mekanisme, jadi dipertahankan.

Pemenang (peringkat 1 setelah duel pairwise internal): #7
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): satu kalimat 151 karakter; artefak (spreadsheet) + orang pergi (Maya, January) + sistem tetap berjalan (email tiap Friday) + twist akhir yang membalikkan hierarki (sistem pensiunan > pengganti manusia); suara "and honestly" = overheard in a break room; nol frasa stok.

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "and honestly, it manages us better than her replacement" — persis kalimat yang diucapkan rekan kerja di pantry. Lolos.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide — spreadsheet pensiunan yang masih bekerja. Tidak ada nasihat/moral. Lolos.
- Klise yang dihindari (cek satu-satu): "circling back" ✗ tidak ada; "per my last email" ✗ tidak ada; "thinking outside the box" ✗ tidak ada; "synergy / hustle / grind" ✗ tidak ada; personifikasi benda tanpa sistem ✗ tidak ada.

### QC internal 100 poin (diisi setelah verifikasi lokal)
- Relevansi /20: 19 — joke 100% tentang kehidupan kerja (payroll, spreadsheet, tim, Friday, replacement); satu poin ditahan karena "replacement" generik tanpa jabatan.
- Originalitas /20: 17 — teks segar, nol frasa stok, nama/waktu spesifik; struktur sengaja memakai pola pemenang papan office (bukan kebetulan), jadi bukan 20.
- Kualitas eksekusi /20: 20 — deterministik 2× byte-identik (sha256 a1acf265…), gate 1–280 lolos (151 karakter), README 3 badge + link bounty, LICENSE MIT, owner.json, tanpa secret.
- Kreativitas /15: 13 — twist membalik hierarki (sistem pensiunan > pengganti manusia); eskalasi logis-absurd, bukan sekadar observasi.
- Nilai komunitas /15: 13 — suara "and honestly" = quotable di pantry; satu poin ditahan karena humornya kering, bukan tawa keras.
- Presentasi /10: 10 — README + BRIEF.md (§A–G lengkap) + CANDIDATES.md (10 kandidat + duel) lengkap.
- TOTAL: 92 /100 (target ≥85 — LOLOS). Catatan: ini checklist kepatuhan kit, BUKAN prediksi menang.

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 151 karakter, 1–280
- [x] main.py 2× byte-identik (sha256: a1acf2652fc733b26e37b3c3879735cdbbdbf797a97370f32803e7e2c576cde7)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py diedit (docstring), BRIEF/README/CANDIDATES diedit
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan main chat saat bundle/submit
- [x] `git status` bersih, tanpa file kit ter-commit (dicek sebelum commit)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A, bounty teks
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
