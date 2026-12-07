# Fitur 03: pengusulan oleh pemda (peran dinas)

**Tanggal:** 2026-12-08 · **Cabang:** `docs/fitur-03-pengusulan-pemda` (dari `feature/mockup-galeri`)

## Yang ditambahkan

| Berkas | Isi |
|---|---|
| `design/fitur-03-pengusulan-pemda.md` | Desain v0.1: tampilan baru untuk delapan rute peran `dinas`, ID layar `PMD-01` sampai `PMD-09` |
| `mockup/src/fitur-03-pengusulan-pemda/` | 9 layar: Beranda, Pengusulan Prioritas Awal, Detail Sekolah Usulan, Pemeringkatan Sekolah, dialog peringatannya, Daftar Sekolah, Detail sekolah, Detail Rehabilitasi, Detail Pembangunan |
| `mockup/src/_kerangka/dinas.html` | Kerangka halaman peran dinas: menu bertingkat, FAQ, bilah atas tanpa judul |
| `mockup/src/_gaya.css`, `_ikon.json` | Gaya tab jenjang, paginasi, menu bertingkat, baris bertanda, kartu angka; tujuh ikon pengganti baru |
| `mockup/project/` | Dibangun ulang; kanvas sekarang 3 baris fitur, 22 layar |
| `README.md`, `mockup/README.md` | Baris fitur 03, rencana nomor bergeser, kerangka `dinas`, cara mengukur tinggi layar |

Kanvas: <https://claude.ai/artifact/A8GLrzYntaGkqp24XwitNN>.

## Dasar

Dibaca dari `revit-fe-react` commit `96cf4a7`: rute `/dinas/*` di `App.tsx`, menu di `use-role-navigation.ts`, dan delapan halaman di `pages/dinas/`. Aplikasi tidak dijalankan dan `revit-be` tidak dibaca.

## Keputusan

- **Hanya tampilan.** Susunan bagian tiap halaman, teks, dan alur tidak diubah. Tidak ada keputusan perilaku baru seperti K1–K3 di fitur 02.
- **Cakupan: Beranda, Perencanaan Thp 1, Perencanaan Thp 2, dan halaman detailnya.** Menu Pengguna dan Pengaturan tidak digambar karena mengurus akun.
- **Persentase ruang rusak memakai satu warna batang dan angka hitam.** Empat warna tingkat di kode dihapus karena angka kuning-hijau di putih kontrasnya 1,51:1. Perlu konfirmasi (berkas desain §9 butir 3).
- **"Revisi" memakai warna peringatan, bukan merah.** Merah disimpan untuk galat dan pembatalan.
- **Tinggi bingkai mockup fitur 03 diukur** dari galeri lokal yang dirender Chrome tanpa kepala pada lebar 1440 px.

## Temuan di kode (bukan urusan tampilan, tidak diubah)

1. Tombol "Ajukan Usulan" di `Pengusulan.tsx` dibungkus `false &&` dan kotak centang tidak digambar, jadi dialog "Peringatan Kuota Belum Penuh" tidak bisa dicapai. Judul tabelnya masih "Pilih sekolah yang akan diajukan Revitalisasi".
2. `Perencanaan.tsx` menetapkan `hideSelection = true`: tidak ada kontrol memeringkat, tetapi dialog "Pemeringkatan & Unggah Berkas" tetap terbuka setiap kali halaman dibuka, dan dialog simpan serta batal pemeringkatan tidak bisa dicapai.
3. Di `PengusulanSekolah.tsx`, bagian "Capaian Berkas Dokumentasi" dan dialog "Setujui Berkas" hanya tampil bila asal halaman `perencanaan`, sedangkan tabel Pemeringkatan membuka `PerencanaanDetail.tsx`. Bagian itu tidak pernah tampil.
4. Kartu "Sudah Upload" dan "Belum Upload" di beranda membagi dengan `totalSekolah` tanpa memeriksa nol; hasilnya `NaN%` bila belum ada sekolah.
5. `pages/dinas/ProfilSekolah.tsx` (1.984 baris) diimpor di `App.tsx` tetapi tidak punya rute.
6. Sejumlah teks masih berbahasa Inggris ("No dashboard data available", "Popup blocked", "Read Only").

## Yang belum

- Hasil di kanvas claude.ai belum dilihat langsung. Yang dilihat adalah galeri lokal, lima dari sembilan layar fitur 03.
- State lain di daftar layar (memuat, gagal, kosong, tanpa tanah, tabel pembangunan terbuka, Detail Pembangunan jenis 1) dan dialog PMD-09a, c, d, e belum digambar.
- Tampilan ponsel belum digambar.
- Kerangka fitur 02 (`_kerangka/aplikasi.html` dan §6.1 berkas desainnya) tidak memuat butir FAQ yang ada di sidebar. Belum diperbaiki; itu pekerjaan fitur 02.
- Tinggi bingkai fitur 02 lebih besar 80–180 px dari isinya (diukur, tidak ada yang terpotong). Belum diperbaiki.
