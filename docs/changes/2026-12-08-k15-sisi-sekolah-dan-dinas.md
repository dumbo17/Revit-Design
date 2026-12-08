# K15 di sisi sekolah dan dinas; fitur 04 v0.3

**Tanggal:** 2026-12-08 · **Cabang:** `docs/k15-sisi-sekolah-dan-dinas` (dari `docs/fitur-04-tenggat-ekspor-istilah`)

Melengkapi yang tercatat "belum" di catatan fitur 04 v0.2: akibat K15 (lewat tenggat revisi = terkunci dan otomatis ditolak) di halaman sekolah dan dinas, serta dua layar fitur 04 yang teksnya baru ada di dokumen.

## Yang berubah

| Fitur | Layar | Perubahan |
|---|---|---|
| 02 sekolah | `USL-01-beranda` | Kartu "Permintaan Revisi Data" menyebut akibat lewat tenggat; tenggat menjadi cap dengan jam dan sisa hari |
| 02 sekolah | `USL-02b-tabel-menu-revisi` | Banner "Informasi Revisi Data" menyebut akibat lewat tenggat |
| 02 sekolah | `USL-02c-tabel-menu-ditolak-tenggat` (**baru**) | Banner galat "1 menu ditolak karena lewat tenggat revisi"; baris bercap "Ditolak · lewat tenggat"; kolom Verifikasi Berkas "Ditolak" |
| 03 dinas | `PMD-03-detail-sekolah` | Banner revisi menyebut akibat lewat tenggat |
| 03 dinas | `PMD-03b-detail-sekolah-ditolak-tenggat` (**baru**) | Cap "1 Menu Ditolak"; banner galat; baris bercap "Ditolak · lewat tenggat" |
| 04 direktorat | `DIR-03a-dialog-setujui` (**baru**) | Dialog "Setujui" / "Ya, Setujui" (K17); tombol "Setujui" di DIR-03 menuju ke sini |
| 04 direktorat | `DIR-03e-verifikasi-sekolah-tersimpan` (**baru**) | Sesudah hasil disimpan dan sekolah ditolak: banner "Sekolah Ditolak" + "Alasan Penolakan:", semua keputusan bertanda "Terkunci", Tambah Menu dan Simpan mati |

Dokumen: `design/fitur-02-pengusulan.md` dan `design/fitur-03-pemantauan-pemda.md` mendapat baris K15 di §2.3 dan state baru di daftar layar; `design/fitur-04-pengusulan-direktorat.md` v0.3 (daftar layar, §7.2, §9 butir 8 dan 12, checklist). Fitur 04 menjadi 20 layar, fitur 02 8 layar, fitur 03 13 layar.

Tinggi bingkai diukur: USL-01 1740, USL-02b 960, USL-02c 960, PMD-03 2360, PMD-03b 2320, DIR-03a 460, DIR-03e 1940.

## Dari kode

`VerifikasiSekolah.tsx` menampilkan kartu "Sekolah Tidak Layak" + "Alasan Penolakan:" bila `isVerifikasi` benar, `verifikasiPusat` salah, dan `catatan` terisi; pada keadaan itu Tambah Menu dan Simpan Hasil Verifikasi mati. DIR-03e mengikuti itu, dengan istilah K17.

## Asumsi dan yang belum

- Kalimat akibat dan catatan otomatis adalah usulan (≈); teks akhirnya mengikuti BE.
- Kapan sekolah berstatus ditolak dan dari mana alasan tingkat sekolah diisi belum jelas dari kode (fitur 04 §9 butir 8).
- Di DIR-03e tombol ubah diganti teks "Terkunci". Di aplikasi tombolnya tetap tampil dalam keadaan mati.
- Halaman detail menu sekolah (USL-03/04) untuk menu yang ditolak tidak digambar; polanya "Data Terkunci" yang sudah ada.
- Contoh tanggal fitur 02 (28 Feb 2027) tidak diselaraskan dengan contoh fitur 04 (Desember 2026).
- Diperiksa lewat tangkapan layar: DIR-03e, USL-01, USL-02c. Tidak diperiksa: PMD-03, PMD-03b, DIR-03a, USL-02b.
