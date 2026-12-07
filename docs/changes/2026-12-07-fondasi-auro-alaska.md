# Auro Design System tema Alaska menjadi dasar design system Revit

Tanggal: 2026-12-07
Status: selesai untuk dokumen; mockup high-fi dan pemeriksaan kontrak komponen belum dikerjakan
Lingkup: `design/00-fondasi.md`, `design/fitur-01-login.md`, `design/referensi/`, `README.md`
Branch: `docs/fondasi-auro-alaska`

## Tujuan dan konteks

Fondasi v0.1 memakai palet usulan sendiri (biru `#12508F`, latar kertas `#F7F5F0`, fokus emas) dan belum menunjuk pustaka komponen. Dokumen rujukan Auro Design System tema Alaska diminta menjadi dasar untuk komponen, warna, dan aturan desain lain. Perubahan ini memasukkan rujukan itu ke repo dan menulis ulang bagian design system supaya berdiri di atas Auro.

Alur, daftar layar, pola UX, dan wireframe tidak diubah, kecuali tiga tambahan kecil yang lahir dari aturan Auro (lihat tabel).

## Perilaku sebelum dan sesudah

| Hal | Sebelum (v0.1) | Sesudah (v0.2) |
|---|---|---|
| Sumber warna | Primitif buatan sendiri (`blue-700`, `paper-50`, `gold-700`, …) | Token `--ds-*` tema Alaska; token semantik Revit menunjuk ke sana |
| Aksi utama | `#12508F`, hover `#0E3F72` | `#01426a`, hover `#00274a` |
| Latar halaman | `#F7F5F0` | `#ffffff`; area redup `#f7f7f7` |
| Teks utama / sekunder | `#1F2328` / `#545C66` | `#2a2a2a` / `#676767` |
| Cincin fokus | Emas `#9A6700` | `#01426a`, 3 px, jarak putih 2 px |
| Garis tepi input | `#8A929C` | `#585e67` (`border-bold`) |
| Mode gelap | Ada nilai usulan | Ditunda; nilai gelap dicabut |
| Bobot judul | 700 / 600 | 300 (h1, h2), 700 (h3 dan label) |
| Bobot isi | 400 | 450 |
| Komponen | Daftar tanpa pustaka | Tiap komponen dipetakan ke komponen Auro atau ditandai "Revit" |
| Ikon | Lucide atau Phosphor (belum dipilih) | `auro-icon` + `@alaskaairux/icons` |

Spasi (basis 4), radius (2/4/8), dan gerak tetap, dan sekarang disebut jelas sebagai keputusan Revit karena berkas tema Alaska tidak memuat token untuk itu.

## Rincian perubahan

| Berkas | Perubahan | Alasan dan dampak |
|---|---|---|
| `design/referensi/auro-alaska.md` (baru) | Salinan utuh dokumen rujukan yang diberikan | Supaya §9 fondasi punya sumber yang bisa dibuka dari repo. Tidak ikut digabung `scripts/gabung.sh` karena skrip hanya mengambil `fitur-*.md`. |
| `design/00-fondasi.md` §9 | Ditulis ulang: §9.0 aturan memakai Auro (12 butir), §9.1 warna dan kontras, §9.2 tipografi, §9.6 pemetaan komponen, §9.7 ikon. §9.3–§9.5 isinya tetap, ditambah keterangan "keputusan Revit". | Inti permintaan. |
| `design/00-fondasi.md` bagian lain | Status v0.2; asumsi A2 dan A5; baris Auro di §3; §8.2 (ganti filter mengosongkan pilihan); §8.6 (nilai cap per status); §8.8 (waktu ISO 8601 dengan offset); §12 (cincin fokus 3 px); §15 (urutan muat CSS, `revit-theme.css`); §16 (tiga pertanyaan baru); §17 (tiga baris checklist baru) | Menjaga dokumen konsisten dengan §9 baru. |
| `design/fitur-01-login.md` §8 | Tabel warna, kontras, dan tipografi diganti dengan nilai fondasi v0.2; kolom mode gelap dan token `action/primary-pressed` dihapus; tombol, input, ikon, dan daftar komponen menyebut komponen Auro; satu kalimat di §6 ("kertas" → "putih") | README menetapkan file fitur menulis ulang nilai fondasi; tanpa ini kedua file bertentangan. |
| `README.md` | Versi draf, baris rujukan, aturan baru nomor 2, tautan catatan perubahan | Panduan repo mengikuti keadaan baru. |

Keputusan yang diambil saat menyusun, dengan alasannya:

- **Token Revit menunjuk ke token Auro**, tidak menyalin nilainya. Bila warna resmi Kepmendikdasmen 225/M/2025 diwajibkan, cukup satu berkas `revit-theme.css` yang berubah.
- **Plus Jakarta Sans dipertahankan.** AS Circular dan Good OT adalah huruf merek Alaska Airlines dan tidak ada di paket Auro.
- **`type/h3` berbobot 700**, tidak 300 seperti heading Auro, karena pada 16 px judul berbobot 300 lebih lemah daripada isi berbobot 450.
- **`action/danger` ditetapkan di lapisan Revit** karena berkas tema tidak memuat token tombol destruktif.
- **`auro-flight` dan `auro-flightline` tidak dipakai.** Yang diambil dari contoh di rujukan adalah polanya: keadaan pilihan disimpan aplikasi, dan ganti filter mengosongkan pilihan.

## Cara menggunakan

- Menulis file fitur baru: pakai token semantik Revit dari fondasi §9.1 dan sebut komponen dari §9.6. Jangan memakai nilai hex atau token `--ds-*` langsung di spesifikasi layar.
- Menggabungkan dokumen: `./scripts/gabung.sh` (hasil `build/design.md`).
- Menghitung ulang kontras setelah nilai token berubah: pakai rumus luminans relatif WCAG; hasil ditulis di tabel kontras fondasi §9.1 dan di §8.1 file fitur yang memakai pasangan itu.

## Validasi

| Pemeriksaan | Hasil aktual | Cakupan dan batasan |
|---|---|---|
| Nilai token dicocokkan dengan `CSSCustomProperties--alaska.css` di cabang `master` repo AuroDesignTokens (7 Des 2026) | Cocok untuk semua token yang dikutip; berkas memuat 222 token `--ds-*` | Hanya token warna dan tipe. Berkas tidak memuat token ukuran, spasi, radius, atau gerak. |
| Kontras dihitung dengan skrip (rumus WCAG) untuk semua pasangan di §9.1 | Empat kelompok gagal dan diberi aturan pakai: `border-default` di putih 2.995; tautan `#2875b5` di latar info 4.35 dan di `#f2f2f2` 4.36; teks `status-error` di luar latar putih 4.37 dan 3.12; `status-warning` di putih 1.64 | Belum diuji di layar nyata. |
| Versi paket dari registry npm (7 Des 2026) | `design-tokens` 9.4.3, `webcorestylesheets` 13.0.0, `auro-formkit` 6.2.3, komponen lain seperti di §9.6 | Hanya nomor versi dan lisensi. |
| Isi `auro-formkit` dari daftar folder `components` di repo | checkbox, combobox, counter, datepicker, dropdown, form, input, menu, radio, select, ditambah bibtemplate, helptext, layoutElement | Nama folder saja. |
| `./scripts/gabung.sh` | Berjalan, `build/design.md` terbentuk | — |
| Tautan relatif di berkas yang diubah | Semua menuju berkas yang ada | — |

Belum dilakukan:

- Atribut, slot, dan event komponen Auro selain `auro-input` belum dibaca di dokumentasinya. Pemetaan di §9.6 untuk `auro-alert`, `auro-nav`, dan `auro-sidenav` ditandai (≈).
- Pemakaian web component Auro di `revit-fe-react` belum dicoba.
- Rentang bobot Plus Jakarta Sans (300 dan 450) belum dicek pada berkas huruf yang akan dipakai.
- Mockup high-fi belum dibuat, jadi selisih bentuk antara komponen Auro dan panel Revit beradius 4 px belum terlihat.

## Tindak lanjut

1. Putuskan apakah palet tema Alaska (warna merek Alaska Airlines) boleh dipakai aplikasi kementerian, atau diganti warna Kepmendikdasmen 225/M/2025 (fondasi §16 butir 7).
2. Putuskan mode gelap (fondasi §16 butir 8).
3. Uji judul berbobot 300 di ponsel lapangan (fondasi §16 butir 9).
4. Baca dokumentasi tiap komponen di §9.6 sebelum mockup.

Rujukan: [fondasi](../../design/00-fondasi.md), [desain login](../../design/fitur-01-login.md), [rujukan Auro](../../design/referensi/auro-alaska.md).
