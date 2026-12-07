# Mockup fitur 01 dan 02 dalam satu kanvas

**Tanggal:** 2026-12-07 · **Cabang:** `feature/mockup-galeri` (dari `docs/fitur-02-pengusulan`)

## Yang ditambahkan

| Berkas | Isi |
|---|---|
| `mockup/src/_gaya.css` | Gaya bersama; nilai dari fondasi §9 sebagai variabel CSS |
| `mockup/src/_ikon.json` | Ikon garis pengganti sementara |
| `mockup/src/_kerangka/{aplikasi,masuk}.html` | Bungkus halaman: sidebar dan bilah atas; kepala dan kaki halaman masuk |
| `mockup/src/fitur-01-login/` | 6 layar: AUTH-01 (Sekolah, Dinas & Pusat dengan galat, ponsel), AUTH-04, AUTH-05d, AUTH-07 |
| `mockup/src/fitur-02-pengusulan/` | 7 layar: USL-00, USL-01, USL-02 (belum dikirim; tabel saat revisi), USL-03, USL-04, USL-05 |
| `scripts/mockup.py` | Menyusun `mockup/project/` (berkas kanvas) dan `build/mockup.html` (galeri lokal) |
| `mockup/project/` | Hasil skrip yang diunggah ke kanvas |
| `mockup/README.md` | Cara membangun dan menambah fitur |

Kanvas: <https://claude.ai/artifact/A8GLrzYntaGkqp24XwitNN>.

## Cara kerja

Satu folder `mockup/src/fitur-NN-nama/` menjadi satu baris di kanvas; satu berkas `.html` menjadi satu bingkai. Skrip menghitung letak tiap bingkai, memberi judul baris dari baris pertama `design/fitur-NN-nama.md`, dan menyusun bingkai "Peta mockup" yang mendaftar semua layar. Menambah fitur tidak perlu menyentuh skrip atau tata letak.

## Keputusan

- Tata letak tiap layar fitur 02 mengikuti §6 berkas desainnya, yang mengikuti `revit-fe-react`. Tidak ada bagian yang dipindah.
- Layar yang state-nya saling meniadakan dipisah: USL-01 digambar saat ada permintaan revisi; USL-02 saat belum dikirim (supaya bagian Submit tampil), ditambah satu bingkai tabel saat revisi untuk cap "Siap" dan "Perlu revisi".
- Gaya ditulis sebagai kelas di satu berkas, bukan gaya sebaris per elemen, supaya semua layar berubah bersama saat token berubah. Akibatnya panel properti kanvas tidak bisa mengubah gaya per elemen; sumber kebenarannya `mockup/src/`.

## Yang belum

- Hasil di kanvas belum dilihat langsung; tinggi bingkai dihitung dari markup.
- Baru satu layar ponsel (AUTH-01). Layar fitur 02 baru versi desktop.
- State lain di daftar layar (memuat, gagal memuat, data terkunci, mode revisi di halaman detail, mode ubah data tanah, langkah registrasi lain, AUTH-02, AUTH-08, AUTH-09) belum digambar.
- Logo, foto, dan ikon masih pengganti. Komponen digambar dengan token, belum memakai web component Auro; radius tombol dan isian (4 px) adalah perkiraan.
- Mengunggah ke kanvas masih lewat Claude Code, belum bisa dari skrip.
