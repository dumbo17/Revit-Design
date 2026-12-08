# Fitur 03 v0.4: istilah dan ambang "Tertinggal"

**Tanggal:** 2026-12-08 · **Cabang:** `docs/fitur-03-istilah-dan-ambang` (dari `docs/fitur-03-detail-dan-beranda`)

## Keputusan pemilik produk

| # | Keputusan | Penerapan |
|---|---|---|
| K8 | Istilah mengikuti yang sudah ada di aplikasi, supaya cocok dengan BE. | Keterangan kartu Total Sekolah di beranda kembali "Sekolah diusulkan". "Sekolah sasaran" (usulan v0.3) dibuang. |
| K9 | "Tertinggal" = 7 hari tanpa unggahan, sementara. | Tanda asumsi dicabut dari dokumen; ambang dicatat sebagai nilai yang mudah diganti. |
| K10 | Istilah verifikasi diseragamkan. | Dipakai "Verval Pusat" di semua layar fitur 03. |

## Kenapa "Verval Pusat", bukan "Verifikasi Direktorat"

Keputusannya hanya "seragamkan"; arah penyeragaman dipilih di sini, mengikuti K8. Di `revit-fe-react`, "Verval Pusat" sudah tampil di Monitoring Berkas dinas dan di halaman dokumen sekolah, dan nama datanya `hasVervalPusat`. "Verifikasi Direktorat" hanya muncul sebagai nama lembar Excel di halaman admin, dan "persetujuan direktorat" sekali di beranda dinas. Bila yang diinginkan sebaliknya, yang diganti tiga teks: kepala kolom PMD-02, subjudul kartu beranda, dan keterangan revisi.

## Yang berubah

| Hal | Sebelum | Sesudah |
|---|---|---|
| `design/fitur-03-pemantauan-pemda.md` | v0.3 | v0.4: K8–K10 di §2.3; §6.2, §6.3, §7, §8, §9 disesuaikan |
| PMD-01 Beranda | "Sekolah sasaran di wilayah Anda"; "Status persetujuan direktorat"; "Direktorat meminta revisi N menu" | "Sekolah diusulkan"; "Status verval pusat"; "Pusat meminta revisi N menu" |
| PMD-02 (empat layar) | kolom "Verifikasi Direktorat" | kolom "Verval Pusat" |

"Status persetujuan direktorat" adalah teks yang sudah ada di aplikasi; K10 mengubahnya.

## Pemeriksaan

- `python3 scripts/mockup.py`: 3 fitur, 25 layar. Tinggi PMD-01 dan PMD-02 diukur ulang.
- Tidak ada lagi "Verifikasi Direktorat", "persetujuan direktorat", atau "Sekolah sasaran" di sumber mockup fitur 03.
