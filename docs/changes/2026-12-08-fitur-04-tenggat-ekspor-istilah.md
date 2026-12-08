# Fitur 04 v0.2: tenggat lewat, ekspor di server, istilah hasil verifikasi

**Tanggal:** 2026-12-08 · **Cabang:** `docs/fitur-04-tenggat-ekspor-istilah` (dari `docs/fitur-04-pengusulan-direktorat`)

## Keputusan pemilik produk

Jawaban atas tiga pertanyaan terbuka fitur 04 v0.1 (§9 butir 9, 4, 8).

| # | Keputusan | Akibat di desain |
|---|---|---|
| K15 | Menu yang lewat tenggat revisi terkunci dan otomatis ditolak. | Keadaan menu keenam "Ditolak · lewat tenggat" di DIR-03; kalimat akibat di DIR-03c dan di kotak menu Dalam Revisi; "lewat tenggat" tidak lagi tampil sebagai daftar tunggu, dihitung sebagai Ditolak. Aturannya di §6.4a. |
| K16 | Berkas ekspor dibuat di server. | Dua state baru dialog Export: DIR-08b (menyiapkan) dan DIR-08c (gagal). §7.5 menjadi spesifikasi hasil untuk BE. |
| K17 | Istilah hasil verifikasi diseragamkan mengikuti BE. | Status "Disetujui" dan "Ditolak"; tombol "Setujui" dan "Tolak". |

## Dasar K17

BE memakai setuju/tolak: `setujuiVerifikasiDetail`, `tolakVerifikasiDetail` (`dashboardApi.ts`), `isApproved` di endpoint `/api/pusat/sekolah/verifikasi/{id}/{isApproved}`, dan `hasPenetapanSekolah: "Disetujui" | "Ditolak"` (`pusatApi.ts`). "Layak" dan "Tidak Layak" hanya ada di teks FE (`VerifikasiSekolah.tsx`) dan di data acak `MonitoringVerifikasi.tsx`. Halaman dinas (fitur 03 PMD-01) sudah memakai "Sudah Disetujui".

| Semula | Menjadi |
|---|---|
| tombol "Layak", "Tidak Layak" | "Setujui", "Tolak" |
| cap "Layak", "Tidak Layak" | "Disetujui", "Ditolak" |
| "Layak/Tidak Layak - Klik untuk Ubah" | "Disetujui/Ditolak - Klik untuk Ubah" |
| "Alasan Tidak Layak *", "Catatan Tidak Layak:" | "Alasan Penolakan *", "Catatan Penolakan:" |
| "Ya, Tidak Layak" | "Ya, Tolak" |
| tab rekap "Alasan Tidak Layak" | "Alasan Penolakan" |

## Yang berubah

| Berkas | Perubahan |
|---|---|
| `design/fitur-04-pengusulan-direktorat.md` | v0.2: K15–K17 di §2.3; §6.4a baru; §6.7 alur ekspor di server; §7.1, §7.2, §8.2 mengikuti; §9 butir 4, 8, 9 ditandai terjawab dengan sisa pertanyaannya; butir 12 baru |
| `mockup/src/fitur-04-pengusulan-direktorat/` | 16 → 18 layar. Baru: `DIR-08b-dialog-ekspor-menyiapkan`, `DIR-08c-dialog-ekspor-gagal`. Ganti nama: `DIR-03b-dialog-tidak-layak` → `DIR-03b-dialog-tolak`. Berubah isi: DIR-01, DIR-02, DIR-03, DIR-03c, DIR-03d, DIR-06, DIR-07, DIR-07b, DIR-07c, DIR-08 |
| `README.md`, `docs/changes/README.md` | ringkasan fitur 04 dan indeks |

Contoh data DIR-03 menjadi 6 menu (3 pembangunan, 3 rehabilitasi) supaya keadaan "Ditolak · lewat tenggat" punya tempat; DIR-02 dan DIR-03d mengikuti. Angka nasional tidak berubah: 143 menu yang semula "lewat tenggat" sekarang disebut sebagai bagian dari 1.249 Ditolak.

Tinggi bingkai diukur ulang: DIR-01 2840, DIR-03 1820, DIR-03c 1100, DIR-06 1520.

## Yang perlu dari BE

1. Penolakan otomatis saat `deadlineRevisi` lewat tanpa unggah ulang, dengan penanda sebab supaya bisa dibedakan dari penolakan verifikator dan dihitung terpisah.
2. Endpoint ekspor per rekap (format, tingkat rincian, filter), dengan tata letak §7.5 dan nama berkas lewat `Content-Disposition`.

## Asumsi dan yang belum

- Menu yang ditolak otomatis digambar dengan tombol "Ditolak - Klik untuk Ubah" seperti penolakan biasa. Boleh tidaknya verifikator membukanya belum diputuskan (§9 butir 9).
- Ekspor digambar sebagai permintaan langsung (dialog menunggu). Antrean untuk berkas besar belum diputuskan (§9 butir 4).
- Sisi sekolah (fitur 02) dan detail sekolah di dinas (fitur 03 PMD-03) belum menampilkan akibat K15 (§9 butir 12).
- "Sekolah Tidak Layak" dan dialog "Setujui" tidak digambar; teksnya di §7.2 dan §9 butir 8.
- Diperiksa lewat tangkapan layar: DIR-03, DIR-07c, DIR-08b, DIR-08c. Layar lain yang hanya berganti teks tidak diambil ulang.
