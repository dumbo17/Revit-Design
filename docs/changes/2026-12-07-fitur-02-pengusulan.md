# Desain fitur 02: pengusulan oleh sekolah

Tanggal: 2026-12-07
Status: selesai untuk dokumen (v0.3, lihat dua bagian pembaruan di bawah); mockup high-fi, prototipe, dan pembaruan fondasi belum dikerjakan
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

## Pembaruan v0.2: disusun ulang di atas alur `revit-fe-react`

Diminta membaca `revit-fe-react` sebagai dasar, mempelajari alur penggunanya, dan memperbarui fitur 02. Draf v0.1 hanya mengambil aturan lewat pencarian kata di halaman peran `sekolah`; ternyata halaman yang dipakai sekolah longlist adalah peran `sekolahpilih`, dan beberapa aturannya berbeda.

Yang dibaca: `SSOCallback.tsx`, `AuthContext.tsx`, `utils/roleRouting.ts`, `utils/informasiFlagSekolah.ts`, `hooks/use-tahap-match.ts`, `services/sekolahApi.ts`, `services/ssoApi.ts`, dan empat halaman di `pages/sekolahpilih/`.

| Hal | v0.1 | v0.2 (mengikuti kode) |
|---|---|---|
| Penentu longlist | Pemeriksaan longlist yang diandaikan | PeranId `93001901` (`sekolahpilih`) dan `flagSekolah`; `93001900` atau flag lain → USL-00 |
| Status sekolah | Enum karangan (`draf`, `diperiksa_dinas`, …) | `flagSekolah`: `BelumTerpilih`, `SudahTerpilih`, `SudahPengurutan`, `SudahApproved`; ditambah `urutan` dan revisi |
| Tahap usulan | Tidak ada | Config `tahap` vs `SekolahData.tahap`; tahap berbeda mengunci data dan menyembunyikan kirim |
| Status tanah | 4 pilihan sertifikat | 5 pilihan: Milik, Hak Guna Pakai, Sewa, Hibah, Bukan Milik |
| Foto lahan | Di menu pembangunan | Di data tanah, maks. 6, tanpa GPS masih diterima |
| Menu pembangunan | Jenis + tanah atau bangunan + luas + foto | Jenis → tanah bersertifikat (semua jenis) → bangunan Dapodik (jenis 2 dan 3) |
| Foto ruang | 6 wajib, bernama sisi, cek radius, antrean offline | Min. 1, enam dianjurkan, bernomor 1–6, GPS di EXIF wajib; radius dan offline dicabut |
| Isian kerusakan per komponen | Diusulkan dicabut | Memang sudah tidak ada di `sekolahpilih` |
| Simpan | Otomatis | Tombol Simpan per menu dengan konfirmasi |
| Kirim | Halaman periksa + pernyataan baru | Halaman periksa dengan pernyataan, ringkasan, dan kotak setuju dari dialog yang berjalan |
| Perbaikan | "Kirim perbaikan" | Revisi sekali simpan, lalu terkunci permanen; alasan dan tenggat dari `/api/sekolah/revisi` |
| Pantau verval | 4 langkah + tabel dengan tanggal | 5 langkah (dikirim, dinas, pusat, pemeringkatan, persetujuan) dari kolom yang ada |
| Tenggat kirim, notifikasi email | Ada | Dicabut; kode tidak punya tanggal tutup (pertanyaan terbuka) |
| Layar | USL-00–09 | Tambah USL-10 Profil sekolah & kondisi ruang (dipindah dari beranda) |

File fitur sekarang memuat §2.2 (alur dan aturan yang berjalan, dengan asal berkasnya), tanda [ada]/[ubah]/[baru] per keputusan dan per layar, §7.5 (endpoint yang dipakai tiap layar), dan pertanyaan terbuka yang disusun ulang menjadi 13 butir.

Empat temuan di kode yang bukan bagian desain dicatat di §2.2 untuk tim FE dan **tidak diperbaiki**: status "sudah dikirim" di beranda dibaca dari `localStorage`; "Batalkan submit" tidak memanggil server; "Update Data dari Dapodik" nonaktif; unggah berkas tidak ikut perpanjangan token.

Batasan: `revit-be` tidak dibaca, dan aplikasi tidak dijalankan; semua aturan diturunkan dari kode FE. Halaman dinas dan direktorat untuk verval tidak dibaca.

## Pembaruan v0.3: tiga keputusan pemilik produk

Tiga pertanyaan terbuka v0.2 dijawab pada 7 Des 2026 dan diterapkan di file fitur (§2.3 di sana).

| Keputusan | Sebelum (v0.2, mengikuti kode) | Sesudah (v0.3) |
|---|---|---|
| Longlist sama dengan peran `sekolahpilih`; tidak ada perangkingan oleh dinas | Lima langkah verval termasuk "Pemeringkatan"; cap dan kode kunci untuk `SudahPengurutan` | Empat langkah: dikirim, verifikasi dinas, verifikasi pusat, persetujuan Direktorat Teknis. `SudahPengurutan` diperlakukan sebagai "terkirim". Cap "Pemeringkatan" dan kode `SUDAH_PEMERINGKATAN` dihapus. |
| Enam foto ruang wajib dan diberi keterangan sisi | Minimal 1 foto, enam dianjurkan, kotak berlabel Foto 1–6 | Enam sisi wajib: Depan, Belakang, Kiri, Kanan, Plafon, Lantai (dipetakan ke `fotoKe` 1–6), masing-masing dengan petunjuk. Simpan ditolak bila ada sisi kosong, dengan daftar sisi yang kurang. |
| Sekolah di luar longlist ditolak saat masuk | USL-00 sebagai halaman penjelasan sesudah masuk, dengan tautan ke profil sekolah | USL-00 menjadi halaman penolakan di sisi halaman masuk: tanpa sesi, tanpa profil, tombol kembali ke halaman masuk. |

Dua hal yang saya putuskan sendiri saat menerapkan dan perlu dikonfirmasi:

- Nama dan petunjuk enam sisi adalah usulan desain; keputusan hanya menyebut "diberi informasi sisi" (§9 butir 1 file fitur).
- "Verifikasi dinas" tetap ditampilkan. Keputusan menghapus perangkingan oleh dinas, dan saya menafsirkan verifikasi dinas tetap ada karena kolom `hasVervalDinas` masih dikirim (§9 butir 2).

Ketiga keputusan mengubah perilaku yang berjalan, jadi butuh perubahan di `revit-be` dan `revit-fe-react`: `GET /api/sso` menolak sekolah di luar longlist tanpa token, dan simpan rehabilitasi menolak bila foto kurang dari enam. Keduanya didaftar di §9 butir 3 file fitur dan **belum dikerjakan**.

Fitur 01 tidak diubah. Kode `SSO_SEKOLAH_TIDAK_TERDAFTAR` di AUTH-04 sekarang tumpang tindih dengan USL-00 (§9 butir 9).

## Tindak lanjut

1. Jawab pertanyaan terbuka §9 file fitur, terutama: nama enam sisi (butir 1), apakah dinas masih memverifikasi (butir 2), dan perubahan yang diminta dari BE (butir 3).
2. Selaraskan USL-00 dengan AUTH-04 di fitur 01 (§9 butir 9).
3. Setelah disetujui, pindahkan usulan §8.9 ke fondasi (§7, §8.1, §8.4, §8.6, §9.6).
4. Mockup high-fi untuk USL-01, USL-05, USL-06, USL-08 di ponsel.

Rujukan: [desain pengusulan](../../design/fitur-02-pengusulan.md), [fondasi](../../design/00-fondasi.md), [desain login](../../design/fitur-01-login.md).
