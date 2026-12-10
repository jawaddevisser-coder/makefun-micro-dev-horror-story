# CHECK — dev-horror-story

## Analisa kompetitor

- Bounty: `u-pad1221-the-one-sentence-dev-horror-story-767a61c9`,
  "The One-Sentence Dev Horror Story", $2 (1st $1 / 2nd $0.60 / 3rd $0.40),
  tutup 11 Des 2026 07:10 WIB (00:10 UTC).
- Bounty ini memakai **blind rounds** (RULES.txt): tidak ada penilaian saat
  submit, tidak ada rank/skor/feed yang tampil sampai hasil dipublikasikan.
  Halaman bounty publik (diambil 10 Des 2026 ~11:41 UTC) tidak menampilkan
  satu pun entry, leaderboard, atau pemimpin sementara — tidak ada pemimpin
  yang terlihat untuk dikalahkan.
- Karena itu analisa bersandar pada brief juri yang dipublikasikan
  (competition.yaml): juri membandingkan dua teks dan menilai, berurutan:
  (1) satu kalimat cerita horor dev, (2) menyebut mimpi buruk dev yang
  nyata, (3) scare mendarat sebagai payoff, (4) lebih menakutkan,
  (5) lebih mudah diingat. Putaran blind berikutnya: 2026-12-10T16:11:17Z.
- Pola yang harus dikalahkan: entry generik satu-mimpi-buruk ("deploy Jumat,
  prod down", "rm -rf salah folder") tanpa payoff. Entry ini menumpuk DUA
  mimpi buruk kanonik dari brief (deploy Jumat malam + database tanpa
  backup) dalam satu kalimat tiga ketukan — rasa aman palsu, bencana,
  lalu twist tanpa harapan ("satu-satunya orang yang tahu password
  restore sudah resign pagi itu") — plus detail manusia yang mudah diingat.
- Keputusan: pemimpin tidak terlihat dan tidak bisa dinyatakan tak
  terkalahkan; entry dibangun melawan brief juri, bukan melawan entry
  tertentu. Layak dibangun.

## Tes lokal gaya grader

- Copy entry read-only, dijalankan sebagai `nobody` dari cwd=`/` dua kali
  ke output yang sama (bind-mount privat atas /output agar tidak mengganggu
  file /output/entry.txt milik proses lain yang sedang berjalan paralel):
  - Run 1: exit 0, sha256
    `d6a5b0e626ea73407710db75561a5a79e623fe4fd9b07676c65128522a5ab532`
  - Run 2: exit 0, sha256 identik
    `d6a5b0e626ea73407710db75561a5a79e623fe4fd9b07676c65128522a5ab532`
  - Output byte-identical, mode 0644.
- Isi `/output/entry.txt`: 175 karakter (176 termasuk newline akhir),
  tepat 1 kalimat (1 tanda titik), UTF-8, dalam batas gate 1–200 karakter.
- Catatan: /output bersama di VM ini dipakai paralel oleh proses lain
  (saat tes, file entry.txt di sana sempat berisi teks SOL 150 byte lalu
  menjadi 0 byte milik nobody) — tes lokal memakai bind-mount privat
  sehingga tidak menulis/menghapus file bersama tersebut.

## Kit check

- `node cli/makefun.mjs check --repo <entry-dir> --worktree`
  (10 Des 2026 ~11:45 UTC): **4 passed, 1 failed, 15 skipped,
  5 checked at submission**.
- Pass: competition_open, snapshot (7 files, 9.453 bytes),
  license_osi (MIT), entrypoint (main.py → python3.13).
- FAIL satu-satunya: transcripts_present — tidak ada bundle transkrip,
  sesuai desain: bundle dibuat koordinator (bukan builder). Semua check
  transkrip lain (thinking_reproduces, thinking_revised, dsb.) skip karena
  tidak ada sesi untuk dibaca — bukan gagal.
- repo_readme skip (belum ada remote; dinilai saat submit dari GitHub).
- Saran re-download kit di output CLI diabaikan.

## File

- main.py — entrypoint, stdlib-only, deterministik
- STRATEGY.md — strategi + analisa kompetitor
- README.md — 3 badge live make.fun + tautan bounty
- LICENSE — MIT (baris pertama SPDX-License-Identifier: MIT)
- CHECK.md — file ini
- .makefun/freshness.json — beacon drand-quicknet round 34699887, 287 byte
- .makefun/owner.json — wallet 9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv

## sha256 file kunci

- main.py: e35d8f3e8e6991f05dd8c21fd19636a08f2ed92121f7ad12c632dab8f7f833de
- STRATEGY.md: 6a0cf050abbd5b4bacf055e8dc959998567e5bf6fad7ac84b9d9d702e75f79d7
- README.md: 30c8c2ba7a89d70c06bae88eabc7d99fa6a761da23eeae6f9bec804e976c77f2
- LICENSE: 46f82f23c284650bcfb80bcfb093ecd4692ca9052e505a60659857ac4471d064
- CHECK.md: (lihat commit terakhir; sha di atas per commit sebelumnya)
- .makefun/freshness.json: ec5d2112ec44be623fba79b8830b64a20aaddc4828a4a40620a93f07346dbb62
- .makefun/owner.json: c7001819384aa9e04a1dd820bf00d8df209fcb611ee0d9a5ad497458e3694e3d
