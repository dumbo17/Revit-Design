# Fitur 02: Pengusulan oleh Sekolah (longlist, data dukung, kirim, pantau verval)

> **Status:** draf desain v0.1 (2026-12-07) · **Fondasi:** `00-fondasi.md` v0.2 (token, komponen, aturan teks) · **Rujukan PRD:** §8.1 fase A (A1 submit sekolah, A2 data dukung, A3 verifikasi + revisi), §9 baris Sekolah, §6 (SSO dan data Dapodik), §15 Lapangan · **Rujukan as-built:** halaman `sekolah/Dokumen`, `DokumenPembangunan`, `DokumenRehab` di `revit-fe-react`
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. ID layar memakai prefiks `USL-`.

## 1. Ruang lingkup & peran

Fitur ini mencakup apa yang dikerjakan **kepala sekolah** sejak berhasil masuk sampai usulannya selesai diperiksa.

| Bagian | Isi | Butir permintaan |
|---|---|---|
| Pemeriksaan longlist | Sesudah SSO Dapodik, Revit memeriksa apakah sekolah masuk longlist tahun program berjalan. Masuk → beranda. Tidak masuk → halaman "tidak masuk longlist". | 1–4 |
| Beranda pengusulan | Kartu tahap Pengusulan, daftar tugas, tenggat kirim | 4 |
| Data tanah | Status tanah, data sertifikat, berkas sertifikat, titik koordinat | 5, 6 |
| Menu pembangunan | Pilihan status pembangunan dan dokumen pendukungnya | 5, 7 |
| Menu rehabilitasi | Pilih ruang dari Dapodik, unggah Form PUPR, foto ruang | 5, 8 |
| Kirim usulan | Periksa kembali, pernyataan persetujuan, kirim | 9 |
| Pantau verval | Kemajuan pemeriksaan per menu: dinas, lalu pusat; perbaikan bila diminta | 10 |

| Peran | Yang dilakukan di fitur ini |
|---|---|
| Sekolah (kepala sekolah/lembaga) | Semua layar `USL-`. |
| Dinas pendidikan | Menyusun longlist dan memeriksa tahap pertama. Layarnya di luar file ini; yang dirancang di sini hanya hasilnya di sisi sekolah. |
| Direktorat (Teknis/Admin) | Memeriksa tahap kedua. Sama, di luar file ini. |

Di luar cakupan: layar masuk dan galat SSO lain (fitur 01), penyusunan longlist oleh dinas, layar verval dinas dan pusat, finalisasi sasaran dan SK Penetapan Sasaran, serta semua fase B–F.

**Catatan penomoran.** README semula merencanakan nomor 02 untuk "Persiapan & tolak bantuan". Karena pengusulan terjadi lebih dulu (fase A), ia mengambil nomor 02 dan rencana lain bergeser satu nomor.

**Catatan terhadap fondasi.** Fondasi v0.2 menyebut cakupannya fase B–F dan menu fase A sebagai "menu lama". File ini merancang ulang sisi sekolah dari fase A dengan pola yang sama (kartu tahap, daftar tugas, cap status), supaya kepala sekolah tidak berpindah gaya layar saat sekolahnya ditetapkan. Tambahan untuk fondasi dicatat di §8.9.

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-07. Referensi umum ada di `00-fondasi.md` §3.

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| Kode `revit-fe-react` (commit `96cf4a7`) | dibaca 7 Des 2026 | Aturan yang sudah berjalan: empat pilihan status tanah, tiga jenis pembangunan, ruang dari Dapodik, Form PUPR berupa PDF, foto dengan GPS di EXIF, batas ukuran berkas, kolom "unggah, verval dinas, verval pusat" per menu. Desain ini mempertahankan aturannya dan mengubah susunan layarnya. |
| [Siaran pers Kemendikdasmen: Revitalisasi sekolah 2026](https://www.kemendikdasmen.go.id/siaran-pers/14786-revitalisasi-sekolah-2026-prioritaskan-yang-rusak-berat-3t-dan-terdampak-bencana) dan [pemberitaan pengajuan lewat aplikasi](https://www.detik.com/edu/sekolah/d-8220960/mulai-2026-sekolah-bisa-langsung-ajukan-revitalisasi-lewat-link-ini) | 2025–2026 | Dokumen yang diminta dari sekolah: status dan luas lahan siap bangun, foto kerusakan ber-geotag dari **enam sisi**, dan formulir kerusakan bangunan sesuai ketentuan Kementerian PUPR. Juknis resmi tahun program 2027 belum ditemukan, jadi daftar syarat akhir **perlu dikonfirmasi tim**. |
| [GOV.UK Design System: File upload](https://design-system.service.gov.uk/components/file-upload) | komponen diperbarui Mar 2025 | Hanya minta berkas yang memang menentukan layanan; sebut jenis dan ukuran berkas sebelum pengguna memilih. |
| [DWP Design System: File upload](https://design-system.dwp.gov.uk/contribute/file-upload) | dibaca 7 Des 2026 | Temuan riset mereka: pengguna mengira berkas yang sudah tampil di daftar berarti sudah **terkirim**. Karena itu "tersimpan" dan "dikirim" dibedakan tegas di setiap layar (§3 butir 5). |
| [Queensland Health Design System: File upload](https://www.design-system.health.qld.gov.au/components/file-upload/tabs/overview) | dibaca 7 Des 2026 | Galat yang tidak akan sembuh dengan mengulang (jenis salah, terlalu besar) tidak diberi tombol "Coba lagi", hanya "Ganti berkas". |
| GOV.UK *Task list* dan *Check answers* | GOV.UK Frontend v5+ | Sudah dipakai fondasi §8.1 dan fitur 01. Dipakai lagi di USL-01 dan USL-07. |
| Ambang tingkat kerusakan (ringan, sedang, berat) | **tidak terverifikasi** | Pencarian tidak menemukan angka ambang di peraturan yang bisa dikutip. Desain ini tidak menampilkan angka ambang; tingkat kerusakan dibaca dari menu usulan dan Form PUPR. |

## 3. Keputusan desain (dan alasannya)

1. **Longlist diperiksa sekali, tepat sesudah SSO, dan hasilnya satu dari dua halaman.** Sekolah yang tidak masuk longlist tidak pernah melihat beranda kosong; mereka melihat halaman yang menyebut nama sekolah, tahun program, dan ke mana harus bertanya.
2. **Beranda pengusulan memakai kartu tahap dan daftar tugas yang sama dengan beranda pelaksanaan** (fondasi §8.1). Pengusulan tampil sebagai tahap sebelum tahap 1, dengan label "Pengusulan", supaya penomoran tahap 1–6 pelaksanaan tidak berubah.
3. **Tanah diisi lebih dulu.** Menu pembangunan di lahan kosong hanya bisa memilih bidang tanah yang sertifikatnya sudah lengkap. Urutan ini ditunjukkan di daftar tugas, dan menu yang belum bisa diisi memakai `LockedAction` dengan alasan, tidak disembunyikan.
4. **Data dari Dapodik tampil baca saja dan menyebut asalnya.** Luas tanah, daftar bangunan, dan daftar ruang tidak diketik ulang. Bila datanya salah, layar memberi tahu bahwa perbaikannya di Dapodik, lalu menyediakan tombol **Tarik ulang dari Dapodik**.
5. **"Tersimpan" berbeda dari "dikirim".** Setiap isian tersimpan otomatis sebagai draf. Dinas baru melihat usulan setelah kepala sekolah menekan **Kirim usulan** di USL-07. Kedua kata itu tidak pernah dipertukarkan, dan pita "Belum dikirim" tetap tampil di beranda sampai usulan terkirim.
6. **Kelengkapan dihitung server.** Layar menampilkan "3 dari 4 syarat terpenuhi" dari jawaban BE dan tidak memutuskan sendiri sebuah menu sudah lengkap (fondasi prinsip 4).
7. **Foto ruang diambil dari kamera di lokasi, enam sisi, satu per satu.** Tiap sisi punya kotaknya sendiri dengan nama sisi, sehingga kepala sekolah tahu foto mana yang belum ada. Foto tanpa lokasi tidak diterima; foto di luar radius sekolah diterima dengan keterangan wajib (≈, mengikuti fondasi §6.2).
8. **Satu kali kirim untuk seluruh usulan, bukan per menu.** Dinas memeriksa usulan satu sekolah sebagai satu berkas. Sesudah dikirim, isian terkunci. Yang terbuka kembali hanya butir yang diminta diperbaiki.
9. **Kemajuan verval ditampilkan per menu sebagai tiga langkah berurutan** (Dikirim → Dinas → Pusat), dengan teks status dan catatan pemeriksa. Kepala sekolah tidak perlu menebak arti ikon centang seperti di tabel lama.
10. **Tingkat kerusakan tidak diketik ulang per komponen** (≈). Halaman lama meminta komponen (atap, dinding, lantai, …), tingkat, dan persen kerusakan, padahal isinya sama dengan Form PUPR yang diunggah. Usulan: cukup Form PUPR dan foto. Bila direktorat membutuhkan angka per komponen untuk pemeringkatan, bagian itu ditambahkan di USL-05 (§9 butir 4).

## 4. User flow

### 4.1 Dari masuk sampai usulan terkirim

```mermaid
flowchart TD
  E0[Titik masuk: surat edaran dinas / tautan dari email / buka revit…go.id] --> L[⬚ AUTH-01 Masuk dengan SSO Dapodik, akun kepala sekolah]
  L --> CB[⬚ AUTH-03 Memproses masuk]
  CB -->|bukan kepala sekolah, sesi kedaluwarsa, dsb.| A4[⚠ AUTH-04 fitur 01]
  CB --> Q{Sekolah masuk longlist tahun program ini?}
  Q -->|tidak| X[⚠ USL-00 Sekolah tidak masuk longlist]
  Q -->|pemeriksaan gagal / server galat| XE[⚠ USL-00 galat + Coba lagi]
  Q -->|ya, lebih dari satu sekolah ≈| P[⬚ Pilih sekolah] --> H
  Q -->|ya| H[⬚ USL-01 Beranda pengusulan]
  H -->|masa pengusulan sudah ditutup, belum kirim| HT[⚠ USL-01 baca saja + info tenggat lewat]
  H --> T[⬚ USL-02 Data tanah: status, sertifikat, koordinat]
  T -->|unggah gagal| TE[⚠ Berkas tetap di daftar + Coba lagi / Ganti berkas]
  T --> M[⬚ USL-03 Daftar menu usulan]
  M --> MP[⬚ USL-04 Menu pembangunan: pilih status pembangunan + dokumen]
  M --> MR[⬚ USL-05 Menu rehabilitasi: ruang Dapodik + Form PUPR + foto]
  MP -->|tanah belum lengkap| MPL[⚠ Opsi lahan kosong terkunci: Lengkapi data tanah dulu →]
  MR --> F[⬚ USL-06 Ambil foto 6 sisi]
  MP --> C{Semua syarat terpenuhi?}
  F --> C
  C -->|belum| H
  C -->|ya| K[⬚ USL-07 Periksa kembali + pernyataan]
  K -->|kirim gagal| KE[⚠ Banner galat, isian tetap, Coba lagi]
  K --> S[⬚ USL-07b Usulan terkirim]
  S --> V[⬚ USL-08 Pantau verval]
```

### 4.2 Foto ruang di lokasi (USL-06)

```mermaid
flowchart TD
  R0[⬚ USL-05: pilih sisi yang belum ada fotonya] --> R1{Perangkat}
  R1 -->|ponsel| R2[Minta izin kamera dan lokasi]
  R1 -->|laptop| R7[Pilih berkas foto yang punya data lokasi]
  R2 -->|izin ditolak| E1[⚠ Petunjuk mengaktifkan izin di browser + Coba lagi]
  R2 --> R3[Kamera belakang → ambil foto]
  R3 --> R4{Lokasi didapat?}
  R4 -->|tidak, 20 dtk| E2[⚠ Lokasi belum didapat: pindah ke tempat terbuka, Ambil ulang]
  R4 -->|ya, di luar radius sekolah| E3[⚠ Peringatan + keterangan wajib]
  R4 -->|ya| R5[Pratinjau: Pakai foto ini / Ambil ulang]
  R7 -->|tanpa data lokasi| E4[⚠ Foto tidak punya lokasi, tidak diterima]
  R7 --> R5
  E3 --> R5
  R5 --> R6[Kompres → unggah dengan progres]
  R6 -->|jaringan putus| E5[⚠ Tersimpan di perangkat, diunggah saat tersambung]
  R6 --> R8[Sisi terisi → sisi berikutnya dibuka otomatis]
```

### 4.3 Pantau verval dan perbaikan

```mermaid
flowchart TD
  N[Notifikasi / email: ada catatan pemeriksa] --> V[⬚ USL-08 Pantau verval]
  V --> D{Hasil per menu}
  D -->|menunggu dinas / pusat| W[Status Sedang diperiksa + sudah berapa hari]
  D -->|diminta perbaikan| B[⬚ USL-09 Perbaikan: catatan pemeriksa di atas isian yang dibuka]
  B --> B1[Ganti berkas / foto / pilihan] --> B2[Kirim perbaikan] --> V
  B -->|tenggat perbaikan lewat| BL[⚠ Terkunci + alasan + kontak dinas]
  D -->|lolos dinas dan pusat| OK[Cap Lolos verifikasi]
  D -->|tidak lolos| NO[Cap Tidak lolos + alasan]
  OK --> SK[Menunggu penetapan sasaran → hasil: Disetujui / Cadangan / Ditolak]
  SK -->|Disetujui dan SK sah| S01[⬚ S-01 Beranda pelaksanaan, tahap Persiapan]
```

## 5. Daftar layar

| ID | Layar | State wajib | PRD / butir |
|---|---|---|---|
| USL-00 | Sekolah tidak masuk longlist | tidak masuk longlist, pemeriksaan gagal (coba lagi), memuat | butir 3 |
| USL-01 | Beranda pengusulan | memuat (skeleton), belum mulai, sedang diisi, siap dikirim, terkirim, ada perbaikan, lolos, tidak lolos, masa pengusulan ditutup, hasil penetapan | butir 4, PRD §9 |
| USL-02 | Data tanah | kosong (Dapodik tidak punya data tanah), daftar bidang, isi/ubah, mengunggah, unggah gagal, koordinat di luar radius, tersimpan, terkunci (sudah dikirim) | butir 6, A2 |
| USL-03 | Daftar menu usulan | memuat, kosong (dinas belum menetapkan menu), daftar campuran, filter tanpa hasil | butir 5 |
| USL-04 | Menu pembangunan | belum pilih status, tiga varian status, tanah belum lengkap (terkunci), mengunggah, galat, lengkap, terkunci | butir 7 |
| USL-05 | Menu rehabilitasi | belum pilih ruang, ruang sudah dipakai menu lain, Form PUPR belum/sudah, foto 0–6, lengkap, terkunci | butir 8 |
| USL-06 | Ambil foto ruang | izin ditolak, mencari lokasi, lokasi gagal, di luar radius, pratinjau, mengunggah, tersimpan di perangkat (offline), berhasil | butir 8, PRD §15 |
| USL-07 | Periksa kembali & kirim | belum lengkap (daftar yang kurang), siap, pernyataan belum dicentang, mengirim, gagal, terkirim (07b) | butir 9 |
| USL-08 | Pantau verval | menunggu dinas, menunggu pusat, perlu perbaikan, lolos, tidak lolos, hasil penetapan | butir 10, A3 |
| USL-09 | Perbaikan butir | catatan pemeriksa, mengganti, terkirim ulang, tenggat lewat | butir 10, A3 |

## 6. Wireframe

Data contoh fiktif: SDN 2 Wonosari, NPSN 20312345, Kabupaten Gunungkidul, tahun program 2027. Sama dengan contoh di fondasi §10.

### 6.1 USL-00 Sekolah tidak masuk longlist

Memakai kerangka AUTH-04 (fitur 01 §6.4), tanpa top bar aplikasi karena pengguna belum punya ruang kerja.

```
┌ Sekolah tidak masuk longlist ───────────────────────────────────────┐
│ SDN 2 Wonosari (NPSN 20312345) tidak masuk longlist Revitalisasi    │
│ Satuan Pendidikan tahun program 2027, jadi belum ada yang perlu     │
│ Anda isi di Revit.                                                  │
│                                                                     │
│ Longlist disusun dinas pendidikan dari data Dapodik.                │
│                                                                     │
│ Yang bisa Anda lakukan                                              │
│ 1. Tanyakan ke Dinas Pendidikan Kabupaten Gunungkidul apakah        │
│    sekolah Anda diusulkan tahun ini.                                │
│ 2. Pastikan data sarana prasarana di Dapodik sudah mutakhir.        │
│                                                                     │
│ [ Keluar ]      Hubungi helpdesk                                    │
│ Kode rujukan: USL-LL-4C1E                                           │
└─────────────────────────────────────────────────────────────────────┘
```

- Judul halaman memakai kalimat yang sama dengan yang dicari pengguna ("tidak masuk longlist"), bukan "akses ditolak".
- Tombol utama **Keluar** (mengakhiri sesi Revit). Tidak ada tautan ke beranda.
- Varian *pemeriksaan gagal*: "Kami belum bisa memeriksa longlist. Ini bukan berarti sekolah Anda tidak masuk." + **Coba lagi**.
- Nama dinas diambil dari wilayah sekolah dan aturan jenjang–wilayah BE (SMA/SMK/SLB → dinas provinsi, dengan pengecualian Papua dan DKI) [PRD §3.2].

### 6.2 USL-01 Beranda pengusulan, mobile 360 px

```
┌──────────────────────────────┐
│ ≡  Revit         2027 · SD   │
├──────────────────────────────┤
│ SDN 2 Wonosari               │
│ NPSN 20312345 · Gunungkidul  │
│ [CAP: BELUM DIKIRIM]         │
│ Tahap Pengusulan             │
├──────────────────────────────┤
│ ▌Kirim paling lambat         │
│ ▌28 Feb 2027 (12 hari lagi)  │
├──────────────────────────────┤
│ Yang perlu dilengkapi        │
│                              │
│ 1 Data tanah                 │
│   2 bidang · 1 lengkap       │
│   Sedang diisi            →  │
│                              │
│ 2 Menu usulan (5)            │
│   2 dari 5 lengkap           │
│   Sedang diisi            →  │
│                              │
│ 3 Periksa & kirim usulan     │
│   Belum bisa dimulai      ▾  │
│   Lengkapi dulu: 1 bidang    │
│   tanah, 3 menu              │
├──────────────────────────────┤
│ [ Lanjutkan: Rehabilitasi    │
│   ruang kelas 4 ]            │
├──────────────────────────────┤
│ Beranda  Tanah  Menu  Lain   │
└──────────────────────────────┘
```

- Tombol utama selalu menunjuk **butir berikutnya yang belum lengkap**, dengan namanya di label. Bila semua lengkap, tombol menjadi **Periksa & kirim usulan**.
- Tenggat: pita info. Tujuh hari terakhir menjadi pita peringatan. Sesudah lewat dan belum kirim: pita galat "Masa pengusulan ditutup 28 Feb 2027. Usulan Anda belum terkirim." dan semua isian baca saja.
- Navigasi bawah selama tahap pengusulan: Beranda · Tanah · Menu · Lain (Pantau verval, Bantuan, Akun). Sesudah usulan terkirim, **Pantau** menggantikan posisi Tanah, dan Tanah pindah ke Lain.

### 6.3 USL-01 desktop 1440 px

```
┌ Top bar: Logo · Revit · 2027 · SD ······························ Notifikasi · Akun ┐
├───────────────┬────────────────────────────────────────────────────────────────────┤
│ Beranda       │ SDN 2 Wonosari · NPSN 20312345 · Kab. Gunungkidul                  │
│ Data tanah    │ ┌ Tahap Pengusulan ──────────────────────── [cap: BELUM DIKIRIM] ┐ │
│ Menu usulan   │ │ Kirim paling lambat 28 Feb 2027 (12 hari lagi)                 │ │
│ Pantau verval │ │ ─────────────────────────────────────────────────────────────  │ │
│ Bantuan       │ │ 1  Data tanah              2 bidang · 1 lengkap  Sedang diisi →│ │
│               │ │ 2  Menu usulan             2 dari 5 lengkap      Sedang diisi →│ │
│               │ │ 3  Periksa & kirim usulan  Belum bisa dimulai  ▾               │ │
│               │ │                                                                │ │
│               │ │ [ Lanjutkan: Rehabilitasi ruang kelas 4 ]                      │ │
│               │ └────────────────────────────────────────────────────────────────┘ │
│               │ Sesudah dikirim, usulan diperiksa Dinas Pendidikan Kab. Gunungkidul│
│               │ lalu Direktorat SD. Hasilnya bisa dipantau di menu Pantau verval.  │
└───────────────┴────────────────────────────────────────────────────────────────────┘
```

Kartu tahap berlebar 8 kolom, rata kiri. Empat kolom kanan dibiarkan kosong pada tahap ini; tidak diisi kartu statistik.

### 6.4 USL-02 Data tanah

```
Data tanah                                              Asal data: Dapodik, ditarik 14 Feb 2027
Tanah yang dipakai untuk pembangunan harus punya sertifikat.     [ Tarik ulang dari Dapodik ]

┌ Bidang 1 · 5.000 m² ─────────────────────────────────────────── [cap: LENGKAP] ┐
│ Sertifikat Hak Pakai · No. 00412 · a.n. Pemerintah Kab. Gunungkidul            │
│ sertifikat-bidang-1.pdf · 1,8 MB                                     [ Ubah ]  │
└────────────────────────────────────────────────────────────────────────────────┘
┌ Bidang 2 · 3.500 m² ───────────────────────────────── [cap: 2 DARI 6 TERISI] ──┐
│ Status tanah *                                                                 │
│ ( ) Sertifikat Hak Milik        ( ) Sertifikat Hak Pakai                       │
│ ( ) Sertifikat Hak Guna Bangunan ( ) Surat Perjanjian Sewa                     │
│                                                                                │
│ Luas tanah                3.500 m²   (dari Dapodik)                            │
│ Luas lahan siap bangun *  [ 1.500 ] m²                                         │
│   Tidak boleh lebih dari luas tanah.                                           │
│ Nomor sertifikat *        [                         ]                          │
│ Atas nama *               [                         ]                          │
│ Tanggal terbit            [ 20 Agu 2019        ▾ ]                             │
│                                                                                │
│ Titik koordinat *         -7.9655, 110.6018      [ Ubah titik di peta ]        │
│   120 m dari titik sekolah di Dapodik                                          │
│                                                                                │
│ Berkas sertifikat *       PDF, maksimal 5 MB                                   │
│ [ Pilih berkas ]                                                               │
│                                                                                │
│ Tersimpan otomatis 10.42 WIB                         [ Simpan bidang tanah ]   │
└────────────────────────────────────────────────────────────────────────────────┘
```

- Satu bidang tanah = satu panel yang bisa dibuka (`auro-accordion`). Di ponsel hanya satu panel terbuka pada satu waktu.
- **Status tanah** berupa radio, bukan dropdown, karena pilihannya empat dan kepala sekolah perlu membandingkan (≈ daftar dari as-built; lihat §9 butir 2 untuk tanah wakaf/hibah).
- **Titik koordinat:** bawaan dari Dapodik. "Ubah titik di peta" membuka peta dengan satu penanda yang bisa digeser, dan kolom lintang/bujur yang bisa diketik sebagai padanan tanpa seret (WCAG 2.5.7). Di ponsel ada tombol "Pakai lokasi saya sekarang".
- Jarak ke titik sekolah dihitung BE. Di luar batas (≈ nilainya dari konfigurasi): peringatan "Titik ini 1,2 km dari sekolah. Periksa lagi, atau jelaskan alasannya." + kolom keterangan wajib. Tidak memblokir simpan.
- Kosong: "Dapodik belum mencatat data tanah untuk sekolah ini. Minta operator sekolah melengkapinya di Dapodik, lalu tarik ulang." + **Tarik ulang dari Dapodik**.

### 6.5 USL-03 Daftar menu usulan

```
Menu usulan (5)                                    [ Semua ▾ ]  [ Cari nama menu ]
Menu ditetapkan dinas pendidikan saat menyusun longlist.

Rehabilitasi
┌──────────────────────────────────────────────────────────────────────────────┐
│ Rehabilitasi ruang kelas · Ruang Kelas 4 · Rusak sedang        [cap: LENGKAP]│
│ Ruang, Form PUPR, 6 foto                                              Buka → │
├──────────────────────────────────────────────────────────────────────────────┤
│ Rehabilitasi ruang kelas · ruang belum dipilih          [cap: BELUM DIMULAI] │
│ 0 dari 3 syarat                                                       Isi →  │
├──────────────────────────────────────────────────────────────────────────────┤
│ Rehabilitasi ruang perpustakaan · Perpustakaan      [cap: 2 DARI 3 SYARAT]   │
│ Kurang: 2 foto                                                   Lanjutkan → │
└──────────────────────────────────────────────────────────────────────────────┘
Pembangunan
┌──────────────────────────────────────────────────────────────────────────────┐
│ Pembangunan ruang UKS beserta perabotnya · 1 ruang             [cap: LENGKAP]│
│ Lahan kosong, Bidang 1                                                Buka → │
├──────────────────────────────────────────────────────────────────────────────┤
│ Pembangunan toilet · 1 unit                             [cap: BELUM DIMULAI] │
│ 0 dari 3 syarat                                                       Isi →  │
└──────────────────────────────────────────────────────────────────────────────┘
```

- Daftar, bukan tabel berkolom centang. Setiap baris menyebut **apa yang masih kurang** dengan kata-kata.
- Dikelompokkan menurut jenis karena syaratnya berbeda. Urutan di dalam kelompok: yang belum lengkap di atas.
- Kepala sekolah **tidak menambah atau menghapus menu** (≈; lihat §9 butir 1). Bila sebuah menu tidak sesuai kondisi sekolah, tautan "Menu ini tidak sesuai?" membuka penjelasan untuk menghubungi dinas.
- Kosong: "Dinas pendidikan belum menetapkan menu untuk sekolah Anda." Tanpa tombol.

### 6.6 USL-04 Menu pembangunan

```
← Menu usulan
Pembangunan ruang UKS beserta perabotnya                    [cap: 1 DARI 3 SYARAT]
Kode 01.05.02.23 · 1 ruang

Status pembangunan *
Di mana ruang ini akan dibangun?
┌──────────────────────────────────────────────────────────────────────────┐
│ (•) Di tanah atau lahan kosong                                           │
├──────────────────────────────────────────────────────────────────────────┤
│ ( ) Di atas bangunan bertingkat, dak atau plat lantai sudah ada          │
├──────────────────────────────────────────────────────────────────────────┤
│ ( ) Di atas bangunan bertingkat, dak atau plat lantai belum ada          │
│     Struktur bangunan lama akan diperkuat lebih dulu.                    │
└──────────────────────────────────────────────────────────────────────────┘

── Bila "tanah atau lahan kosong" ────────────────────────────────────────
Bidang tanah *
(•) Bidang 1 · 5.000 m² · siap bangun 2.000 m² · Sertifikat Hak Pakai
( ) Bidang 2 · 3.500 m²   Belum bisa dipilih: sertifikat belum lengkap.
                          Lengkapi data tanah →
Luas lahan untuk ruang ini *   [ 36 ] m²
Foto lahan kosong *            JPG, PNG, atau PDF, maksimal 10 MB
[ Ambil foto ]  [ Pilih berkas ]

── Bila "di atas bangunan bertingkat" (kedua opsi) ───────────────────────
Bangunan yang ditambah lantainya *      (dari Dapodik)
(•) Gedung A · 2 lantai · 1.500 m² · dibangun 2010
( ) Gedung Perpustakaan · 1 lantai · 300 m² · dibangun 2018
Foto bangunan dan dak *        JPG atau PNG, maksimal 5 MB
[ Ambil foto ]  [ Pilih berkas ]

Tersimpan otomatis 10.51 WIB                        [ Simpan dan kembali ke menu ]
```

- Tiga opsi adalah `jenisPembangunan` 1, 2, 3 di as-built. Kalimatnya ditulis ulang supaya tidak memakai kata "disuntik"; arti teknisnya dijelaskan di baris bantuan.
- Bagian di bawah opsi berganti menurut pilihan, **tanpa** menghapus isian opsi lain selama halaman belum ditutup. Mengganti pilihan sesudah ada berkas terunggah memunculkan konfirmasi "Foto lahan kosong tidak dipakai lagi dan akan dihapus."
- Bidang tanah yang belum lengkap tetap tampil, tidak bisa dipilih, dan menyebut alasannya.
- Di ponsel, **Ambil foto** adalah tombol pertama; di laptop hanya **Pilih berkas**.

### 6.7 USL-05 Menu rehabilitasi

```
← Menu usulan
Rehabilitasi ruang perpustakaan                             [cap: 2 DARI 3 SYARAT]
Tingkat kerusakan menurut usulan dinas: Rusak sedang

1  Ruang yang direhabilitasi *                                         Terisi
   [ Perpustakaan · Gedung Perpustakaan · 96 m²                   ▾ ]
   Daftar ruang dari Dapodik, ditarik 14 Feb 2027.
   Ruang tidak ada di daftar? Tambahkan di Dapodik, lalu tarik ulang.

2  Form PUPR *                                                         Terisi
   Formulir penilaian kerusakan bangunan untuk gedung tempat ruang ini berada.
   PDF, maksimal 5 MB.                                  Unduh formulir kosong
   form-pupr-perpustakaan.pdf · 2,1 MB            [ Lihat ] [ Ganti ] [ Hapus ]

3  Foto ruang, 6 sisi *                                          4 dari 6 foto
   Ambil dari dalam ruang. Lokasi direkam otomatis.
   ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
   │ Depan  │ │Belakang│ │  Kiri  │ │ Kanan  │ │ Plafon │ │ Lantai │
   │ (foto) │ │ (foto) │ │ (foto) │ │ (foto) │ │   +    │ │   +    │
   │ 10.31  │ │ 10.32  │ │ 10.32  │ │ 10.33  │ │ Ambil  │ │ Ambil  │
   └────────┘ └────────┘ └────────┘ └────────┘ └────────┘ └────────┘

Tersimpan otomatis 10.33 WIB                        [ Simpan dan kembali ke menu ]
```

- Tiga bagian bernomor dalam satu halaman, masing-masing dengan status teks di kanan. Tidak dipecah menjadi tiga halaman karena kepala sekolah sering mengerjakannya tidak berurutan (foto dulu saat di ruang, Form PUPR belakangan dari kantor).
- **Ruang** memakai `auro-combobox` dengan pencarian. Ruang yang sudah dipakai menu rehabilitasi lain tampil dengan keterangan "dipakai di Rehabilitasi ruang kelas" dan tidak bisa dipilih (≈).
- Mengganti ruang sesudah ada foto: konfirmasi "Foto milik ruang sebelumnya akan dihapus."
- **Form PUPR** bisa diunggah sekali per bangunan (≈, as-built menyimpan `isUploadFormPupr` per bangunan). Bila bangunan itu sudah punya Form PUPR dari menu lain, tampil "Memakai Form PUPR Gedung A yang sudah diunggah" dengan pilihan **Ganti**.
- **Foto:** enam kotak tetap dengan nama sisi (≈ nama sisi perlu disepakati). Kotak kosong bergaris putus dan berlabel "Ambil". Ketuk foto terisi → pratinjau besar, waktu, koordinat, **Ambil ulang**, **Hapus**. Di ponsel kotak tersusun 3 × 2.

### 6.8 USL-06 Ambil foto ruang (ponsel)

```
┌──────────────────────────────┐   ┌──────────────────────────────┐
│ ← Plafon · foto 5 dari 6     │   │ ← Plafon · foto 5 dari 6     │
│                              │   │                              │
│                              │   │       (pratinjau foto)       │
│     (tampilan kamera)        │   │                              │
│                              │   │ 14 Feb 2027 10.34 WIB        │
│                              │   │ -7.9651, 110.6021            │
│ Lokasi didapat · ±8 m        │   │ 40 m dari titik sekolah      │
│                              │   │                              │
│        [ Ambil foto ]        │   │ [ Pakai foto ini ]           │
│                              │   │ Ambil ulang                  │
└──────────────────────────────┘   └──────────────────────────────┘
```

| Keadaan | Yang tampil |
|---|---|
| Izin kamera atau lokasi ditolak | Banner galat: "Revit perlu izin kamera dan lokasi untuk mengambil foto ruang." + langkah singkat membuka izin di browser yang terdeteksi + **Coba lagi**. Tombol *Ambil foto* tidak tampil. |
| Mencari lokasi | "Mencari lokasi…" di tempat status lokasi. *Ambil foto* tetap bisa ditekan; lokasi diambil ulang sesudah foto. |
| Lokasi tidak didapat (20 dtk) | "Lokasi belum didapat. Pindah dekat jendela atau ke luar ruang, lalu coba lagi." Foto tidak disimpan. |
| Di luar radius sekolah | Banner peringatan di pratinjau: "Foto ini diambil 1,4 km dari sekolah." + kolom keterangan wajib sebelum *Pakai foto ini*. |
| Mengunggah | Kotak sisi menampilkan progres per foto ("Mengunggah 62%"). Pengguna boleh lanjut ke sisi berikutnya. |
| Jaringan putus | Kotak sisi berlabel "Belum terunggah". Pita di atas halaman: "2 foto tersimpan di ponsel ini dan diunggah saat tersambung. Jangan hapus data browser." |
| Unggah ditolak server | Pesan dari BE + **Ambil ulang**. Tanpa "Coba lagi" bila penyebabnya jenis atau ukuran berkas. |

Sesudah *Pakai foto ini*, sisi berikutnya yang masih kosong langsung terbuka. Sesudah foto keenam, kembali ke USL-05 dengan toast "6 foto tersimpan".

### 6.9 USL-07 Periksa kembali & kirim

```
Periksa kembali usulan
SDN 2 Wonosari · tahun program 2027

Data tanah                                                              Ubah
  Bidang 1 · 5.000 m² · Sertifikat Hak Pakai · sertifikat-bidang-1.pdf
  Bidang 2 · 3.500 m² · Sertifikat Hak Milik · sertifikat-bidang-2.pdf

Rehabilitasi (3 menu)
  Rehabilitasi ruang kelas · Ruang Kelas 4 · Form PUPR · 6 foto         Ubah
  Rehabilitasi ruang kelas · Ruang Kelas 5 · Form PUPR · 6 foto         Ubah
  Rehabilitasi ruang perpustakaan · Perpustakaan · Form PUPR · 6 foto   Ubah

Pembangunan (2 menu)
  Pembangunan ruang UKS · lahan kosong, Bidang 1 · 36 m² · 1 foto       Ubah
  Pembangunan toilet · lahan kosong, Bidang 1 · 12 m² · 1 foto          Ubah

┌ Sesudah dikirim ────────────────────────────────────────────────────────┐
│ Usulan diperiksa Dinas Pendidikan Kab. Gunungkidul, lalu Direktorat SD. │
│ Isian tidak bisa diubah, kecuali bagian yang diminta diperbaiki.        │
└─────────────────────────────────────────────────────────────────────────┘

[ ] Saya, Sri Wahyuni, S.Pd., Kepala SDN 2 Wonosari, menyatakan data dan
    dokumen di atas benar dan menyetujui pengirimannya sebagai usulan
    revitalisasi tahun program 2027.

[ Kirim usulan ]     Kembali ke beranda
```

- Pola *Check answers*. Nama berkas adalah tautan pratinjau.
- **Belum lengkap:** halaman tetap bisa dibuka dari daftar tugas, berisi banner peringatan "Usulan belum bisa dikirim. Masih kurang:" dengan daftar tautan ke tiap butir, dan tombol kirim berupa `LockedAction` kode `SYARAT_BELUM`.
- **Pernyataan belum dicentang** saat tombol ditekan: galat di kotak centang "Centang pernyataan ini untuk mengirim usulan", fokus pindah ke kotak centang. Tombol tidak dinonaktifkan sebelumnya.
- Tidak memakai OTP (≈). Pengusulan bukan dokumen bernilai hukum seperti BA atau PKS; identitas kepala sekolah sudah dipastikan SSO Dapodik dengan 2FA. Nama di pernyataan berasal dari akun SSO dan tidak bisa diubah.
- **USL-07b Terkirim:** "Usulan terkirim pada 16 Feb 2027 pukul 09.12 WIB." + nomor usulan (`type/mono`) + apa yang terjadi berikutnya + **Pantau verval**. Tautan sekunder "Unduh tanda terima (PDF)" (≈).

### 6.10 USL-08 Pantau verval

```
Pantau verval                                            [cap: DIPERIKSA DINAS]
Usulan USL-2027-20312345 · dikirim 16 Feb 2027

  ● Dikirim sekolah              16 Feb 2027
  ◐ Dinas Pendidikan Kab. Gunungkidul    3 dari 5 menu diperiksa · hari ke-6
  ○ Direktorat SD                belum dimulai
  ○ Penetapan sasaran            belum dimulai

┌ Perlu perbaikan (1) ──────────────────────────────────────────────────────┐
│ Rehabilitasi ruang perpustakaan                                           │
│ Dinas, 21 Feb 2027: "Foto plafon buram, kerusakan tidak terlihat."        │
│ Perbaiki paling lambat 28 Feb 2027                    [ Perbaiki sekarang ]│
└───────────────────────────────────────────────────────────────────────────┘

Semua butir
│ Butir                              │ Dinas              │ Pusat           │
│ Data tanah · Bidang 1              │ Diterima 19 Feb    │ Menunggu        │
│ Data tanah · Bidang 2              │ Diterima 19 Feb    │ Menunggu        │
│ Rehabilitasi ruang kelas · Kelas 4 │ Diterima 20 Feb    │ Menunggu        │
│ Rehabilitasi ruang kelas · Kelas 5 │ Sedang diperiksa   │ Belum dimulai   │
│ Rehabilitasi ruang perpustakaan    │ Perlu perbaikan    │ Belum dimulai   │
│ Pembangunan ruang UKS              │ Sedang diperiksa   │ Belum dimulai   │
│ Pembangunan toilet                 │ Diterima 20 Feb    │ Menunggu        │
```

- Urutan isi: garis tahap (di mana usulan sekarang) → yang butuh tindakan → tabel lengkap. Bila tidak ada yang perlu diperbaiki, panel kedua tidak tampil.
- Garis tahap adalah `<ol>`; tiap langkah punya teks status, tidak hanya bulatan. Tanda ●◐○ di atas hanya ilustrasi; di UI memakai ikon dari set ikon.
- "Hari ke-6" menghitung hari sejak butir masuk ke pemeriksa. Tidak ada janji lama pemeriksaan kecuali direktorat menetapkan SLA (§9 butir 6).
- Sel tabel berisi cap status + tanggal. Baris bisa dibuka untuk melihat catatan pemeriksa dan riwayat (fondasi §8.8). Di ponsel, tabel menjadi daftar kartu satu kolom dengan dua baris status berlabel "Dinas" dan "Pusat".
- **Hasil akhir verval:** cap `LOLOS VERIFIKASI` atau `TIDAK LOLOS` + alasan. Lolos verifikasi belum berarti ditetapkan; kalimat di bawah cap menyebutnya: "Usulan Anda lolos pemeriksaan. Penetapan sasaran diumumkan sesudah finalisasi."
- **Hasil penetapan:** Disetujui / Cadangan / Ditolak sesuai SK Penetapan Sasaran [PRD §5]. Disetujui dan SK sah → beranda berganti ke S-01 tahap Persiapan (fondasi §6.1).

### 6.11 USL-09 Perbaikan butir

Halaman butir yang sama (USL-02, USL-04, atau USL-05) dengan dua perbedaan:

```
┌ Diminta diperbaiki oleh Dinas Pendidikan Kab. Gunungkidul · 21 Feb 2027 ──┐
│ "Foto plafon buram, kerusakan tidak terlihat."                            │
│ Bagian yang dibuka: Foto ruang · Plafon                                   │
│ Perbaiki paling lambat 28 Feb 2027                                        │
└───────────────────────────────────────────────────────────────────────────┘
```

1. Banner peringatan berisi catatan pemeriksa menempel di atas halaman.
2. Hanya bagian yang disebut pemeriksa yang bisa diubah; bagian lain baca saja dengan cap "Diterima". Tombol utama menjadi **Kirim perbaikan** dan langsung mengirim butir itu saja, tanpa pernyataan ulang (≈).

Versi lama berkas atau foto tetap tersimpan dan terlihat di Riwayat.

## 7. Aturan & teks khusus fitur

### 7.1 Syarat kelengkapan per butir

BE yang memutuskan lengkap atau belum. Tabel ini adalah daftar yang diharapkan desain.

| Butir | Syarat |
|---|---|
| Bidang tanah | Status tanah · luas lahan siap bangun · nomor sertifikat · atas nama · titik koordinat · berkas sertifikat |
| Pembangunan, lahan kosong | Status pembangunan · bidang tanah yang sudah lengkap · luas lahan untuk ruang ini · foto lahan kosong |
| Pembangunan, di atas bangunan (dua opsi) | Status pembangunan · bangunan dari Dapodik · foto bangunan dan dak |
| Rehabilitasi | Ruang dari Dapodik · Form PUPR · 6 foto dengan lokasi |
| Usulan siap dikirim | Semua bidang tanah yang **dipakai menu pembangunan** lengkap (≈ bidang yang tidak dipakai boleh kosong) · semua menu lengkap · pernyataan dicentang |

### 7.2 Validasi isian

| Kolom | Aturan | Pesan galat |
|---|---|---|
| Status tanah | wajib | Pilih status tanah |
| Luas lahan siap bangun | angka > 0, ≤ luas tanah | Luas lahan siap bangun tidak boleh lebih dari luas tanah ({luas} m²) |
| Nomor sertifikat, atas nama | wajib, maks. 100 karakter | Masukkan nomor sertifikat / Masukkan nama pemegang hak di sertifikat |
| Tanggal terbit | opsional, tidak di masa depan | Tanggal terbit tidak boleh sesudah hari ini |
| Berkas sertifikat | PDF, ≤ 5 MB | Berkas harus PDF dan maksimal 5 MB. Berkas Anda {jenis}, {ukuran}. |
| Status pembangunan | wajib | Pilih di mana ruang ini akan dibangun |
| Luas lahan untuk ruang | angka > 0; jumlah semua menu di satu bidang ≤ luas siap bangun | Luas yang dipakai menu di Bidang 1 ({jumlah} m²) melebihi lahan siap bangun ({luas} m²) |
| Foto lahan kosong | JPG, PNG, atau PDF, ≤ 10 MB | Berkas harus JPG, PNG, atau PDF dan maksimal 10 MB |
| Foto bangunan dan dak | JPG atau PNG, ≤ 5 MB | Berkas harus JPG atau PNG dan maksimal 5 MB |
| Ruang | wajib, belum dipakai menu lain | Pilih ruang dari daftar / Ruang ini sudah dipakai di {nama menu} |
| Form PUPR | PDF, ≤ 5 MB (≈ as-built belum membatasi ukuran) | Berkas harus PDF dan maksimal 5 MB |
| Foto ruang | dari kamera atau berkas JPG/PNG dengan data lokasi; ≤ 5 MB sesudah dikompres | Foto tidak memiliki lokasi. Aktifkan izin lokasi di browser, lalu ambil ulang foto. |
| Keterangan di luar radius | wajib bila di luar radius, 10–300 karakter | Jelaskan mengapa foto diambil jauh dari titik sekolah |

Jenis dan ukuran berkas dibaca dari konfigurasi; angka di atas adalah nilai as-built. Validasi kolom berjalan saat blur (bawaan `auro-input`); validasi berkas berjalan saat berkas dipilih, sebelum unggah dimulai.

### 7.3 Simpan, kunci, dan Dapodik

- **Simpan otomatis** tiap kolom berubah (jeda 1 detik) dan tiap berkas selesai diunggah. Penanda "Tersimpan otomatis 10.42 WIB" di kaki halaman diumumkan lewat `role="status"`. Gagal simpan → banner galat "Perubahan terakhir belum tersimpan" + **Coba lagi**, isian tetap di layar.
- **Sesudah dikirim** semua butir baca saja. Kode kunci baru untuk `LockedAction` (*usulan*, fondasi §8.4):

  | Kode kunci | Kalimat |
  |---|---|
  | `USULAN_TERKIRIM` | Usulan sudah dikirim pada {tanggal}. Isian bisa diubah bila pemeriksa meminta perbaikan. |
  | `MASA_USUL_TUTUP` | Masa pengusulan {tahun} ditutup pada {tanggal}. |
  | `TENGGAT_PERBAIKAN_LEWAT` | Batas perbaikan {tanggal} sudah lewat. Hubungi {nama dinas}. |

- **Tarik ulang dari Dapodik** hanya memperbarui data yang berasal dari Dapodik (luas tanah, bangunan, ruang). Isian sekolah tidak ditimpa. Bila ruang atau bangunan yang sudah dipilih hilang dari Dapodik, menu terkait kembali berstatus belum lengkap dengan pesan "Ruang yang Anda pilih tidak lagi ada di Dapodik. Pilih ruang lain." Sesudah usulan dikirim, tombol ini tidak tersedia.
- **Kepala sekolah berganti** di tengah pengusulan: draf tetap milik sekolah, bukan milik akun. Nama di pernyataan USL-07 selalu nama akun yang sedang masuk.

### 7.4 Status dan cap

Status butir memakai teks baku fondasi §8.1, ditambah dua teks *usulan* untuk isian yang belum dikirim.

| Keadaan | Teks status | Token cap | Ikon |
|---|---|---|---|
| Belum ada isian | Belum dimulai | `status/neutral` | lingkar-kosong |
| Sebagian terisi | Sedang diisi · n dari m syarat *(usulan)* | `status/neutral` | pensil |
| Semua syarat terpenuhi, belum dikirim | Lengkap *(usulan)* | `status/info` | cek |
| Tidak bisa diisi karena syarat lain | Belum bisa dimulai | `status/neutral` | gembok |
| Di pemeriksa | Sedang diperiksa | `status/info` | jam |
| Dikembalikan | Perlu perbaikan | `status/warning` | dokumen-ubah |
| Diterima pemeriksa | Diterima | `status/success` | cek-lingkar |

"Lengkap" sengaja memakai `status/info`, bukan hijau. Hijau disimpan untuk hasil pemeriksaan, supaya kepala sekolah tidak mengira butir yang lengkap sudah disetujui.

Cap usulan (di beranda dan USL-08):

| Status usulan (enum BE, ≈) | Cap | Token |
|---|---|---|
| `draf` | Belum dikirim | `status/neutral` |
| `diperiksa_dinas` | Diperiksa dinas | `status/info` |
| `diperiksa_pusat` | Diperiksa pusat | `status/info` |
| `perlu_perbaikan` | Perlu perbaikan | `status/warning` |
| `lolos_verifikasi` | Lolos verifikasi | `status/success` |
| `tidak_lolos` | Tidak lolos | `status/danger` |
| hasil SK: Disetujui / Cadangan / Ditolak | sama dengan namanya | `status/success` / `status/neutral` / `status/danger` |

### 7.5 Notifikasi ke kepala sekolah

| Pemicu | Saluran | Teks |
|---|---|---|
| Usulan terkirim | dalam aplikasi, email (≈) | Usulan SDN 2 Wonosari sudah terkirim. Pantau pemeriksaannya di Revit. |
| Diminta perbaikan | dalam aplikasi, email (≈) | Dinas meminta perbaikan pada "Rehabilitasi ruang perpustakaan". Perbaiki paling lambat 28 Feb 2027. |
| 7 hari dan 1 hari sebelum tenggat, usulan belum dikirim | dalam aplikasi, email (≈) | Usulan Anda belum dikirim. Batas kirim 28 Feb 2027. |
| Lolos / tidak lolos verifikasi | dalam aplikasi, email (≈) | Usulan Anda lolos pemeriksaan dinas dan direktorat. / Usulan Anda tidak lolos pemeriksaan. Lihat alasannya di Revit. |

### 7.6 Nada teks

Mengikuti fondasi §11. Khusus fitur ini: pakai "usulan", "menu", "bidang tanah", "ruang", "foto"; hindari "data dukung", "trx", "verval" di kalimat (kata "verval" hanya di nama menu *Pantau verval* karena itu istilah yang dipakai dinas dan sekolah). Tidak ada kalimat yang menjanjikan sekolah akan menerima bantuan.

## 8. Design system yang dipakai

Nilai di bawah sama dengan `00-fondasi.md` §9 (v0.2). **Bila ada perbedaan, fondasi yang berlaku.** Dasarnya Auro Design System tema Alaska; token Revit menunjuk ke token `--ds-*`.

### 8.1 Warna

| Token Revit | Nilai | Dipakai di fitur ini |
|---|---|---|
| `bg/page`, `bg/surface` | `#ffffff` | Latar halaman, kartu tahap, panel bidang tanah, input |
| `bg/subtle` | `#f7f7f7` | Kepala tabel USL-08, kotak foto kosong, isian baca saja dari Dapodik |
| `bg/hover` | `#f2f2f2` | Hover baris menu |
| `text/primary` | `#2a2a2a` | Judul, label, isian, teks cap, isi banner |
| `text/secondary` | `#676767` | Teks bantuan, "dari Dapodik", waktu simpan, alasan terkunci |
| `text/link` / hover | `#2875b5` / `#01426a` | Ubah, Lengkapi data tanah →, nama berkas |
| `action/primary` / hover | `#01426a` / `#00274a` | Lanjutkan, Simpan, Kirim usulan, Ambil foto, Pakai foto ini |
| `action/danger` / hover | `#e31f26` / `#b1161c` | Hapus berkas, Hapus foto (di dalam dialog konfirmasi) |
| `border/subtle` | `#dddddd` | Tepi kartu, pemisah baris |
| `border/strong` | `#585e67` | Tepi input, radio, kotak foto kosong (garis putus) |
| `focus/ring` | `#01426a`, 3 px, jarak putih 2 px | Semua elemen yang bisa difokus |
| `status/neutral` | latar `#f7f7f7`, garis `#585e67` | Cap Belum dimulai, Sedang diisi, Belum dikirim, Cadangan |
| `status/info` | latar `#ebf3f9`, garis `#01426a` | Cap Lengkap, Sedang diperiksa; pita tenggat |
| `status/warning` | latar `#fff0b2`, garis `#585e67` | Cap Perlu perbaikan; pita tenggat 7 hari terakhir; banner catatan pemeriksa; foto di luar radius |
| `status/success` | latar `#d6eac7`, garis `#447a1f` | Cap Diterima, Lolos verifikasi, Disetujui |
| `status/danger` | latar `#fbc6c6`, garis `#e31f26` | Cap Tidak lolos, Ditolak; banner galat |

Rasio kontras pasangan yang dipakai (rumus WCAG, dihitung 7 Des 2026):

| Pasangan | Rasio | Syarat | Hasil |
|---|---|---|---|
| `text/primary` di putih / `bg/subtle` | 14.35 / 13.40 | 4.5 | Lolos |
| `text/secondary` di putih / `bg/subtle` | 5.66 / 5.28 | 4.5 | Lolos |
| Putih di `action/primary` | 10.56 | 4.5 | Lolos |
| `text/link` di putih / `bg/subtle` | 4.88 / 4.56 | 4.5 | Lolos, tipis |
| Tautan di pita info: `action/primary` di `#ebf3f9` | 9.41 | 4.5 | Lolos (`text/link` di sini 4.35, tidak dipakai) |
| Teks cap `#2a2a2a` di latar netral / info / peringatan / sukses / galat | 13.40 / 12.80 / 12.55 / 11.25 / 9.57 | 4.5 | Lolos |
| Garis cap netral `#585e67` di `#f7f7f7` | 6.10 | 3.0 | Lolos |
| Garis cap peringatan `#585e67` di `#fff0b2` | 5.72 | 3.0 | Lolos |
| Garis cap sukses `#447a1f` di `#d6eac7` | 4.06 | 3.0 | Lolos |
| Garis cap galat `#e31f26` di `#fbc6c6` | 3.12 | 3.0 | Lolos, tipis |
| Garis putus kotak foto `#585e67` di `#f7f7f7` | 6.10 | 3.0 | Lolos |
| Pesan galat `#e31f26` di putih | 4.68 | 4.5 | Lolos, tipis |
| Garis kartu `border/subtle` di putih | 1.36 | tidak ada | Hanya pemisah; arti selalu dibawa teks |

Kuning `#fac200` tidak dipakai sebagai teks, ikon, atau garis (1.64 di putih). Pesan galat berwarna hanya di latar putih; di dalam kotak foto (`bg/subtle`) pesan galat memakai `text/primary` dengan ikon galat.

### 8.2 Tipografi

Plus Jakarta Sans; IBM Plex Mono untuk nomor.

| Elemen | Token | Ukuran / tinggi baris | Bobot |
|---|---|---|---|
| Judul halaman ("Data tanah", nama menu, "Periksa kembali usulan") | `type/h1` | 24 / 31 | 300 |
| "Tahap Pengusulan", nama bidang tanah, judul bagian | `type/h2` | 20 / 26 | 300 |
| Nomor dan judul langkah di USL-05, label kolom, nama butir di daftar, teks tombol | `type/h3` | 16 / 24 | 700 |
| Isian, isi banner, pernyataan | `type/body` | 16 / 26 | 450 |
| Teks bantuan, "dari Dapodik", waktu simpan, nama sisi foto, isi tabel USL-08 | `type/body-sm` | 14 / 20 | 450 |
| Teks cap | `type/caption` | 12 / 16 | 450, kapital, 0.05em |
| NPSN, nomor usulan, nomor sertifikat, koordinat, kode rujukan | `type/mono` | 14 / 20 | 500 |

Luas dan jarak memakai angka tabular dan satuan dengan spasi (`3.500 m²`, `1,2 km`).

### 8.3 Spasi & tata letak

- **Ponsel (360–767 px), prioritas.** Satu kolom, margin 16 px. Tombol utama lebar penuh dan menempel di bawah layar pada USL-04, USL-05, USL-06, USL-07 (di atas navigasi bawah; `scroll-padding-bottom` supaya tidak menutupi elemen terfokus). Kotak foto 3 × 2, tiap kotak minimal 96 × 96 px.
- **Tablet (768–1023 px).** Satu kolom selebar 8 kolom grid.
- **Desktop (≥ 1024 px).** Sidebar + konten. Formulir selebar maks. 720 px, rata kiri. Kotak foto 6 × 1. USL-08 memakai lebar konten penuh untuk tabel.
- Jarak: label → input 8 px; antar kolom 24 px; antar bagian bernomor 32 px dengan garis `border/subtle`; antar panel bidang tanah 16 px.
- Target sentuh ≥ 44 × 44 px. Baris menu di USL-03 seluruhnya bisa ditekan (satu tautan per baris), tinggi minimal 64 px.

### 8.4 Radius, border, elevasi

| Elemen | Radius | Border | Bayangan |
|---|---|---|---|
| Kartu tahap, panel bidang tanah, daftar menu | `radius/md` 4 px | 1 px `border/subtle` | tidak ada |
| Cap status | `radius/sm` 2 px | 1.5 px warna garis status | tidak ada |
| Kotak foto kosong | `radius/md` 4 px | 1.5 px putus-putus `border/strong` | tidak ada |
| Kotak foto terisi | `radius/md` 4 px | 1 px `border/subtle` | tidak ada |
| Pita dan banner | 4 px | garis kiri 4 px warna status | tidak ada |
| Pilihan status pembangunan (kelompok radio) | 4 px luar | 1 px `border/subtle`; opsi terpilih garis kiri 4 px `action/primary` | tidak ada |
| Input, tombol, dialog | bawaan Auro | bawaan Auro | dialog: `elevation/modal` |

### 8.5 Spesifikasi elemen per state

**Baris tugas dan baris menu** (USL-01, USL-03)

| State | Tampilan |
|---|---|
| Default | Latar `bg/surface`, nama `type/h3`, keterangan `type/body-sm` `text/secondary`, cap di kanan, panah di ujung |
| Hover | Latar `bg/hover`; tautan di dalamnya memakai `action/primary` bergaris bawah |
| Fokus | `focus/ring` mengelilingi seluruh baris |
| Terkunci | Ikon gembok, nama tetap `text/primary`, alasan `text/secondary`, baris bisa dibuka untuk membaca syarat (`aria-expanded`) |
| Memuat | `auro-skeleton` berbentuk baris yang sama |

**Kotak foto** (`PhotoSlot`)

| State | Tampilan |
|---|---|
| Kosong | Latar `bg/subtle`, garis putus `border/strong`, ikon kamera 24 px, nama sisi + "Ambil" |
| Fokus | `focus/ring` |
| Mengunggah | Pratinjau foto diredupkan, teks "Mengunggah 62%" di `bg/surface`, `aria-live="polite"` tiap 25% |
| Belum terunggah (offline) | Pratinjau + cap `status/warning` "Belum terunggah" |
| Terisi | Pratinjau, nama sisi, jam ambil |
| Galat | Garis 2 px `#e31f26`, ikon galat, pesan `text/primary` di bawah kotak, tombol Ambil ulang |
| Terkunci (sudah dikirim) | Pratinjau, tanpa aksi ubah; ketuk tetap membuka pratinjau besar |

Tiap kotak adalah `<button>` dengan nama aksesibel lengkap, mis. "Plafon, belum ada foto, ambil foto" atau "Depan, foto diambil 10.31, lihat".

**Unggah berkas** (`FileUpload` fondasi)

| State | Tampilan |
|---|---|
| Kosong | Keterangan jenis dan ukuran di atas tombol sekunder **Pilih berkas** |
| Mengunggah | Nama berkas + progres + **Batalkan** |
| Terunggah | Nama berkas (tautan pratinjau) · ukuran · **Ganti** · **Hapus** |
| Gagal, bisa diulang (jaringan, server) | Nama berkas + pesan galat + **Coba lagi** |
| Gagal, tidak bisa diulang (jenis, ukuran) | Pesan galat + **Ganti berkas**; tanpa "Coba lagi" |
| Baca saja | Nama berkas (tautan) · ukuran |

**Pilihan status pembangunan:** `auro-radio` di dalam kelompok bergaris. Opsi terpilih ditandai tiga hal: titik radio, garis kiri 4 px, dan label 700.

**Tombol:** utama `auro-button` primary, tinggi 48 px; saat mengirim label menjadi "Mengirim usulan…" + `auro-loader`, lebar tetap, `aria-busy="true"`. Sekunder: Pilih berkas, Tarik ulang dari Dapodik, Ambil ulang. Hapus berkas dan foto membuka `auro-dialog` konfirmasi dengan tombol danger.

**Garis tahap verval** (`ReviewTrack`): `<ol>` vertikal. Langkah selesai: ikon cek-lingkar `status-success` + teks. Langkah berjalan: ikon jam `action/primary` + teks 700 + `aria-current="step"`. Langkah belum: ikon lingkar-kosong `border/strong` + teks `text/secondary`. Garis penghubung 2 px `border/subtle`.

### 8.6 Ikon

`auro-icon` dengan `@alaskaairux/icons`, 16/20/24 px (fondasi §9.7). Dipakai: kamera, unggah, dokumen, peta-penanda, gembok, pensil, cek, cek-lingkar, jam, lingkar-kosong, lingkar-silang, segitiga-peringatan, lingkar-info, panah-kanan, dokumen-ubah, tarik-ulang. Ketersediaan tiap ikon dicek saat mockup (≈); yang tidak ada digambar dengan ketebalan garis yang sama. Tanpa emoji.

### 8.7 Gerak

`motion/fast` untuk hover dan tekan; `motion/base` untuk membuka panel bidang tanah dan bagian bersyarat di USL-04. Pergantian bagian bersyarat tidak menggeser fokus. Progres unggah tetap bergerak walau `prefers-reduced-motion` aktif; yang lain berdurasi 0.

### 8.8 Yang sengaja tidak dipakai

Kartu statistik di beranda ("5 menu", "2 lengkap" sebagai angka besar), diagram lingkaran persen kelengkapan, tabel berkolom ikon centang tanpa teks, area seret-lepas sebagai satu-satunya cara unggah, dan ilustrasi pada halaman tidak masuk longlist.

### 8.9 Komponen

Dari fondasi §9.6: TaskList, StatusStamp, LockedAction, FileUpload, PhotoCapture, Banner (`auro-alert` ≈), Button, TextField (`auro-input`), Combobox (`auro-combobox`), Radio dan Checkbox, Datepicker, Accordion (`auro-accordion`), Modal (`auro-dialog`), Toast, Skeleton, DataTable (`auro-table`), Timeline. Dari fitur 01: `CheckAnswers`.

Usulan untuk dipindah ke fondasi bila disetujui:

| Usulan | Isi | Catatan |
|---|---|---|
| `PhotoSlot` / `PhotoSlotGroup` | Kotak foto bernama dengan state §8.5; kelompok n kotak | Membungkus PhotoCapture. Bisa dipakai lagi di laporan berkala (S-09). |
| `ReviewTrack` | Garis tahap pemeriksaan berurutan | Dipakai juga untuk adendum dan LPJ. |
| `DapodikField` | Nilai baca saja + keterangan "dari Dapodik" + tanggal tarik | Menyeragamkan cara menandai data yang tidak bisa diubah di Revit. |
| `MapPointPicker` | Peta satu penanda + kolom lintang/bujur + "Pakai lokasi saya" | Pustaka peta belum dipilih (≈). |
| Teks status "Sedang diisi" dan "Lengkap" | Tambahan untuk §8.1 fondasi | Untuk isian yang punya langkah kirim terpisah. |
| Kode kunci `USULAN_TERKIRIM`, `MASA_USUL_TUTUP`, `TENGGAT_PERBAIKAN_LEWAT` | Tambahan untuk §8.4 fondasi | — |
| Tahap "Pengusulan" di kartu tahap | Tahap sebelum Persiapan | Fondasi §8.6 belum punya cap untuk fase A. |
| Layar `USL-00` – `USL-09` | Tambahan untuk screen inventory §7 fondasi | — |

## 9. Pertanyaan terbuka

1. **Siapa yang menetapkan menu?** Desain ini menganggap menu ditetapkan dinas saat menyusun longlist dan sekolah hanya melengkapi. Di kode ada `TambahMenuDialog` yang memungkinkan penambahan menu. Apakah sekolah boleh menambah atau menolak menu?
2. **Status tanah di luar empat pilihan.** Tanah wakaf, hibah, atau girik yang belum bersertifikat sering terjadi. Ditolak, atau ada pilihan "belum bersertifikat" dengan dokumen pengganti (akta hibah, surat keterangan desa)?
3. **Enam sisi foto:** apakah nama sisinya Depan, Belakang, Kiri, Kanan, Plafon, Lantai? Apakah boleh lebih dari enam?
4. **Tingkat dan persen kerusakan per komponen:** masih perlu diketik sekolah, atau cukup dari Form PUPR? (§3 butir 10)
5. **Form PUPR per bangunan atau per ruang?** Dan apakah Revit menyediakan formulir kosong untuk diunduh?
6. **Tenggat dan SLA:** apakah ada batas kirim per tahun program, batas perbaikan, dan lama pemeriksaan yang boleh ditampilkan ke sekolah?
7. **Radius lokasi** untuk titik tanah dan foto: berapa meter, dan di luar radius ditolak atau hanya diberi keterangan? (sama dengan fondasi §16 butir 4)
8. **Sekolah di luar longlist:** benar-benar tidak punya akses, atau boleh mengajukan diri? Pemberitaan 2026 menyebut sekolah bisa mengajukan langsung lewat aplikasi; bila itu berlaku, USL-00 perlu jalur "Ajukan sekolah saya".
9. **Kode galat fitur 01.** AUTH-04 punya `SSO_SEKOLAH_TIDAK_TERDAFTAR`. Usulan: kode itu dipakai bila sekolah tidak ada di data Revit sama sekali, dan kode baru `SEKOLAH_TIDAK_MASUK_LONGLIST` untuk USL-00. Perlu disepakati dengan BE.
10. **Unggah offline untuk foto pengusulan:** fondasi §13 baru menyebut offline untuk laporan berkala. Apakah antrean lokal yang sama boleh dipakai di sini?
11. **Kirim perbaikan** perlu pernyataan ulang atau tidak?
12. **Kepala lembaga PAUD/Kesetaraan:** label "sekolah" menjadi "lembaga" (fondasi §16 butir 6); apakah daftar ruang dan bangunan mereka tersedia di Dapodik dengan bentuk yang sama?

## 10. Tugas uji pengguna

Prototipe klik, diuji di ponsel Android. 5 kepala sekolah per putaran dari minimal dua jenjang; tugas 4 dilakukan di ruang kelas sungguhan.

| # | Tugas | Yang diamati | Metrik |
|---|---|---|---|
| 1 | "Sekolah Anda mendapat surat dari dinas untuk melengkapi usulan di Revit. Cari tahu apa saja yang harus Anda isi." | Memahami beranda dan urutan tanah → menu | Berhasil menyebut tiga langkah; waktu; SEQ 1–7 |
| 2 | "Lengkapi data tanah bidang kedua dengan sertifikat ini." (berkas disediakan, satu kali dengan berkas 8 MB) | Status tanah, unggah, pesan ukuran berkas | Berhasil; jumlah galat; memahami pesan |
| 3 | "Ruang UKS akan dibangun di lahan kosong sebelah kantor. Isi menunya." | Memilih status pembangunan dan bidang tanah; reaksi terhadap bidang terkunci | Berhasil tanpa bantuan; salah pilih opsi |
| 4 | "Ambil foto ruang perpustakaan untuk usulan rehabilitasi." | Enam sisi, izin lokasi, ambil ulang | Jumlah foto ditolak; waktu per foto; sisi yang terlewat |
| 5 | "Kirim usulan Anda." lalu "Apakah dinas sudah bisa melihat usulan Anda?" (ditanyakan sebelum dan sesudah kirim) | Beda tersimpan dan dikirim | Jawaban benar di kedua titik |
| 6 | "Dinas mengembalikan satu bagian. Cari tahu bagian mana dan perbaiki." | USL-08 dan USL-09 | Menemukan catatan pemeriksa; waktu |

Tambahan satu sesi singkat untuk USL-00 dengan 3 kepala sekolah: "Apa arti halaman ini, dan apa yang akan Anda lakukan?"

Temuan dicatat dengan keparahan Kritis/Mayor/Minor/Kosmetik dan ID layar. Etika dan persetujuan mengikuti fondasi §14.

## 11. Checklist

| Item | Status |
|---|---|
| Sepuluh butir permintaan terpetakan ke layar (§1, §5) | ✔ |
| Flow punya jalur gagal: tidak masuk longlist, pemeriksaan gagal, izin ditolak, lokasi gagal, di luar radius, offline, unggah gagal, tenggat lewat (§4) | ✔ |
| Semua layar punya state memuat, kosong, galat, sukses, terkunci (§5) | ✔ |
| Satu tombol utama per layar | ✔ |
| Aturan as-built dipertahankan (4 status tanah, 3 jenis pembangunan, ruang Dapodik, Form PUPR PDF, foto ber-GPS, batas ukuran) | ✔, kecuali isian kerusakan per komponen yang diusulkan dicabut (§9 butir 4) |
| Kontras dihitung; pasangan tipis dan gagal punya aturan pakai (§8.1) | ✔ |
| Token dan komponen dari fondasi; yang baru ditandai usulan (§8.9) | ✔ |
| Status tidak hanya lewat warna; "Lengkap" dibedakan dari "Diterima" | ✔ |
| Target sentuh ≥ 44 px; unggah dan titik peta punya padanan tanpa seret | ✔ |
| Tanpa gradien, kartu statistik hias, emoji ikon, copy promosi, lorem ipsum; data contoh fiktif | ✔ |
| Referensi diverifikasi dengan tanggal (§2) | ✔ sebagian: juknis 2027 dan ambang kerusakan belum terverifikasi |
| Kontrak komponen Auro (`auro-accordion`, `auro-combobox`, `auro-radio`, `auro-dialog`) dibaca di dokumentasinya | Belum |
| Fondasi diperbarui dengan usulan §8.9 | Belum: menunggu persetujuan |
| Mockup high-fi dan prototipe | Belum: langkah berikutnya |
