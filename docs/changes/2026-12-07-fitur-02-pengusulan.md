# Desain fitur 02: pengusulan oleh sekolah

Tanggal: 2026-12-07
Status: selesai untuk dokumen; mockup high-fi, prototipe, dan pembaruan fondasi belum dikerjakan
Lingkup: `design/fitur-02-pengusulan.md` (baru), `README.md`
Branch: `docs/fitur-02-pengusulan` (dibuat dari `docs/fondasi-auro-alaska`, karena fondasi v0.2 belum masuk `main`)

## Tujuan dan konteks

Diminta desain fitur 02 untuk pengusulan, dengan sepuluh butir gambaran besar: masuk SSO Dapodik akun kepala sekolah, pemeriksaan longlist (masuk atau "sekolah tidak masuk"), dashboard, melengkapi dokumen per menu (tanah, pembangunan, rehabilitasi), kirim dengan persetujuan, dan pantau verval.

Fondasi dan PRD menempatkan pengusulan di fase A, yang selama ini disebut "menu lama". File baru ini merancang ulang sisi sekolah dari fase A dengan pola fondasi (kartu tahap, daftar tugas, cap status).

## Perilaku sebelum dan sesudah

Pembanding "sebelum" adalah halaman yang berjalan di `revit-fe-react` (commit `96cf4a7`).

| Hal | Sebelum (as-built) | Sesudah (desain) |
|---|---|---|
| Sekolah di luar longlist | Tidak ada halaman khusus; SSO gagal kembali ke halaman masuk dengan toast | USL-00: halaman yang menyebut sekolah, tahun program, dan dinas yang dihubungi |
| Beranda | Daftar menu contoh dan kartu ringkas | Kartu tahap Pengusulan, tiga tugas berurutan, tenggat, satu tombol "Lanjutkan" |
| Daftar menu | Tabel dengan kolom ikon centang (unggah, verval dinas, verval pusat) | Daftar berkelompok yang menulis apa yang masih kurang |
| Rehabilitasi | Ruang, Form PUPR, lalu komponen + tingkat + persen kerusakan + 6 foto per komponen | Ruang, Form PUPR, 6 foto bernama sisi. Isian per komponen diusulkan dicabut (pertanyaan terbuka) |
| Kirim | Simpan per halaman; tidak ada langkah kirim yang jelas | Satu halaman periksa kembali + pernyataan + "Kirim usulan" |
| Pantau verval | Ikon centang per kolom | Garis tahap, panel "Perlu perbaikan", tabel status berteks per butir |

Aturan yang dipertahankan dari as-built: empat status tanah, tiga jenis pembangunan, ruang dan bangunan dari Dapodik, Form PUPR berupa PDF, foto dengan lokasi, batas ukuran berkas (sertifikat 5 MB, foto 5 MB, foto lahan 10 MB).

## Rincian perubahan

| Berkas | Perubahan | Alasan dan dampak |
|---|---|---|
| `design/fitur-02-pengusulan.md` (baru) | Sebelas bagian sesuai template README: lingkup, referensi, 10 keputusan desain, 3 flow Mermaid, 10 layar `USL-00`–`USL-09`, wireframe, aturan dan teks, design system, 12 pertanyaan terbuka, 6 tugas uji, checklist | Inti permintaan. Ikut digabung oleh `scripts/gabung.sh`. |
| `README.md` | Baris fitur 02 di tabel isi; rencana fitur berikutnya bergeser menjadi 03–11 | Nomor 02 semula untuk "Persiapan & tolak bantuan". |
| `docs/changes/README.md` | Baris baru | — |

Fondasi dan fitur 01 **tidak diubah**. Tambahan yang diusulkan untuk fondasi (komponen `PhotoSlot`, `ReviewTrack`, `DapodikField`, `MapPointPicker`; teks status "Sedang diisi" dan "Lengkap"; tiga kode kunci; tahap "Pengusulan"; layar `USL-`) didaftar di §8.9 file fitur dan menunggu persetujuan, sesuai aturan README nomor 3.

## Validasi

| Pemeriksaan | Hasil aktual | Cakupan dan batasan |
|---|---|---|
| Aturan as-built dibaca dari kode `revit-fe-react` | Pilihan, batas ukuran, dan nama kolom di §6–§7 cocok dengan `Dokumen.tsx`, `DokumenPembangunan.tsx`, `DokumenRehab.tsx`, `TambahMenuDialog.tsx`, dan data contoh di `src/data/dummy/sekolah` | Hanya FE. `revit-be` tidak dibaca, jadi nama enum status usulan dan kode galat ditandai (≈). |
| Kontras dihitung dengan skrip (rumus WCAG) | Semua pasangan di §8.1 lolos; tiga tipis (tautan di putih 4.88, pesan galat 4.68, garis cap galat 3.12) | Belum diuji di layar nyata. |
| Syarat dokumen dicocokkan dengan sumber luar | Siaran pers dan pemberitaan 2025–2026 menyebut status dan luas lahan siap bangun, foto ber-geotag enam sisi, dan formulir kerusakan PUPR | Juknis tahun program 2027 tidak ditemukan. Ambang tingkat kerusakan tidak terverifikasi dan tidak ditulis di desain. |
| `./scripts/gabung.sh` | Berjalan; `build/design.md` memuat fitur 01 dan 02 | — |
| Tautan relatif di berkas yang diubah | Menuju berkas yang ada | — |

Belum dilakukan: mockup high-fi, prototipe, uji pengguna, pembacaan kontrak `auro-accordion`, `auro-combobox`, `auro-radio`, dan `auro-dialog`.

## Tindak lanjut

1. Jawab pertanyaan terbuka §9 file fitur, terutama: siapa yang menetapkan menu, tanah belum bersertifikat, isian kerusakan per komponen, dan apakah sekolah di luar longlist boleh mengajukan diri.
2. Sepakati kode `SEKOLAH_TIDAK_MASUK_LONGLIST` dengan BE dan selaraskan dengan AUTH-04 di fitur 01.
3. Setelah disetujui, pindahkan usulan §8.9 ke fondasi (§7, §8.1, §8.4, §8.6, §9.6).
4. Mockup high-fi untuk USL-01, USL-05, USL-06, USL-08 di ponsel.

Rujukan: [desain pengusulan](../../design/fitur-02-pengusulan.md), [fondasi](../../design/00-fondasi.md), [desain login](../../design/fitur-01-login.md).
