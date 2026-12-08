# Fitur 03 dipersempit: dinas hanya memantau unggah berkas

**Tanggal:** 2026-12-08 · **Cabang:** `docs/fitur-03-pantau-berkas` (dari `feature/mockup-rapikan-yang-belum`)

## Keputusan pemilik produk (K4)

Tidak ada lagi pengusulan dan pemeringkatan oleh dinas pendidikan. Dinas hanya memantau proses unggah berkas sekolah. Halaman yang dipakai adalah **Monitoring Berkas** (`/dinas/monitoring-berkas`), yang sudah ada di `revit-fe-react` tetapi belum ada di menu.

## Yang berubah

| Hal | Sebelum | Sesudah |
|---|---|---|
| Nama berkas desain | `design/fitur-03-pengusulan-pemda.md` v0.1 | `design/fitur-03-pemantauan-pemda.md` v0.2 |
| Layar fitur 03 | PMD-01 sampai PMD-09: Beranda, Pengusulan Prioritas, Detail Sekolah Usulan, Pemeringkatan, Daftar Sekolah, tiga halaman detail, lima dialog | PMD-01 Beranda dan PMD-02 Monitoring Berkas |
| Menu dinas | Beranda, Perencanaan Thp 1, Perencanaan Thp 2, Pengguna, Pengaturan | Beranda, Monitoring Berkas, Pengguna, Pengaturan |
| Mockup fitur 03 | 21 layar di `mockup/src/fitur-03-pengusulan-pemda/` | 9 layar di `mockup/src/fitur-03-pemantauan-pemda/`: tiga state Beranda; Monitoring Berkas tertutup, terbuka, tanpa hasil, memuat, gagal, dan ponsel |
| `_kerangka/dinas.html` | menu bertingkat | menu satu tingkat |
| `fitur-02-pengusulan.md` §9 butir 7 | — | Ditambah rujukan ke K4 |

Delapan belas layar lama dihapus dari sumber dan dari kanvas. Semuanya masih ada di riwayat git (commit `32def74`).

Catatan perubahan fitur 03 sebelumnya (`2026-12-08-fitur-03-pengusulan-pemda.md`, `2026-12-08-mockup-rapikan-yang-belum.md`) dibiarkan sebagai riwayat; nama berkas dan layar di dalamnya adalah nama lama.

## Temuan di kode (tidak diubah)

1. `MonitoringBerkas.tsx` memakai **data contoh yang ditulis di berkas** (empat sekolah di Jakarta), belum memanggil server.
2. Kartu "Perlu Revisi" selalu 0.
3. Tombol Export tidak punya aksi.
4. Tidak ada paginasi; semua sekolah digambar sekaligus.
5. Data punya `hasVervalDinas`, tetapi kolomnya tidak digambar.
6. Tipe `jenjang` hanya SD, SMP, SMA, SMK, sedangkan filternya juga memuat PAUD dan SLB.
7. Baris sekolah dibuka dengan klik pada `<tr>`, tidak bisa dengan keyboard.

Butir 1–4 berarti halaman ini perlu pekerjaan FE dan BE sebelum bisa dipakai dinas; desainnya mengasumsikan bentuk data yang sama dengan data contoh.

## Yang belum

- Kanvas di claude.ai belum dilihat langsung; yang diperiksa galeri lokal (dua dari enam layar Monitoring Berkas).
- Nasib halaman lama dinas di kode, sisa pengusulan di beranda (kartu kuota), dan kolom verifikasi dinas: pertanyaan terbuka §9 berkas desain.
- State memuat dan gagal Monitoring Berkas adalah usulan; di kode belum ada.
