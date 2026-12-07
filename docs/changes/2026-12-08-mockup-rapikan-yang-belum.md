# Merapikan yang belum di mockup

**Tanggal:** 2026-12-08 · **Cabang:** `feature/mockup-rapikan-yang-belum` (dari `docs/fitur-03-pengusulan-pemda`)

Menutup daftar "Yang belum" di catatan fitur 03.

## Yang berubah

| Hal | Sebelum | Sesudah |
|---|---|---|
| State fitur 03 | hanya state "isi" | Ditambah: Beranda memuat dan gagal memuat; Pengusulan filter tanpa hasil; Detail Sekolah Usulan data tidak ditemukan, dan varian tanpa riwayat dan tanah dengan tabel pembangunan terbuka (tombol ekspor sedang memproses); Detail Rehabilitasi tanpa Form PUPR dan foto; Detail Pembangunan lahan kosong |
| Dialog fitur 03 | hanya peringatan pemeringkatan | Ditambah PMD-09a Batalkan Pengajuan Sekolah?, 09c penampil PDF, 09d penampil foto, 09e pratinjau berkas |
| Ponsel fitur 03 | tidak ada | PMD-02 pada 390 px: menu menjadi laci tertutup, kartu dan filter bertumpuk, tabel digulir mendatar |
| Kerangka fitur 02 | tanpa butir FAQ | `_kerangka/aplikasi.html` dan `fitur-02-pengusulan.md` §2.2 dan §6.1 memuat FAQ di atas Sign Out, sesuai `Sidebar.tsx` |
| Tinggi bingkai | sebagian perkiraan | Semua 34 layar diukur dari galeri lokal (Chrome tanpa kepala, lebar 1440 atau 390 px) dan disetel ke kelipatan 20 px di atas isi |
| `_gaya.css`, `_ikon.json` | — | Kelas `.sk` (skeleton) dan `.putar` (ikon memuat); ikon `perbesar` |

Kanvas sekarang 3 baris fitur, 34 layar.

## Koreksi atas catatan sebelumnya

Catatan fitur 03 menulis bahwa tinggi layar fitur 03 sudah diukur dan bingkai fitur 02 lebih tinggi 80–180 px dari isinya. Pengukuran itu keliru 53 px karena saya mengurangi selisih yang ternyata tidak ada. Akibatnya delapan layar fitur 03 terlalu pendek 40–60 px, dan `AUTH-01 Dinas & Pusat` terlalu pendek 84 px; isi bagian bawahnya terpotong di kanvas. Semua sudah diperbaiki di sini. Bingkai fitur 02 sebenarnya lebih tinggi 20–130 px dari isinya; sekarang dirapatkan.

## Yang masih belum

- Kanvas di claude.ai belum dilihat langsung; yang diperiksa adalah galeri lokal.
- Fitur 01 dan 02: state lain (memuat, gagal, data terkunci, mode revisi di halaman detail, mode ubah data tanah), langkah registrasi selain 05d, AUTH-02, AUTH-08, AUTH-09, dan layar fitur 02 versi ponsel.
- Fitur 03: state memuat untuk halaman selain Beranda, dan versi ponsel halaman selain PMD-02.
- Pertanyaan terbuka di berkas desain fitur 02 dan 03 menunggu keputusan pemilik produk.
