# Fitur 03 v0.3: detail sekolah, persen verifikasi direktorat, beranda pemantau

**Tanggal:** 2026-12-08 · **Cabang:** `docs/fitur-03-detail-dan-beranda` (dari `docs/fitur-03-pantau-berkas`)

## Keputusan pemilik produk

| # | Keputusan |
|---|---|
| K5 | Monitoring Berkas diberi jalan ke detail sekolah dan menampilkan persen verifikasi direktorat per sekolah. |
| K6 | Beranda dinas disesuaikan dengan peran memantau; kartu yang tidak lagi relevan diganti. |
| K7 | Verifikasi oleh dinas dihapus. Yang memverifikasi hanya direktorat. |

Ketiganya menjawab pertanyaan terbuka v0.2 (§9 butir 2, 3, 4).

## Yang berubah

| Hal | Sebelum | Sesudah |
|---|---|---|
| `design/fitur-03-pemantauan-pemda.md` | v0.2, dua layar | v0.3, lima layar: PMD-01 sampai PMD-05 |
| PMD-02 Monitoring Berkas | delapan kolom | ditambah kolom "Verifikasi Direktorat" (batang hijau + persen) dan "Aksi" (tombol Detail); cap "N Revisi" di bawah nama sekolah; kartu Perlu Revisi berisi jumlah sekolah yang punya revisi |
| PMD-03 Detail sekolah, PMD-04 Detail Rehabilitasi, PMD-05 Detail Pembangunan | dihapus di v0.2 | masuk lagi (dulu PMD-06, 07, 08); dibuka dari Monitoring Berkas dan beranda; "Kembali" menuju Monitoring Berkas |
| PMD-01 Beranda | kartu "Kuota per Bentuk Pendidikan"; keterangan "Sekolah diusulkan" | kartu kuota diganti "Progres Unggah per Jenjang"; keterangan menjadi "Sekolah sasaran di wilayah Anda"; panel baru "Sekolah yang Perlu Ditindaklanjuti" di atas Log Aktivitas |
| `design/fitur-02-pengusulan.md` | §2.2 mencantumkan `hasVervalDinas`; §9 butir 7 belum terjawab | `hasVervalDinas` ditandai tidak ditampilkan; butir 7 ditutup dengan K7. Tidak ada layar fitur 02 yang berubah: halaman sekolah memang hanya menampilkan verifikasi pusat |
| Mockup fitur 03 | 9 layar | 12 layar: ditambah PMD-03, PMD-04, PMD-05; Beranda (isi, memuat) digambar ulang; enam layar Monitoring Berkas diperbarui |
| `README.md` | fitur 03 draf v0.2 | draf v0.3 |

## Alasan isi beranda

Beranda lama hanya berisi angka gabungan, jadi pemantau tidak tahu sekolah mana yang harus dihubungi. Susunan baru menjawab tiga pertanyaan, dari atas ke bawah: seberapa jauh unggahan (kartu angka, per jenjang), seberapa jauh verifikasi direktorat, dan sekolah mana yang perlu ditindaklanjuti (ada revisi, belum mulai, atau lama tidak mengunggah). Yang dipertimbangkan tetapi tidak dipakai dicatat di dokumen desain §6.2.

## Yang perlu dari tim BE dan FE

1. Data Monitoring Berkas: `persentaseVervalDirektorat`, `jumlahRevisiMenu`, dan id sekolah per baris. Dua yang pertama sudah dipakai halaman Daftar Sekolah (`Perencanaan.tsx`). Halaman ini masih memakai data contoh.
2. Data beranda: rekap per jenjang (jumlah sekolah, jumlah yang lengkap, rata-rata persen berkas) dan tanggal unggahan terakhir per sekolah. Keduanya belum ada di `DashboardData`.
3. Tombol kembali di `PerencanaanDetail.tsx` diarahkan ke `/dinas/monitoring-berkas`.
4. `percentDinas` di `sekolahpilih/Dokumen.tsx` dihitung tetapi tidak dipakai; bisa dibuang. Penghapusan `hasVervalDinas` dari data adalah keputusan tim BE.

## Tinggi bingkai

Semua 25 layar diukur ulang di Chrome tanpa kepala sesudah font termuat. Layar fitur 01 dan 02 tidak berubah. Pada putaran ini skrip ukur sempat ikut menghapus `min-height` tombol dan butir menu, sehingga lima bingkai baru terukur 40–70 px terlalu pendek; ketahuan dari tangkapan layar dan dibetulkan sebelum disimpan.

## Pemeriksaan

- `python3 scripts/mockup.py`: 3 fitur, 25 layar.
- Tangkapan layar PMD-01, PMD-02, PMD-02b, PMD-02f, PMD-03, PMD-04 dilihat satu per satu. PMD-05 tidak dilihat ulang; isinya sama dengan versi di commit `32def74`, hanya tautan dan butir menu aktifnya yang diganti.
- Kontras pasangan baru dihitung: `status/success` di lintasan batang 4,63; `text/primary` di `status/warning` subtle 12,55.
- Aplikasi `revit-fe-react` tidak dijalankan; susunan halaman dari pembacaan kode.

## Pertanyaan yang masih terbuka

Dokumen desain §9: istilah "Sekolah sasaran", persen verifikasi di kepala halaman detail, ambang "Tertinggal" (diusulkan 7 hari), penyeragaman "Verval Pusat" dan "Verifikasi Direktorat", Pengguna dan Pengaturan, dinas provinsi.
