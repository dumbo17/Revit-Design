# Fitur 02: Pengusulan oleh Sekolah (longlist, kelengkapan dokumen, kirim, pantau verval)

> **Status:** draf desain v0.3 (2026-12-07; disusun di atas alur yang berjalan di `revit-fe-react`, ditambah tiga keputusan di §2.3) · **Fondasi:** `00-fondasi.md` v0.2 · **Rujukan PRD:** §8.1 fase A (A1 submit sekolah, A2 data dukung, A3 verifikasi + revisi), §9 baris Sekolah, §6, §15 Lapangan · **Dasar:** `revit-fe-react` commit `96cf4a7`, peran `sekolahpilih`
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi; **[ada]** = sudah berjalan di `revit-fe-react`; **[ubah]** = ada, tampilannya diubah; **[baru]** = belum ada. ID layar memakai prefiks `USL-`.

## 1. Ruang lingkup & peran

Fitur ini mencakup apa yang dikerjakan **kepala sekolah** sejak berhasil masuk sampai usulannya selesai diperiksa. Dasarnya adalah halaman peran `sekolahpilih` yang sudah berjalan; desain ini mempertahankan aturan dan urutannya, lalu menyusun ulang tampilannya dengan pola fondasi.

| Bagian | Isi | Butir permintaan |
|---|---|---|
| Pemeriksaan longlist | Sesudah SSO Dapodik, sekolah yang masuk longlist masuk ke beranda; yang tidak masuk **ditolak saat masuk** dan melihat halaman "tidak masuk longlist" | 1–4 |
| Beranda pengusulan | Kartu tahap, daftar tugas, permintaan revisi, capaian verifikasi | 4 |
| Data tanah | Status tanah, data dan berkas sertifikat, koordinat, foto lahan | 5, 6 |
| Menu pembangunan | Jenis (status) pembangunan, tanah, bangunan Dapodik | 5, 7 |
| Menu rehabilitasi | Ruang dari Dapodik, Form Evaluasi Tingkat Kerusakan (Form PUPR), foto 6 sisi ruang | 5, 8 |
| Kirim usulan | Ringkasan, pernyataan persetujuan, kirim | 9 |
| Pantau verval | Kemajuan per menu di dinas dan pusat, lalu persetujuan; revisi bila diminta | 10 |

| Peran | Yang dilakukan di fitur ini |
|---|---|
| Sekolah masuk longlist (`sekolahpilih`, PeranId `93001901`, "Revit Sekolah Pilihan") | Semua layar `USL-01` sampai `USL-10`. |
| Sekolah di luar longlist (`sekolah`, PeranId `93001900`) | Tidak mendapat sesi. Hanya melihat `USL-00`. |
| Dinas pendidikan, Direktorat Teknis | Menyusun usulan dan memverifikasi. Layarnya di luar file ini; yang dirancang di sini hasilnya di sisi sekolah. |

Di luar cakupan: layar masuk dan galat SSO (fitur 01), pengusulan oleh dinas, layar verval dinas dan pusat, pemeringkatan, SK Penetapan Sasaran, dan semua fase B–F.

**Catatan penomoran.** README semula merencanakan nomor 02 untuk "Persiapan & tolak bantuan". Pengusulan (fase A) terjadi lebih dulu, jadi rencana lain bergeser satu nomor.

**Catatan terhadap fondasi.** Fondasi v0.2 menyebut cakupannya fase B–F dan menu fase A sebagai "menu lama". File ini merancang ulang sisi sekolah dari fase A supaya kepala sekolah tidak berpindah gaya layar saat sekolahnya ditetapkan. Tambahan untuk fondasi dicatat di §8.9.

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-07. Referensi umum ada di `00-fondasi.md` §3.

### 2.1 Sumber

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| `revit-fe-react`, commit `96cf4a7` | dibaca 7 Des 2026 | **Dasar alur.** Berkas yang dibaca: `SSOCallback.tsx`, `AuthContext.tsx`, `utils/roleRouting.ts`, `utils/informasiFlagSekolah.ts`, `hooks/use-tahap-match.ts`, `services/sekolahApi.ts`, `services/ssoApi.ts`, dan `pages/sekolahpilih/{Dashboard,Dokumen,DokumenPembangunan,DokumenRehab}.tsx`. Rinciannya di §2.2. |
| [Siaran pers Kemendikdasmen: Revitalisasi sekolah 2026](https://www.kemendikdasmen.go.id/siaran-pers/14786-revitalisasi-sekolah-2026-prioritaskan-yang-rusak-berat-3t-dan-terdampak-bencana) dan [pemberitaan pengajuan lewat aplikasi](https://www.detik.com/edu/sekolah/d-8220960/mulai-2026-sekolah-bisa-langsung-ajukan-revitalisasi-lewat-link-ini) | 2025–2026 | Dokumen yang diminta dari sekolah: status dan luas lahan siap bangun, foto kerusakan ber-geotag dari enam sisi, formulir kerusakan bangunan sesuai ketentuan Kementerian PUPR. Cocok dengan isi halaman yang berjalan. Juknis tahun program 2027 belum ditemukan. |
| [GOV.UK Design System: File upload](https://design-system.service.gov.uk/components/file-upload) | diperbarui Mar 2025 | Sebut jenis dan ukuran berkas sebelum pengguna memilih. |
| [DWP Design System: File upload](https://design-system.dwp.gov.uk/contribute/file-upload) | dibaca 7 Des 2026 | Temuan riset: pengguna mengira berkas yang tampil di daftar sudah **terkirim**. Karena itu "tersimpan" dan "dikirim" dibedakan tegas (§3 butir 4). |
| [Queensland Health Design System: File upload](https://www.design-system.health.qld.gov.au/components/file-upload/tabs/overview) | dibaca 7 Des 2026 | Galat yang tidak sembuh dengan mengulang (jenis salah, terlalu besar) tidak diberi "Coba lagi", hanya "Ganti berkas". |
| GOV.UK *Task list* dan *Check answers* | GOV.UK Frontend v5+ | Sudah dipakai fondasi §8.1 dan fitur 01. Dipakai di USL-01 dan USL-07. |

`revit-be` tidak dibaca. Semua aturan di bawah diturunkan dari apa yang dikirim dan diterima FE.

### 2.2 Alur yang berjalan sekarang

```mermaid
flowchart TD
  L[/login: Masuk dengan SSO/] --> S[sso.datadik…/app/APP_ID]
  S --> C[/sso?code=… → GET /api/sso/]
  C -->|gagal, tanpa kode, atau lebih dari 15 dtk| LF[toast galat → kembali ke /login]
  C --> T[Simpan token + config 'tahap']
  T --> R{PeranId}
  R -->|93001901| B[/sekolahpilih/beranda/]
  R -->|93001900| BS[/sekolah/beranda: tampilan baca saja/]
  B --> D[/sekolahpilih/dokumen: ringkasan + tanah + daftar menu/]
  D --> DP[/dokumen/pembangunan/:id/]
  D --> DR[/dokumen/rehab/:id/]
  D --> SB[Tombol Submit → dialog pernyataan → POST /api/sekolah/submit]
  SB --> K[Data terkunci, menunggu verifikasi]
  K -->|GET /api/sekolah/revisi berisi| RV[Kartu Permintaan Revisi → baris biru → Simpan Revisi → terkunci permanen]
```

Aturan yang ditemukan di kode dan dipakai sebagai dasar:

| Hal | Yang berjalan | Asal di kode |
|---|---|---|
| Penentu longlist | `PeranId` dari `GET /api/sso`: `93001901` = sekolah pilihan, `93001900` = sekolah biasa. SSO selalu berakhir di antarmuka sekolah. | `roleRouting.ts` |
| Status sekolah | `flagSekolah`: `BelumTerpilih`, `SudahTerpilih`, `SudahPengurutan`, `SudahApproved`; nilai lain berarti "tidak masuk dalam program revitalisasi sekolah tahun ini". Isian hanya bisa diubah saat `SudahTerpilih`, atau saat ada revisi. | `informasiFlagSekolah.ts`, `Dokumen.tsx` |
| Tahap usulan | Config `tahap` disimpan saat masuk dan dibandingkan dengan `SekolahData.tahap`. Bila berbeda: "Data Terkunci, Sekolah sudah pernah masuk dalam usulan sebelumnya", dan tombol Submit tidak tampil. | `use-tahap-match.ts`, `Dashboard.tsx` |
| Sudah dikirim | Dianggap terkirim bila tahap cocok, `urutan > 0`, dan tidak ada revisi. | `Dokumen.tsx` |
| Data tanah | Daftar dari Dapodik. Yang diisi sekolah: status tanah (Milik, Hak Guna Pakai, Sewa, Hibah, Bukan Milik), luas lahan siap bangun, koordinat lewat peta, nomor sertifikat, atas nama, tanggal terbit, sertifikat PDF ≤ 5 MB, dan **foto lahan** maks. 6 (JPG/PNG ≤ 5 MB). BE mengembalikan `jarakKeSekolah` dan `validJarak`. | `Dokumen.tsx`, `TanahData` |
| Menu | Daftar dari `GET /api/sekolah/perencanaan`, dikelompokkan per rincian. Tiap menu punya `jenis` (Pembangunan/Rehabilitasi), `hasUpload`, `hasError`, `hasVervalDinas`, `hasVervalPusat`, `status` (`Siap`, `Proses`, `Belum`, `Tolak`), `canRevisi`. Sekolah tidak menambah menu. | `PerencanaanData` |
| Pembangunan | Jenis pembangunan 1/2/3 (lahan kosong; bangunan berlantai dengan dak; bangunan berlantai tanpa dak) → pilih data tanah yang **sudah bersertifikat** → bangunan Dapodik untuk jenis 2 dan 3 → Simpan dengan konfirmasi. | `DokumenPembangunan.tsx` |
| Rehabilitasi | Pilih ruang dari Dapodik (bangunan terisi otomatis) → unggah Form Evaluasi Tingkat Kerusakan (PDF) → "Foto/Dokumentasi 6 Sisi Ruang": JPG/PNG ≤ 5 MB, **wajib punya koordinat GPS di EXIF**, minimal 1, kurang dari 6 diberi peringatan → Simpan dengan konfirmasi. Di ponsel ada tombol Kamera yang menanam GPS ke foto. | `DokumenRehab.tsx` |
| Kunci dan revisi | Tiap menu punya `hasLocked` dan `canRevisi`. Revisi punya alasan dan tenggat (`alasanRevisi`, `deadlineRevisi`). Menyimpan revisi mengunci menu itu **permanen**. | `RevisiData`, banner "Mode Revisi" |
| Kirim | Tombol Submit di kaki halaman Dokumen, hanya bila tahap cocok dan tidak ada revisi. Dialog berisi pernyataan, jumlah menu pembangunan dan rehabilitasi, dan kotak "Saya setuju dengan pernyataan di atas". | `Dokumen.tsx` |
| Validasi | `GET /api/sekolah/validation/errors` mengembalikan daftar kalimat galat per jenis (`errorPembangunan`, `errorRehab`), ditampilkan di beranda sebagai "Informasi Validasi". | `Dashboard.tsx` |

Yang ditemukan dan **bukan** bagian desain, tetapi perlu diketahui tim FE (dicatat sebagai pekerjaan terpisah, tidak diubah di sini):

- Beranda membaca status "sudah dikirim" dari `localStorage` (`sekolahpilih_dokumen_submitted`), sedangkan halaman Dokumen menghitungnya dari data server. Keduanya bisa tidak sama.
- "Batalkan submit" hanya mengubah keadaan di layar; tidak memanggil server.
- "Update Data dari Dapodik" dinonaktifkan, dan versinya yang aktif hanya menjalankan animasi 30 detik.
- Unggah berkas memakai `fetch` langsung sehingga tidak ikut mekanisme perpanjangan token (sudah dicatat di `CLAUDE.md` repo itu).

### 2.3 Keputusan pemilik produk (7 Des 2026)

Tiga hal diputuskan sesudah alur di atas dibaca. Ketiganya mengubah perilaku yang berjalan, jadi ditandai [ubah] di bagian berikutnya.

| # | Keputusan | Akibat pada desain | Akibat pada kode |
|---|---|---|---|
| K1 | Longlist **sama dengan** peran `sekolahpilih`. Kali ini sekolah **tidak melalui perangkingan oleh dinas**. | Langkah "Pemeringkatan" tidak ada di beranda maupun pantau verval. Alurnya: dikirim → verifikasi dinas → verifikasi pusat → persetujuan Direktorat Teknis. | `flagSekolah = SudahPengurutan` tidak lagi ditampilkan sebagai tahap sendiri. Bila BE masih mengirimnya, FE memperlakukannya sebagai "terkirim" (kode sekarang sudah begitu untuk tahap selain 1). |
| K2 | Foto ruang **wajib enam** dan tiap foto **diberi keterangan sisi**. | Enam kotak bernama sisi; menu rehabilitasi baru bisa disimpan bila keenamnya terisi. | Aturan "minimal 1, kurang dari 6 diberi peringatan" diganti "wajib 6". `fotoKe` 1–6 dipetakan ke sisi (§7.1). Perlu validasi yang sama di BE. |
| K3 | Sekolah di luar longlist **ditolak saat masuk**. | USL-00 menjadi halaman penolakan di sisi halaman masuk, tanpa sesi dan tanpa akses ke profil. | `GET /api/sso` tidak memberi token untuk sekolah di luar longlist dan mengembalikan kode galat. Rute `/sekolah/*` (beranda baca saja) tidak dipakai lagi oleh jalur SSO. |

## 3. Keputusan desain (dan alasannya)

Tiap butir menyebut apa yang dipertahankan dari alur berjalan dan apa yang diubah.

1. **Sekolah di luar longlist ditolak saat masuk** (K3). [ubah] Sekarang sekolah `93001900` tetap masuk ke beranda baca saja dengan kartu "Informasi". Sesudah keputusan ini mereka tidak mendapat sesi; SSO berakhir di satu halaman penolakan (USL-00) yang menyebut nama sekolah, tahun, dan dinas yang bisa ditanya. Halaman itu tetap menjelaskan, karena kepala sekolah yang ditolak tanpa alasan akan mengira akunnya bermasalah.
2. **Beranda menjawab "apa yang harus saya kerjakan", lalu baru profil.** [ubah] Sekarang beranda dibuka oleh banner sambutan bergambar, lalu kartu informasi, statistik, profil sekolah, dan tabel kondisi ruang. Desain ini menaruh kartu tahap dan daftar tugas di atas; profil sekolah dan kondisi ruang pindah ke halaman sendiri (USL-10). Banner sambutan dihapus.
3. **Tanah diisi lebih dulu.** [ada] Menu pembangunan hanya bisa memilih tanah yang sudah bersertifikat. Urutan ini sekarang hanya terasa saat dropdown tanah kosong; di desain ia tampil sebagai urutan tugas, dan tanah yang belum bisa dipilih menyebut alasannya.
4. **"Tersimpan" berbeda dari "dikirim".** [ubah] Aturannya sudah begitu (Simpan per menu, Submit sekali untuk semua), tetapi layar sekarang tidak menunjukkannya sampai tombol Submit di dasar halaman panjang. Di desain, cap "Belum dikirim" tampil di beranda sampai usulan terkirim, dan langkah kirim menjadi tugas ketiga.
5. **Simpan tetap eksplisit per menu, dengan konfirmasi.** [ada] Unggahan berkas langsung tersimpan; pilihan (jenis pembangunan, tanah, ruang) tersimpan saat tombol Simpan. Desain menambah peringatan bila halaman ditinggalkan dengan perubahan yang belum disimpan.
6. **Daftar menu menulis apa yang kurang.** [ubah] Sekarang tabel berkolom ikon (Kelengkapan Berkas, Verifikasi Berkas) dengan baris kelompok berlatar batang persen. Desain memakai daftar berkelompok per rincian dengan cap status berteks. Kalimat dari `validation/errors` ditempel pada menu yang bersangkutan (≈ butuh ID menu di respons, §9 butir 3), tidak dikumpulkan di kartu terpisah di beranda.
7. **Foto ruang wajib enam, satu per sisi** (K2). [ubah] Sekarang minimal 1 foto dan enam hanya dianjurkan. Sesudah keputusan ini keenam sisi wajib, dan tiap kotak bernama sisi dengan satu kalimat petunjuk apa yang difoto. Tetap wajib ber-GPS dan bernomor 1–6.
8. **Kamera lebih dulu di ponsel.** [ada] Tombol Kamera hanya tampil bila izin lokasi diberikan. Desain menambah penjelasan cara membuka izin saat ditolak, yang sekarang hanya berupa toast.
9. **Kirim memakai halaman periksa kembali, isinya sama dengan dialog sekarang.** [ubah] Pernyataan, ringkasan jumlah menu, dan kotak persetujuan dipertahankan. Dijadikan halaman supaya daftar yang masih kurang bisa ditampilkan dan ditautkan.
10. **Revisi tetap sekali simpan lalu terkunci.** [ada] Desain menaruh alasan pemeriksa dan tenggat di atas isian yang dibuka, dan mengulang peringatan "terkunci permanen" sebelum simpan.
11. **Kemajuan verval ditampilkan sebagai empat langkah berteks, tanpa pemeringkatan** (K1). [ubah] Sumbernya sama (`hasVervalDinas`, `hasVervalPusat`, `status`, `flagSekolah`), tetapi sekarang tersebar di ikon tabel, kartu "Capaian Verifikasi", dan kartu "Informasi". Digabung menjadi satu halaman (USL-08).
12. **Tahap usulan yang tidak cocok dijelaskan, bukan hanya dikunci.** [ubah] Kalimat sekarang ("Data Terkunci, Sekolah sudah pernah masuk dalam usulan sebelumnya") dipertahankan maknanya dan diberi keterangan tahap.

## 4. User flow

### 4.1 Dari masuk sampai usulan terkirim

```mermaid
flowchart TD
  E0[Titik masuk: surat edaran dinas / buka revit…go.id] --> L[⬚ AUTH-01 Masuk dengan SSO Dapodik, akun kepala sekolah]
  L --> CB[⬚ AUTH-03 Memproses masuk, maks. 15 dtk]
  CB -->|SSO gagal, tanpa kode, waktu habis| A4[⚠ AUTH-04 fitur 01]
  CB --> Q{PeranId dan flagSekolah}
  Q -->|93001900, BelumTerpilih, atau flag lain| X[⚠ USL-00 Ditolak: tidak masuk longlist. Tanpa sesi → kembali ke halaman masuk]
  Q -->|93001901| H[⬚ USL-01 Beranda pengusulan]
  H -->|tahap sekolah ≠ tahap aktif| HT[⚠ USL-01 terkunci: sudah masuk usulan tahap sebelumnya]
  H -->|gagal memuat| HE[⚠ Banner galat + Coba lagi]
  H --> T[⬚ USL-02 Data tanah: status, sertifikat, koordinat, foto lahan]
  T -->|unggah gagal| TE[⚠ Berkas tetap di daftar + Coba lagi / Ganti berkas]
  T --> M[⬚ USL-03 Daftar menu]
  M --> MP[⬚ USL-04 Menu pembangunan: jenis → tanah → bangunan]
  M --> MR[⬚ USL-05 Menu rehabilitasi: ruang → Form Evaluasi → foto]
  MP -->|belum ada tanah bersertifikat| MPL[⚠ Pilihan tanah kosong + Lengkapi data tanah →]
  MR --> F[⬚ USL-06 Ambil foto ruang]
  MP --> SV[Simpan + konfirmasi]
  F --> SV
  SV --> C{Semua menu tersimpan, tanpa galat validasi?}
  C -->|belum| H
  C -->|ya| K[⬚ USL-07 Periksa kembali + pernyataan]
  K -->|server menolak / jaringan| KE[⚠ Banner galat, isian tetap, Coba lagi]
  K --> S[⬚ USL-07b Usulan terkirim, data terkunci]
  S --> V[⬚ USL-08 Pantau verval]
```

### 4.2 Foto ruang (USL-06)

```mermaid
flowchart TD
  R0[⬚ USL-05: ketuk sisi yang belum ada fotonya] --> R1{Perangkat}
  R1 -->|ponsel| R2{Izin lokasi}
  R1 -->|laptop| R7[Pilih berkas JPG/PNG]
  R2 -->|ditolak / GPS mati| E1[⚠ Kamera tidak tersedia + cara mengaktifkan izin + Pilih berkas]
  R2 -->|diberikan| R3[Kamera belakang → ambil foto]
  R3 --> R4{Lokasi didapat?}
  R4 -->|tidak| E2[⚠ Tidak dapat mengambil lokasi. Pastikan GPS aktif → Ambil ulang]
  R4 -->|ya| R5[Koordinat ditanam ke foto → pratinjau]
  R7 -->|tanpa koordinat di EXIF| E4[⚠ Foto ditolak: tidak memiliki koordinat GPS]
  R7 -->|lebih dari 5 MB / bukan JPG, PNG| E5[⚠ Ditolak + alasan, Ganti berkas]
  R7 --> R5
  R5 --> R6[Unggah dengan progres]
  R6 -->|gagal| E6[⚠ Kotak bertanda gagal + Coba lagi]
  R6 --> R8[Sisi terisi → sisi kosong berikutnya]
```

### 4.3 Pantau verval dan revisi

```mermaid
flowchart TD
  N[Masuk lagi / notifikasi ≈] --> V[⬚ USL-08 Pantau verval]
  V --> D{Keadaan}
  D -->|menu belum diverifikasi| W[Status per menu: dinas, pusat]
  D -->|ada permintaan revisi| B[⬚ USL-09 Revisi: alasan + tenggat di atas isian yang dibuka]
  B --> B1[Ubah berkas / foto / pilihan] --> B2[Simpan Revisi + konfirmasi: terkunci permanen]
  B2 --> V
  B -->|tenggat lewat| BL[⚠ Terkunci + alasan + kontak dinas]
  D -->|status menu Tolak| NO[Cap Ditolak pada menu itu]
  D -->|flag SudahApproved| OK[Cap Disetujui Direktorat Teknis]
  OK --> SK[SK Penetapan Sasaran sah → ⬚ S-01 Beranda pelaksanaan]
```

## 5. Daftar layar

| ID | Layar | Asal | State wajib | Butir |
|---|---|---|---|---|
| USL-00 | Ditolak: tidak masuk longlist | [ubah] dari kartu Informasi di beranda baca saja | tidak masuk longlist, belum diusulkan dinas | 3 |
| USL-01 | Beranda pengusulan | [ubah] `sekolahpilih/Dashboard` | memuat, gagal memuat, belum mulai, sedang diisi, siap dikirim, terkirim, ada revisi, disetujui, terkunci karena tahap | 4 |
| USL-02 | Data tanah | [ubah] bagian tanah di `Dokumen` | tidak ada data tanah, daftar, lihat, ubah, menyimpan, unggah gagal, jarak tidak valid, terkunci | 6 |
| USL-03 | Daftar menu | [ubah] tabel "Daftar Kebutuhan Revitalisasi" | memuat, kosong, daftar, filter tanpa hasil, ada galat validasi, baris bisa direvisi | 5 |
| USL-04 | Menu pembangunan | [ubah] `DokumenPembangunan` | belum pilih jenis, tiga varian, belum ada tanah bersertifikat, menyimpan, tersimpan, terkunci, mode revisi | 7 |
| USL-05 | Menu rehabilitasi | [ubah] `DokumenRehab` | belum pilih ruang, memuat ruang, Form Evaluasi belum/sudah, foto 0–6, belum bisa simpan (kurang dari 6 foto), tersimpan, terkunci, mode revisi | 8 |
| USL-06 | Ambil foto ruang | [ubah] kamera + unggah di `DokumenRehab` | izin ditolak, lokasi gagal, pratinjau, mengunggah, gagal, berhasil | 8 |
| USL-07 | Periksa kembali & kirim | [ubah] dialog Submit | belum bisa (daftar yang kurang), siap, persetujuan belum dicentang, mengirim, gagal, terkirim (07b) | 9 |
| USL-08 | Pantau verval | [ubah] ikon tabel + kartu Capaian Verifikasi | menunggu dinas, menunggu pusat, ada revisi, ada menu ditolak, disetujui | 10 |
| USL-09 | Revisi menu | [ubah] "Mode Revisi" | alasan + tenggat, mengubah, konfirmasi, tersimpan dan terkunci, tenggat lewat | 10 |
| USL-10 | Profil sekolah & kondisi ruang | [ada] dipindah dari beranda | memuat, gagal memuat, data | 4 |

## 6. Wireframe

Data contoh fiktif: SDN 2 Wonosari, NPSN 20312345, Kabupaten Gunungkidul, tahun program 2027, tahap usulan 2. Sama dengan contoh di fondasi §10.

### 6.1 USL-00 Ditolak: tidak masuk longlist

Tampil di sisi halaman masuk, memakai kerangka AUTH-04 (fitur 01 §6.4). Tidak ada sesi Revit, tidak ada sidebar, dan tidak ada jalan ke halaman lain di dalam aplikasi.

```
┌ Anda belum bisa masuk ke Revit ─────────────────────────────────────┐
│ SDN 2 Wonosari (NPSN 20312345) tidak masuk longlist revitalisasi    │
│ sekolah tahun 2027.                                                 │
│                                                                     │
│ Revit hanya bisa dibuka oleh sekolah yang masuk longlist. Akun SSO  │
│ Dapodik Anda tidak bermasalah.                                      │
│                                                                     │
│ Yang bisa Anda lakukan                                              │
│ 1. Tanyakan ke Dinas Pendidikan Kabupaten Gunungkidul apakah        │
│    sekolah Anda diusulkan tahun ini.                                │
│ 2. Pastikan data sarana prasarana di Dapodik sudah mutakhir.        │
│                                                                     │
│ [ Kembali ke halaman masuk ]      Hubungi helpdesk                  │
│ Kode rujukan: SSO-LL-4C1E                                           │
└─────────────────────────────────────────────────────────────────────┘
```

| Penyebab (kode BE, ≈) | Kalimat utama |
|---|---|
| `SSO_TIDAK_MASUK_LONGLIST` | {Nama sekolah} (NPSN {npsn}) tidak masuk longlist revitalisasi sekolah tahun {tahun}. |
| `SSO_BELUM_DIUSULKAN` (bila BE membedakan `BelumTerpilih`) | {Nama sekolah} belum diusulkan oleh {nama dinas} untuk tahun {tahun}. |

- Nama sekolah, NPSN, dan nama dinas dikirim BE bersama kode galat; FE tidak punya token untuk mengambilnya sendiri.
- Kalimat "Akun SSO Dapodik Anda tidak bermasalah" ada supaya kepala sekolah tidak meminta operator mengatur ulang akunnya.
- Tombol utama kembali ke AUTH-01. Sesi SSO Dapodik tidak diputus (kepala sekolah mungkin memakainya untuk layanan lain).
- Nama dinas mengikuti aturan jenjang–wilayah BE (SMA/SMK/SLB → dinas provinsi, dengan pengecualian Papua dan DKI) [PRD §3.2].
- Menggantikan `SSO_SEKOLAH_TIDAK_TERDAFTAR` di fitur 01 untuk kasus ini (§9 butir 9).
- Profil sekolah (USL-10) **tidak** bisa dibuka dari sini.

### 6.2 USL-01 Beranda pengusulan, mobile 360 px

```
┌──────────────────────────────┐
│ ≡  Revit         2027 · SD   │
├──────────────────────────────┤
│ SDN 2 Wonosari               │
│ NPSN 20312345 · Gunungkidul  │
│ [CAP: BELUM DIKIRIM]         │
│ Pengusulan · tahap 2         │
├──────────────────────────────┤
│ Sekolah Anda masuk calon     │
│ penerima revitalisasi.       │
│ Lengkapi dokumen berikut.    │
├──────────────────────────────┤
│ 1 Data tanah                 │
│   2 bidang · 1 bersertifikat │
│   Sedang diisi            →  │
│                              │
│ 2 Menu bantuan (5)           │
│   2 dari 5 tersimpan         │
│   Sedang diisi            →  │
│                              │
│ 3 Periksa & kirim usulan     │
│   Belum bisa dimulai      ▾  │
│   Lengkapi dulu: 3 menu      │
├──────────────────────────────┤
│ [ Lanjutkan: Rehabilitasi    │
│   ruang kelas 3 ]            │
├──────────────────────────────┤
│ Beranda Tanah  Menu  Lain    │
└──────────────────────────────┘
```

- Kalimat di bawah cap berasal dari `flagSekolah` (§7.4), menggantikan kartu "Informasi".
- Tombol utama menunjuk **menu berikutnya yang belum tersimpan**, dengan namanya. Bila semua tersimpan dan tidak ada galat validasi: **Periksa & kirim usulan**.
- "2 dari 5 tersimpan" dihitung dari `hasUpload`; ini pengganti kartu "Sudah Unggah / Belum Unggah / Tingkat Kesiapan".
- Navigasi bawah: Beranda · Tanah · Menu · Lain (Pantau verval, Profil sekolah, Bantuan, Akun). Sesudah terkirim, **Pantau** menggantikan Tanah.

Varian menurut keadaan:

| Keadaan | Yang berubah di beranda |
|---|---|
| Tahap sekolah ≠ tahap aktif | Banner peringatan di atas kartu: "Data terkunci. Sekolah Anda sudah masuk usulan tahap {n}; tahap yang sedang dibuka adalah tahap {m}." Semua tugas baca saja; tugas 3 tidak tampil. |
| Terkirim (`urutan > 0` atau flag `SudahPengurutan`, tanpa revisi) | Cap **Terkirim**. Kalimat: "Data sudah dikirim dan menunggu verifikasi. Data tidak bisa diubah sampai verifikasi selesai." Tombol utama **Pantau verval**. |
| Ada revisi | Cap **Perlu revisi**. Panel peringatan di atas daftar tugas: "{n} menu perlu direvisi" + daftar (nama menu, alasan, tenggat) + **Revisi sekarang**. |
| `SudahApproved` | Cap **Disetujui**. "Sekolah Anda disetujui Direktorat Teknis." |

### 6.3 USL-01 desktop 1440 px

```
┌ Top bar: Logo · Revit · 2027 · SD ······························ Notifikasi · Akun ┐
├───────────────┬────────────────────────────────────────────────────────────────────┤
│ Beranda       │ SDN 2 Wonosari · NPSN 20312345 · Kab. Gunungkidul                  │
│ Data tanah    │ ┌ Pengusulan · tahap 2 ──────────────────── [cap: BELUM DIKIRIM] ┐ │
│ Menu bantuan  │ │ Sekolah Anda masuk calon penerima revitalisasi. Lengkapi       │ │
│ Pantau verval │ │ dokumen berikut.                                               │ │
│ Profil sekolah│ │ ─────────────────────────────────────────────────────────────  │ │
│ Bantuan       │ │ 1  Data tanah             2 bidang · 1 bersertifikat  Sedang → │ │
│               │ │ 2  Menu bantuan (5)       2 dari 5 tersimpan          Sedang → │ │
│               │ │ 3  Periksa & kirim usulan Belum bisa dimulai  ▾                │ │
│               │ │                                                                │ │
│               │ │ [ Lanjutkan: Rehabilitasi ruang kelas 3 ]                      │ │
│               │ └────────────────────────────────────────────────────────────────┘ │
│               │ Rehabilitasi 3 menu · 3 ruang      Pembangunan 2 menu · 2 ruang    │
└───────────────┴────────────────────────────────────────────────────────────────────┘
```

Baris terakhir adalah `jumlahRehab`, `volumeRehab`, `jumlahPembangunan`, `volumePembangunan` yang sekarang tampil sebagai empat kartu statistik. Di sini cukup satu baris teks.

### 6.4 USL-02 Data tanah

```
Data tanah                                                   Asal data: Dapodik
Tanah untuk menu pembangunan harus punya sertifikat.

┌ Tanah/Lahan 1 · 5.000 m² ──────────────────────────────────── [cap: LENGKAP] ┐
│ Milik · No. 00412 · a.n. Pemerintah Kab. Gunungkidul · terbit 20 Agu 2019    │
│ Sertifikat: Lihat dokumen     Foto lahan: 4     50 m dari titik sekolah      │
│                                                                    [ Ubah ]  │
└──────────────────────────────────────────────────────────────────────────────┘
┌ Tanah/Lahan 2 · 3.500 m² ──────────────────────────── [cap: BELUM BERSERTIFIKAT] ┐
│ Status tanah *            [ Hak Guna Pakai                      ▾ ]          │
│                           Milik · Hak Guna Pakai · Sewa · Hibah · Bukan Milik│
│ Luas tanah                3.500 m²   (dari Dapodik)                          │
│ Luas lahan siap bangun *  [ 1.500 ] m²                                       │
│ Koordinat lokasi *        -7.9655, 110.6018         [ Pilih di peta ]        │
│   1,2 km dari titik sekolah. Periksa lagi titiknya.                          │
│ Nomor sertifikat          [                         ]                        │
│ Atas nama                 [                         ]                        │
│ Tanggal terbit            [ Pilih tanggal      ▾ ]                           │
│ Sertifikat tanah          PDF, maksimal 5 MB                                 │
│ [ Pilih berkas ]                                                             │
│                                                                              │
│ Foto lahan                JPG atau PNG, maksimal 5 MB per foto, maksimal 6   │
│ [ Kamera ]  [ Tambah foto ]                                                  │
│                                                                              │
│                                              Batal   [ Simpan data tanah ]   │
└──────────────────────────────────────────────────────────────────────────────┘
* Data luas dan daftar tanah diambil dari Dapodik dan bisa berbeda dengan kondisi aktual.
```

- [ubah] Sekarang desktop memakai daftar tanah di kiri dan rincian di kanan; ponsel memakai dropdown "Pilih Tanah/Lahan". Desain memakai satu panel per tanah (`auro-accordion`) di semua ukuran layar.
- **Status tanah** tetap dropdown dengan lima nilai yang berjalan. Nilainya dikirim apa adanya ke BE.
- **Lihat ↔ Ubah** dipertahankan: panel tampil baca saja sampai **Ubah** ditekan. Tombol Ubah hanya aktif saat `flagSekolah = SudahTerpilih` atau ada revisi; di luar itu `LockedAction` dengan alasan (§7.3).
- **Koordinat:** "Pilih di peta" membuka pemilih peta yang sudah ada. Desain menambah kolom lintang/bujur yang bisa diketik sebagai padanan tanpa seret (WCAG 2.5.7). Bila `validJarak = false`: peringatan dengan `jarakKeSekolah`, tidak memblokir simpan (≈ apakah BE menolak, §9 butir 6).
- **Foto lahan:** [ada] maksimal 6. Kamera hanya di ponsel dengan izin lokasi. Foto tanpa GPS diterima tetapi berlabel "Tidak ada data GPS" (berbeda dari foto ruang, yang ditolak).
- **Cap panel:** "Lengkap" bila `hasSertifikat`; "Belum bersertifikat" bila belum. Hanya tanah bersertifikat yang bisa dipilih di USL-04.
- "Update Data dari Dapodik" tidak ditampilkan sampai BE-nya ada (§9 butir 7). Sebagai gantinya ada kalimat: "Data tidak sesuai? Perbaiki di Dapodik, lalu lakukan sinkronisasi."
- Kosong: "Dapodik belum mencatat data tanah untuk sekolah ini. Minta operator sekolah melengkapinya di Dapodik."

### 6.5 USL-03 Daftar menu

```
Menu bantuan (5)                         [ Semua status ▾ ]  [ Cari nama menu ]
                                 Semua status · Belum unggah · Sudah unggah · Sudah verifikasi

Rehabilitasi ruang kelas · 2 menu · 1 tersimpan
┌──────────────────────────────────────────────────────────────────────────────┐
│ Rehabilitasi ruang kelas 1 · Ruang          [cap: TERSIMPAN]                 │
│ Ruang Kelas 4 · Form Evaluasi · 6 foto                                Buka → │
├──────────────────────────────────────────────────────────────────────────────┤
│ Rehabilitasi ruang kelas 2 · Ruang          [cap: BELUM DIISI]               │
│                                                                       Isi →  │
└──────────────────────────────────────────────────────────────────────────────┘
Rehabilitasi ruang perpustakaan · 1 menu · 1 tersimpan
┌──────────────────────────────────────────────────────────────────────────────┐
│ Rehabilitasi ruang perpustakaan 1 · Ruang   [cap: TERSIMPAN]                 │
│ ▲ Ruang yang dipetakan tidak lagi ada di Dapodik. Pilih ulang ruang.  Buka → │
└──────────────────────────────────────────────────────────────────────────────┘
Pembangunan ruang UKS beserta perabotnya · 1 menu · 1 tersimpan
┌──────────────────────────────────────────────────────────────────────────────┐
│ Pembangunan ruang UKS 1 · Ruang             [cap: TERSIMPAN]                 │
│ Lahan kosong · Tanah/Lahan 1                                          Buka → │
└──────────────────────────────────────────────────────────────────────────────┘
Pembangunan toilet · 1 menu · 0 tersimpan
┌──────────────────────────────────────────────────────────────────────────────┐
│ Pembangunan toilet 1 · Unit                 [cap: BELUM DIISI]        Isi →  │
└──────────────────────────────────────────────────────────────────────────────┘
```

- [ada] Dikelompokkan per rincian, dengan pencarian nama/satuan dan filter status yang sama.
- [ubah] Baris kelompok memakai teks "2 menu · 1 tersimpan", menggantikan batang persen berwarna di latar baris.
- [ubah] Kolom ikon "Kelengkapan Berkas" dan "Verifikasi Berkas" menjadi satu cap berteks per menu (§7.4). Sebelum usulan dikirim, hasil verval tidak ditampilkan di sini karena belum ada.
- Galat validasi dari BE tampil di bawah menu yang bersangkutan dengan ikon peringatan.
- Menu yang `canRevisi` naik ke atas kelompoknya dengan cap **Perlu revisi**; latar biru yang sekarang dipakai diganti cap dan garis kiri.
- Sekolah tidak menambah atau menghapus menu [ada].
- Kosong: "Belum ada menu bantuan untuk sekolah Anda." Tanpa tombol.

### 6.6 USL-04 Menu pembangunan

```
← Menu bantuan
Pembangunan ruang UKS beserta perabotnya                        [cap: BELUM DIISI]
Kode 01.05.02.23 · 1 ruang

1  Jenis pembangunan *
┌──────────────────────────────────────────────────────────────────────────┐
│ (•) Pembangunan di tanah/lahan kosong                                    │
│     Pembangunan baru di lokasi yang belum ada bangunan.                  │
├──────────────────────────────────────────────────────────────────────────┤
│ ( ) Pembangunan di bangunan berlantai, sudah tersedia dak/plat lantai    │
│     Pembangunan tambahan pada bangunan yang sudah memiliki dak.          │
├──────────────────────────────────────────────────────────────────────────┤
│ ( ) Pembangunan di bangunan berlantai, belum tersedia dak/plat lantai    │
│     Pembangunan tambahan dengan penambahan struktur dak/plat.            │
└──────────────────────────────────────────────────────────────────────────┘

2  Tanah/lahan *
   Hanya tanah yang sudah dilengkapi sertifikat.
(•) Tanah/Lahan 1 · 5.000 m² · siap bangun 2.000 m² · Milik · Lihat sertifikat
( ) Tanah/Lahan 2 · 3.500 m²   Belum bisa dipilih: belum bersertifikat.
                               Lengkapi data tanah →

3  Bangunan Dapodik *      (hanya untuk dua jenis "bangunan berlantai")
   [ Gedung A · 2 lantai · 1.500 m² · dibangun 2010              ▾ ]

                                                     Batal   [ Simpan ]
```

- [ada] Tiga jenis, urutan jenis → tanah → bangunan, dan kalimat opsinya dipertahankan.
- [ubah] Tiga kartu terpisah ("Jenis Pembangunan", "Mapping Tanah/Lahan", bangunan) menjadi tiga bagian bernomor dalam satu halaman. Kata "mapping" diganti "Tanah/lahan".
- [ubah] Tanah menjadi radio dengan ringkasan (luas, status, tautan sertifikat), menggantikan dropdown; tanah yang belum bersertifikat tetap tampil, tidak bisa dipilih, dan menyebut alasannya. Bila tidak ada satu pun: "Belum ada data tanah yang dilengkapi sertifikat." + **Lengkapi data tanah**.
- Bagian 3 hanya tampil untuk jenis kedua dan ketiga. Berpindah ke "lahan kosong" mengosongkan pilihan bangunan saat disimpan [ada].
- **Simpan** membuka konfirmasi: "Simpan data pembangunan ini?" [ada]. Sesudah tersimpan, kembali ke USL-03 dengan toast.
- Terkunci: semua kontrol baca saja, banner info "Data pembangunan ini terkunci dan hanya bisa dilihat.", tombol menjadi **Kembali**.

### 6.7 USL-05 Menu rehabilitasi

```
← Menu bantuan
Rehabilitasi ruang perpustakaan                                 [cap: BELUM DIISI]

1  Ruang yang direhabilitasi *
   [ Perpustakaan · Gedung Perpustakaan                           ▾ ]
   Daftar ruang dari Dapodik.
   Bangunan: Gedung Perpustakaan (terisi otomatis)

2  Form Evaluasi Tingkat Kerusakan *
   Formulir penilaian kerusakan sesuai ketentuan Kementerian PUPR. PDF.
   form-evaluasi-perpustakaan.pdf                       [ Lihat ] [ Ganti ]

3  Foto 6 sisi ruang *                                    4 dari 6 sisi terisi
   Keenam sisi wajib. JPG atau PNG, maksimal 5 MB. Foto harus punya lokasi (GPS).
   ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
   │1 Depan │ │2 Belak.│ │3 Kiri  │ │4 Kanan │ │5 Plafon│ │6 Lantai│
   │ (foto) │ │ (foto) │ │ (foto) │ │ (foto) │ │   +    │ │   +    │
   │-7.9651,│ │-7.9651,│ │-7.9652,│ │-7.9652,│ │ Ambil  │ │ Ambil  │
   │110.6021│ │110.6021│ │110.6021│ │110.6022│ │        │ │        │
   └────────┘ └────────┘ └────────┘ └────────┘ └────────┘ └────────┘
   Belum ada: Plafon, Lantai.

                                                Batal   [ Simpan data ]
```

- [ada] Urutan ruang → Form Evaluasi → foto, nama "Form Evaluasi Tingkat Kerusakan", dan nomor foto 1–6 (`fotoKe`) dipertahankan. Di kalimat bantuan disebut juga "Form PUPR" karena itu sebutan yang dipakai sekolah.
- [ubah] Kolom "Form Evaluasi Tingkat Kerusakan: Ya/Tidak" yang nonaktif dihapus; ada atau tidaknya berkas sudah terlihat dari bagian 2.
- [ubah] (K2) Galeri bebas menjadi enam kotak tetap, satu per sisi, sesuai tabel §7.1. Mengetuk kotak kosong menampilkan petunjuk sisi itu sebelum kamera terbuka. Nama dan petunjuk sisi adalah usulan desain (≈) sampai direktorat mengesahkannya (§9 butir 1).
- Baris "Belum ada: …" di bawah kotak menyebut sisi yang kosong dengan kata-kata, untuk pembaca layar dan layar sempit.
- Ruang memakai `auro-combobox` dengan pencarian. Mengganti ruang sesudah ada foto memunculkan konfirmasi.
- Ketuk foto terisi → pratinjau besar, koordinat, **Buka di Google Maps** [ada], **Ganti**, **Hapus** (dengan konfirmasi; "Sesudah disimpan, penghapusan foto tidak bisa dibatalkan." [ada]).
- **Simpan data** memeriksa: ruang dipilih → Form Evaluasi ada → **enam sisi terisi** [ubah]. Bila kurang, tidak ada dialog "tetap simpan"; ringkasan galat di atas formulir menyebut sisi yang kosong ("Foto belum lengkap. Belum ada: Plafon, Lantai.") dengan tautan ke tiap kotak. Bila lengkap, konfirmasi: "Simpan data rehabilitasi ini?"
- Foto yang sudah terunggah tetap tersimpan di server walau menu belum bisa disimpan; kepala sekolah bisa keluar dan melanjutkan sisi lain nanti.
- Di ponsel kotak tersusun 3 × 2 dan tombol **Simpan data** menempel di bawah layar.

### 6.8 USL-06 Ambil foto ruang (ponsel)

```
┌──────────────────────────────┐   ┌──────────────────────────────┐
│ ← 5 Plafon · sisi 5 dari 6   │   │ ← 5 Plafon · sisi 5 dari 6   │
│ Arahkan kamera ke plafon     │   │                              │
│ atau atap di atas ruang.     │   │       (pratinjau foto)       │
│     (tampilan kamera)        │   │                              │
│                              │   │ -7.9651, 110.6021            │
│                              │   │                              │
│ Lokasi aktif                 │   │ [ Pakai foto ini ]           │
│        [ Ambil foto ]        │   │ Ambil ulang                  │
└──────────────────────────────┘   └──────────────────────────────┘
```

| Keadaan | Yang tampil |
|---|---|
| Perangkat tidak mendukung GPS | "Perangkat ini tidak mendukung GPS. Gunakan perangkat lain, atau pilih berkas foto yang sudah punya lokasi." + **Pilih berkas** |
| Izin lokasi ditolak | Banner galat: "Izin lokasi diperlukan untuk memakai kamera." + langkah membuka izin di browser + **Coba lagi** + **Pilih berkas**. Tombol kamera tidak tampil [ada]. |
| Lokasi tidak didapat sesudah foto | "Tidak dapat mengambil lokasi. Pastikan GPS aktif, lalu ambil ulang." Foto tidak disimpan [ada]. |
| Berkas tanpa koordinat di EXIF | "{n} foto ditolak karena tidak memiliki koordinat GPS: {nama berkas}." Tanpa "Coba lagi" [ada]. |
| Lebih dari 5 MB atau bukan JPG/PNG | "{nama}: ukuran maksimal 5 MB." / "{nama}: hanya PNG atau JPG." [ada] |
| Mengunggah | Kotak menampilkan progres ("Mengunggah 62%"). |
| Unggah gagal | Kotak bertanda gagal + pesan dari server + **Coba lagi**. |

Sesudah *Pakai foto ini*, sisi kosong berikutnya terbuka dengan petunjuknya. Sesudah sisi keenam, kembali ke USL-05. Memilih berkas dari laptop dilakukan per kotak, satu berkas untuk satu sisi; unggah banyak berkas sekaligus tidak dipakai karena sisinya tidak bisa ditebak.

### 6.9 USL-07 Periksa kembali & kirim

```
Periksa kembali usulan
SDN 2 Wonosari · tahun program 2027 · tahap 2

Ringkasan data yang akan dikirim
  Pembangunan        2 menu                                             Lihat
  Rehabilitasi       3 menu                                             Lihat
  Total              5 menu
  Data tanah         2 bidang, 1 bersertifikat                          Lihat

┌ Sesudah dikirim ────────────────────────────────────────────────────────┐
│ Data tidak bisa diubah sampai verifikasi selesai, kecuali bagian yang   │
│ diminta direvisi.                                                       │
└─────────────────────────────────────────────────────────────────────────┘

Saya menyatakan bahwa seluruh data yang saya kirimkan telah lengkap, benar,
dan dapat dipertanggungjawabkan. Saya bertanggung jawab penuh atas seluruh
data yang disampaikan.

[ ] Saya setuju dengan pernyataan di atas.

[ Kirim usulan ]     Kembali ke beranda
```

- [ada] Pernyataan, ringkasan jumlah menu, dan kotak persetujuan sama dengan dialog "Konfirmasi Pengiriman Data". Kalimat tentang kunci dipindah ke kotak "Sesudah dikirim" supaya pernyataannya pendek.
- [ubah] Tombol "Submit" menjadi **Kirim usulan**; "Sudah Dikirim" menjadi cap di beranda.
- Halaman ini hanya bisa dipakai bila tahap cocok dan tidak ada revisi [ada]. Di luar itu ia tidak ada di daftar tugas.
- **Belum bisa dikirim:** banner peringatan "Usulan belum bisa dikirim. Masih kurang:" + daftar tautan (menu yang belum tersimpan, galat validasi), dan tombol kirim berupa `LockedAction` kode `SYARAT_BELUM`. Sekarang tombol Submit selalu bisa ditekan dan penolakan baru datang dari server.
- **Persetujuan belum dicentang** saat tombol ditekan: galat di kotak centang, fokus pindah ke sana. Tombol tidak dinonaktifkan sebelumnya (sekarang nonaktif tanpa penjelasan).
- **Gagal:** banner galat dengan pesan server, mis. "Pengiriman data ditolak oleh server", + **Coba lagi**.
- Tanpa OTP [ada]; identitas sudah dipastikan SSO Dapodik.
- **USL-07b Terkirim:** "Data berhasil dikirim dan menunggu verifikasi. Data tidak bisa diubah kembali." + **Pantau verval**.
- "Batalkan submit" **tidak** dirancang: di kode ia tidak memanggil server (§2.2). Bila memang dibutuhkan, lihat §9 butir 8.

### 6.10 USL-08 Pantau verval

```
Pantau verval                                              [cap: VERIFIKASI DINAS]
Dikirim 16 Feb 2027 · tahap 2

  ● Dikirim sekolah
  ◐ Verifikasi dinas             3 dari 5 menu
  ○ Verifikasi pusat             0 dari 5 menu
  ○ Persetujuan Direktorat Teknis

┌ Perlu revisi (1) ─────────────────────────────────────────────────────────┐
│ 01.02.03 · Rehabilitasi ruang perpustakaan · Rehabilitasi                 │
│ Alasan: Foto plafon buram, kerusakan tidak terlihat.                      │
│ Revisi paling lambat 28 Feb 2027                       [ Revisi sekarang ]│
└───────────────────────────────────────────────────────────────────────────┘

Semua menu                               Terverifikasi pusat: 0 dari 5
│ Menu                               │ Dinas              │ Pusat           │
│ Rehabilitasi ruang kelas 1         │ Terverifikasi      │ Menunggu        │
│ Rehabilitasi ruang kelas 2         │ Menunggu           │ Menunggu        │
│ Rehabilitasi ruang perpustakaan 1  │ Perlu revisi       │ Menunggu        │
│ Pembangunan ruang UKS 1            │ Terverifikasi      │ Menunggu        │
│ Pembangunan toilet 1               │ Terverifikasi      │ Menunggu        │
```

- Empat langkah diturunkan dari data yang sudah ada: langkah 2 dan 3 dari jumlah `hasVervalDinas` dan `hasVervalPusat`; langkah 4 dari `flagSekolah = SudahApproved`. Tidak ada langkah pemeringkatan (K1). Dinas tetap muncul sebagai pemeriksa; yang dihapus hanya perangkingannya (≈, §9 butir 2).
- "Terverifikasi pusat: n dari m" menggantikan kartu "Capaian Verifikasi per Menu Bantuan" dan batang persennya.
- Panel revisi memakai isi `GET /api/sekolah/revisi` apa adanya: kode rincian, rincian, jenis, alasan, tenggat.
- Menu berstatus `Tolak` tampil dengan cap **Ditolak** di kolom tahap yang menolaknya (≈ respons belum menyebut siapa yang menolak dan alasannya, §9 butir 3).
- Garis tahap adalah `<ol>` berteks. Tanda ●◐○ hanya ilustrasi; di UI memakai ikon set.
- Di ponsel tabel menjadi daftar kartu dengan dua baris status berlabel "Dinas" dan "Pusat".
- Disetujui dan SK Penetapan Sasaran sah → beranda berganti ke S-01 tahap Persiapan (fondasi §6.1).

### 6.11 USL-09 Revisi menu

Halaman menu yang sama (USL-04 atau USL-05, atau USL-02 untuk tanah) dengan banner di atasnya:

```
┌ Mode revisi ──────────────────────────────────────────────────────────────┐
│ Alasan: Foto plafon buram, kerusakan tidak terlihat.                      │
│ Revisi paling lambat 28 Feb 2027.                                         │
│ Sesudah revisi disimpan, data ini terkunci dan tidak bisa diubah lagi.    │
└───────────────────────────────────────────────────────────────────────────┘
```

- [ada] Tombol utama **Simpan revisi**. Konfirmasi: "Sesudah menyimpan revisi ini, data terkunci permanen. Lanjutkan?" Sesudah tersimpan: "Revisi tersimpan. Data ini sekarang terkunci."
- [ubah] Alasan dan tenggat sekarang hanya ada di beranda; di desain keduanya ikut tampil di halaman yang direvisi.
- Menyimpan revisi sekaligus mengirimnya; tidak ada langkah kirim kedua [ada].
- Tenggat lewat: `LockedAction` kode `TENGGAT_REVISI_LEWAT`.

### 6.12 USL-10 Profil sekolah & kondisi ruang

Isi kartu "Profil Sekolah Lengkap" dan tabel kondisi ruang dari beranda sekarang, dipindah apa adanya: nama, NPSN, bentuk, status, telepon, email kepala sekolah, kepala sekolah, operator, desa, kecamatan, kabupaten/kota, provinsi; lalu tabel ruang per bangunan dengan kondisi dari Dapodik. Baca saja, dengan keterangan "dari Dapodik". Hanya untuk sekolah yang sudah masuk; tidak bisa dibuka dari USL-00 (K3).

## 7. Aturan & teks khusus fitur

### 7.1 Syarat per butir

| Butir | Syarat | Asal |
|---|---|---|
| Tanah bisa dipakai menu pembangunan | Sertifikat sudah diunggah (`hasSertifikat`) | [ada] |
| Menu pembangunan tersimpan | Jenis pembangunan · tanah bersertifikat · bangunan Dapodik (jenis 2 dan 3) | [ada] |
| Menu rehabilitasi tersimpan | Ruang Dapodik · Form Evaluasi Tingkat Kerusakan · **6 foto ber-GPS, satu per sisi** | [ubah] K2; sekarang minimal 1 |
| Usulan bisa dikirim | Tahap sekolah = tahap aktif · tidak ada revisi terbuka · server menerima | [ada] |
| Usulan bisa dikirim, tambahan desain | Semua menu `hasUpload` · tidak ada galat validasi | (≈) memindahkan penolakan server ke depan |

Sisi foto ruang (K2). Nomor mengikuti `fotoKe` yang sudah ada, sehingga tidak perlu kolom baru:

| `fotoKe` | Sisi | Petunjuk di layar |
|---|---|---|
| 1 | Depan | Dinding tempat papan tulis atau sisi depan ruang. |
| 2 | Belakang | Dinding di seberang sisi depan. |
| 3 | Kiri | Dinding kiri, dilihat dari pintu masuk. |
| 4 | Kanan | Dinding kanan, dilihat dari pintu masuk. |
| 5 | Plafon | Plafon atau atap di atas ruang. |
| 6 | Lantai | Lantai ruang. |

Nama dan petunjuk sisi adalah usulan desain (≈). Untuk ruang tanpa papan tulis, "depan" berarti dinding yang berhadapan dengan pintu masuk.

### 7.2 Validasi isian

| Kolom | Aturan | Pesan |
|---|---|---|
| Status tanah | wajib | Status tanah harus diisi |
| Luas lahan siap bangun | angka > 0, ≤ luas tanah (≈ batas atas) | Luas lahan siap bangun tidak boleh lebih dari luas tanah ({luas} m²) |
| Sertifikat tanah | PDF, ≤ 5 MB | Berkas harus PDF dan maksimal 5 MB. Berkas Anda {jenis}, {ukuran}. |
| Foto lahan | JPG/PNG, ≤ 5 MB per foto, maks. 6 | {nama}: hanya JPG atau PNG. / {nama}: ukuran maksimal 5 MB. / Maksimal 6 foto. |
| Jenis pembangunan | wajib | Pilih jenis pembangunan |
| Tanah (pembangunan) | wajib, bersertifikat | Pilih tanah yang sudah bersertifikat |
| Bangunan Dapodik | wajib untuk jenis 2 dan 3 | Pilih bangunan |
| Ruang | wajib | Pilih ruang terlebih dahulu |
| Form Evaluasi Tingkat Kerusakan | PDF (≈ batas ukuran belum ada di kode; usul 5 MB) | Form Evaluasi Tingkat Kerusakan wajib diunggah untuk ruang ini. / Hanya berkas PDF. |
| Foto ruang | JPG/PNG, ≤ 5 MB, koordinat GPS di EXIF, **enam sisi wajib** | Foto belum lengkap. Belum ada: {daftar sisi}. / {nama}: foto tidak memiliki koordinat GPS. |

Pesan mengikuti teks yang berjalan, dirapikan ejaannya. Validasi berkas berjalan saat berkas dipilih, sebelum unggah. Galat tampil di dekat kolomnya dan di ringkasan galat di atas formulir; sekarang semuanya berupa toast yang hilang sendiri.

### 7.3 Kunci

Isian bisa diubah hanya bila `flagSekolah = SudahTerpilih` dan menu tidak `hasLocked`, atau menu itu `canRevisi`. Kode kunci baru untuk `LockedAction` (*usulan*, fondasi §8.4):

| Kode kunci | Kapan | Kalimat |
|---|---|---|
| `USULAN_TERKIRIM` | terkirim (termasuk flag `SudahPengurutan`), tanpa revisi | Data sudah dikirim dan menunggu verifikasi. |
| `TAHAP_BERBEDA` | tahap sekolah ≠ tahap aktif | Sekolah Anda sudah masuk usulan tahap {n}. Tahap yang sedang dibuka adalah tahap {m}. |
| `SUDAH_DIREVISI` | revisi sudah disimpan | Revisi sudah disimpan. Data ini terkunci. |
| `TENGGAT_REVISI_LEWAT` | lewat `deadlineRevisi` | Batas revisi {tanggal} sudah lewat. Hubungi {nama dinas}. |

Sekarang FE menyimpulkan sendiri alasan kunci dari beberapa kolom. Usul: BE mengirim kode kunci (fondasi §8.4: "UI tidak menebak alasan").

### 7.4 Status dan cap

Cap usulan di beranda dan USL-08, diturunkan dari data yang ada:

| Keadaan data | Cap | Kalimat di beranda | Token |
|---|---|---|---|
| `SudahTerpilih`, belum terkirim | Belum dikirim | Sekolah Anda masuk calon penerima revitalisasi. Lengkapi dokumen berikut. (tahap 1: "Sekolah Anda sudah diusulkan dinas pendidikan. Lengkapi dokumen berikut.") | `status/neutral` |
| Terkirim (`urutan > 0` atau `SudahPengurutan`), verval berjalan | Verifikasi dinas / Verifikasi pusat | Data sudah dikirim dan menunggu verifikasi. | `status/info` |
| Ada revisi | Perlu revisi | {n} menu perlu direvisi sebelum {tenggat terdekat}. | `status/warning` |
| `SudahApproved` | Disetujui | Sekolah Anda disetujui Direktorat Teknis. | `status/success` |
| Tahap berbeda | Terkunci | Sekolah Anda sudah masuk usulan tahap {n}. | `status/neutral` |

Cap menu:

| Keadaan data | Cap | Token | Ikon |
|---|---|---|---|
| `hasUpload = false` | Belum diisi | `status/neutral` | lingkar-kosong |
| `hasUpload = true`, belum terkirim | Tersimpan | `status/info` | cek |
| `hasError = true` | cap asal + baris galat | — | segitiga-peringatan |
| terkirim, `status = Proses` | Sedang diperiksa | `status/info` | jam |
| `canRevisi = true` | Perlu revisi | `status/warning` | dokumen-ubah |
| `hasVervalDinas` / `hasVervalPusat` | Terverifikasi (di kolom masing-masing) | `status/success` | cek-lingkar |
| `status = Siap` | Siap | `status/success` | cek-lingkar |
| `status = Tolak` | Ditolak | `status/danger` | lingkar-silang |

"Tersimpan" sengaja memakai `status/info`, bukan hijau. Sekarang "Sudah Unggah" berwarna hijau, sama dengan hasil verifikasi; hijau disimpan untuk hasil pemeriksaan supaya menu yang tersimpan tidak dikira sudah disetujui.

### 7.5 Kontrak data yang dipakai layar

| Layar | Endpoint yang sudah ada |
|---|---|
| USL-00 | `GET /api/sso?code=` (jawaban galat; perlu kode dan data sekolah, §9 butir 3) |
| USL-01, USL-10 | `GET /api/config/tahap`, `GET /api/sekolah`, `GET /api/sekolah/validation/errors`, `GET /api/sekolah/revisi`, `GET /api/sekolah/bangunan`, `GET /api/sekolah/ruang` |
| USL-02 | `GET /api/sekolah/tanah`, `PUT /api/sekolah/tanah` (form-data), `GET`/`POST`/`DELETE /api/sekolah/tanah/{id}/foto` |
| USL-03, USL-08 | `GET /api/sekolah/perencanaan` |
| USL-04 | `GET`/`PUT /api/sekolah/pembangunan/{id}`, `GET /api/sekolah/tanah/sertifikat`, `GET /api/sekolah/bangunan` |
| USL-05, USL-06 | `GET`/`PUT /api/sekolah/rehab/{id}`, `POST /api/sekolah/rehab/{id}/upload`, `POST /api/sekolah/rehab/{id}/image?fotoKe=`, `DELETE /api/sekolah/rehab/{id}/image/{fotoId}`, `GET /api/sekolah/ruang` |
| USL-07 | `POST /api/sekolah/submit` |

Daftar ini dibaca dari `services/sekolahApi.ts`. Tidak ada layar di file ini yang butuh endpoint baru. Perubahan perilaku yang diminta dari BE didaftar di §9 butir 3.

### 7.6 Nada teks

Mengikuti fondasi §11. Sapaan "Anda" (kode sekarang memakai "anda"). Kata yang dipakai: "usulan", "menu bantuan", "tanah/lahan", "ruang", "foto", "kirim", "revisi" (bukan "submit", "mapping", "upload"). "Verval" hanya di nama menu *Pantau verval*. Tidak ada kalimat sambutan atau promosi ("Kelola program revitalisasi sekolah dengan mudah dan efisien" dihapus), dan tidak ada kalimat yang menjanjikan sekolah akan menerima bantuan.

## 8. Design system yang dipakai

Nilai di bawah sama dengan `00-fondasi.md` §9 (v0.2). **Bila ada perbedaan, fondasi yang berlaku.** Dasarnya Auro Design System tema Alaska; token Revit menunjuk ke token `--ds-*`. Halaman yang berjalan memakai shadcn/ui dan Tailwind; pemetaan ke Auro adalah pertanyaan fondasi §16 butir 2.

### 8.1 Warna

| Token Revit | Nilai | Dipakai di fitur ini |
|---|---|---|
| `bg/page`, `bg/surface` | `#ffffff` | Latar halaman, kartu tahap, panel tanah, input |
| `bg/subtle` | `#f7f7f7` | Kepala tabel USL-08, kotak foto kosong, isian baca saja dari Dapodik |
| `bg/hover` | `#f2f2f2` | Hover baris menu |
| `text/primary` | `#2a2a2a` | Judul, label, isian, teks cap, isi banner |
| `text/secondary` | `#676767` | Teks bantuan, "dari Dapodik", koordinat di kotak foto, alasan terkunci |
| `text/link` / hover | `#2875b5` / `#01426a` | Lihat dokumen, Lengkapi data tanah →, Buka di Google Maps |
| `action/primary` / hover | `#01426a` / `#00274a` | Lanjutkan, Simpan, Simpan revisi, Kirim usulan, Ambil foto |
| `action/danger` / hover | `#e31f26` / `#b1161c` | Hapus foto (di dalam dialog konfirmasi) |
| `border/subtle` | `#dddddd` | Tepi kartu, pemisah baris |
| `border/strong` | `#585e67` | Tepi input, radio, kotak foto kosong (garis putus) |
| `focus/ring` | `#01426a`, 3 px, jarak putih 2 px | Semua elemen yang bisa difokus |
| `status/neutral` | latar `#f7f7f7`, garis `#585e67` | Cap Belum diisi, Belum dikirim, Belum bersertifikat, Terkunci |
| `status/info` | latar `#ebf3f9`, garis `#01426a` | Cap Tersimpan, Sedang diperiksa, Verifikasi dinas/pusat; banner terkunci |
| `status/warning` | latar `#fff0b2`, garis `#585e67` | Cap Perlu revisi; banner mode revisi; jarak tanah tidak valid; galat validasi menu |
| `status/success` | latar `#d6eac7`, garis `#447a1f` | Cap Terverifikasi, Siap, Disetujui, Lengkap (tanah) |
| `status/danger` | latar `#fbc6c6`, garis `#e31f26` | Cap Ditolak; banner galat |

Rasio kontras pasangan yang dipakai (rumus WCAG, dihitung 7 Des 2026):

| Pasangan | Rasio | Syarat | Hasil |
|---|---|---|---|
| `text/primary` di putih / `bg/subtle` | 14.35 / 13.40 | 4.5 | Lolos |
| `text/secondary` di putih / `bg/subtle` | 5.66 / 5.28 | 4.5 | Lolos |
| Putih di `action/primary` | 10.56 | 4.5 | Lolos |
| `text/link` di putih / `bg/subtle` | 4.88 / 4.56 | 4.5 | Lolos, tipis |
| Tautan di banner info: `action/primary` di `#ebf3f9` | 9.41 | 4.5 | Lolos (`text/link` di sini 4.35, tidak dipakai) |
| Teks cap `#2a2a2a` di latar netral / info / peringatan / sukses / galat | 13.40 / 12.80 / 12.55 / 11.25 / 9.57 | 4.5 | Lolos |
| Garis cap netral `#585e67` di `#f7f7f7` | 6.10 | 3.0 | Lolos |
| Garis cap peringatan `#585e67` di `#fff0b2` | 5.72 | 3.0 | Lolos |
| Garis cap sukses `#447a1f` di `#d6eac7` | 4.06 | 3.0 | Lolos |
| Garis cap galat `#e31f26` di `#fbc6c6` | 3.12 | 3.0 | Lolos, tipis |
| Pesan galat `#e31f26` di putih | 4.68 | 4.5 | Lolos, tipis |
| Garis kartu `border/subtle` di putih | 1.36 | tidak ada | Hanya pemisah; arti selalu dibawa teks |

Kuning `#fac200` tidak dipakai sebagai teks, ikon, atau garis (1.64 di putih). Pesan galat berwarna hanya di latar putih; di dalam kotak foto (`bg/subtle`) pesan memakai `text/primary` dengan ikon galat. Batang persen hijau `#22c55e` dan biru `#3b82f6` yang sekarang ditulis langsung di halaman Dokumen tidak dipakai lagi.

### 8.2 Tipografi

Plus Jakarta Sans; IBM Plex Mono untuk nomor.

| Elemen | Token | Ukuran / tinggi baris | Bobot |
|---|---|---|---|
| Judul halaman ("Data tanah", nama menu, "Periksa kembali usulan") | `type/h1` | 24 / 31 | 300 |
| "Pengusulan · tahap 2", "Tanah/Lahan 1", nama kelompok rincian | `type/h2` | 20 / 26 | 300 |
| Nomor dan judul bagian di USL-04/05, label kolom, nama menu di daftar, teks tombol | `type/h3` | 16 / 24 | 700 |
| Isian, isi banner, pernyataan | `type/body` | 16 / 26 | 450 |
| Teks bantuan, "dari Dapodik", label kotak foto, isi tabel USL-08 | `type/body-sm` | 14 / 20 | 450 |
| Teks cap | `type/caption` | 12 / 16 | 450, kapital, 0.05em |
| NPSN, kode rincian, nomor sertifikat, koordinat | `type/mono` | 14 / 20 | 500 |

Luas dan jarak memakai angka tabular dan satuan dengan spasi (`3.500 m²`, `1,2 km`).

### 8.3 Spasi & tata letak

- **Ponsel (360–767 px), prioritas.** Satu kolom, margin 16 px. Tombol utama lebar penuh dan menempel di bawah layar pada USL-04, USL-05, USL-06, USL-07 (`scroll-padding-bottom` supaya tidak menutupi elemen terfokus). Kotak foto 3 × 2, tiap kotak minimal 96 × 96 px.
- **Tablet (768–1023 px).** Satu kolom selebar 8 kolom grid.
- **Desktop (≥ 1024 px).** Sidebar + konten. Formulir selebar maks. 720 px, rata kiri. Kotak foto 6 × 1. USL-08 memakai lebar konten penuh untuk tabel.
- Jarak: label → input 8 px; antar kolom 24 px; antar bagian bernomor 32 px dengan garis `border/subtle`; antar panel tanah 16 px.
- Target sentuh ≥ 44 × 44 px. Baris menu di USL-03 seluruhnya bisa ditekan, tinggi minimal 64 px.

### 8.4 Radius, border, elevasi

| Elemen | Radius | Border | Bayangan |
|---|---|---|---|
| Kartu tahap, panel tanah, daftar menu | `radius/md` 4 px | 1 px `border/subtle` | tidak ada |
| Cap status | `radius/sm` 2 px | 1.5 px warna garis status | tidak ada |
| Kotak foto kosong | `radius/md` 4 px | 1.5 px putus-putus `border/strong` | tidak ada |
| Kotak foto terisi | `radius/md` 4 px | 1 px `border/subtle` | tidak ada |
| Banner | 4 px | garis kiri 4 px warna status | tidak ada |
| Pilihan jenis pembangunan dan tanah (kelompok radio) | 4 px luar | 1 px `border/subtle`; opsi terpilih garis kiri 4 px `action/primary` | tidak ada |
| Input, tombol, dialog | bawaan Auro | bawaan Auro | dialog: `elevation/modal` |

### 8.5 Spesifikasi elemen per state

**Baris tugas dan baris menu** (USL-01, USL-03)

| State | Tampilan |
|---|---|
| Default | Latar `bg/surface`, nama `type/h3`, keterangan `type/body-sm` `text/secondary`, cap, panah di ujung |
| Hover | Latar `bg/hover` |
| Fokus | `focus/ring` mengelilingi seluruh baris |
| Bisa direvisi | Garis kiri 4 px `border/strong`, cap Perlu revisi |
| Ada galat validasi | Baris tambahan: ikon segitiga-peringatan + kalimat galat `text/primary` |
| Terkunci | Ikon gembok, nama tetap `text/primary`, alasan `text/secondary`; tetap bisa dibuka untuk melihat |
| Memuat | `auro-skeleton` berbentuk baris yang sama |

**Kotak foto** (`PhotoSlot`)

| State | Tampilan |
|---|---|
| Kosong | Latar `bg/subtle`, garis putus `border/strong`, ikon kamera 24 px, nomor dan nama sisi + "Ambil" |
| Fokus | `focus/ring` |
| Mengunggah | Pratinjau diredupkan, teks "Mengunggah 62%", `aria-live="polite"` tiap 25% |
| Terisi | Pratinjau, nomor dan nama sisi, koordinat `type/mono` |
| Tanpa GPS (hanya foto lahan) | Pratinjau + cap `status/warning` "Tanpa GPS" |
| Gagal | Garis 2 px `#e31f26`, ikon galat, pesan `text/primary` di bawah kotak, Coba lagi |
| Terkunci | Pratinjau, tanpa aksi ubah; ketuk tetap membuka pratinjau besar |

Tiap kotak adalah `<button>` dengan nama aksesibel lengkap, mis. "Sisi 5, Plafon, belum ada foto, ambil foto" atau "Sisi 1, Depan, lihat foto". Kotak foto lahan (USL-02) tidak bernama sisi dan tetap bernomor.

**Unggah berkas** (`FileUpload` fondasi)

| State | Tampilan |
|---|---|
| Kosong | Keterangan jenis dan ukuran di atas tombol sekunder **Pilih berkas** |
| Mengunggah | Nama berkas + progres. Menggantikan lapisan penuh layar "Mohon tunggu, jangan tutup halaman ini" yang sekarang. |
| Terunggah | Nama berkas (tautan **Lihat**) · **Ganti** |
| Gagal, bisa diulang (jaringan, server) | Nama berkas + pesan + **Coba lagi** |
| Gagal, tidak bisa diulang (jenis, ukuran) | Pesan + **Ganti berkas** |
| Baca saja | Nama berkas (tautan) |

**Pilihan jenis pembangunan dan tanah:** `auro-radio` di dalam kelompok bergaris. Opsi terpilih ditandai titik radio, garis kiri 4 px, dan label 700. Opsi yang tidak bisa dipilih: `aria-disabled="true"`, alasan `text/secondary`, tautan tetap bisa ditekan.

**Tombol:** utama `auro-button` primary, tinggi 48 px; saat menyimpan atau mengirim label menjadi "Menyimpan…" / "Mengirim usulan…" + `auro-loader`, lebar tetap, `aria-busy="true"`. Sekunder: Batal, Pilih berkas, Ganti, Pilih di peta. Konfirmasi simpan, simpan revisi, dan hapus foto memakai `auro-dialog`.

**Garis tahap verval** (`ReviewTrack`): `<ol>` vertikal. Selesai: ikon cek-lingkar `status-success` + teks. Berjalan: ikon jam `action/primary` + teks 700 + `aria-current="step"`. Belum: ikon lingkar-kosong `border/strong` + teks `text/secondary`. Garis penghubung 2 px `border/subtle`.

### 8.6 Ikon

`auro-icon` dengan `@alaskaairux/icons`, 16/20/24 px (fondasi §9.7). Dipakai: kamera, unggah, dokumen, peta-penanda, gembok, cek, cek-lingkar, jam, lingkar-kosong, lingkar-silang, segitiga-peringatan, lingkar-info, panah-kanan, dokumen-ubah. Ketersediaan tiap ikon dicek saat mockup (≈). Halaman yang berjalan memakai lucide-react; tidak dicampur.

### 8.7 Gerak

`motion/fast` untuk hover dan tekan; `motion/base` untuk membuka panel tanah dan bagian bangunan di USL-04. Efek gelembung dan sudut beranimasi pada foto lahan yang sekarang ada tidak dipakai. Progres unggah tetap bergerak walau `prefers-reduced-motion` aktif; yang lain berdurasi 0.

### 8.8 Yang sengaja tidak dipakai

Banner sambutan bergambar di beranda, empat kartu statistik, batang persen "Tingkat Kesiapan" dan "Capaian Verifikasi", batang berwarna di latar baris kelompok, tabel berkolom ikon tanpa teks, latar biru sebagai satu-satunya penanda baris revisi, lapisan penuh layar saat mengunggah, dan toast sebagai tempat pesan galat.

### 8.9 Komponen

Dari fondasi §9.6: TaskList, StatusStamp, LockedAction, FileUpload, PhotoCapture, Banner (`auro-alert` ≈), Button, TextField (`auro-input`), Select dan Combobox, Radio dan Checkbox, Datepicker, Accordion, Modal (`auro-dialog`), Toast (hanya untuk "tersimpan"), Skeleton, DataTable (`auro-table`). Dari fitur 01: `CheckAnswers`.

Usulan untuk dipindah ke fondasi bila disetujui:

| Usulan | Isi | Catatan |
|---|---|---|
| `PhotoSlot` / `PhotoSlotGroup` | Kotak foto bernomor, bisa diberi nama dan petunjuk per kotak, dengan state §8.5 | Membungkus PhotoCapture. Bisa dipakai lagi di laporan berkala (S-09). |
| `ReviewTrack` | Garis tahap pemeriksaan berurutan | Dipakai juga untuk adendum dan LPJ. |
| `DapodikField` | Nilai baca saja + keterangan "dari Dapodik" | Menyeragamkan data yang tidak bisa diubah di Revit. |
| `MapPointPicker` | Peta satu penanda + kolom lintang/bujur | Pemilih peta sudah ada di kode; yang ditambah kolom ketik. |
| Cap "Tersimpan", "Belum diisi", "Perlu revisi" | Tambahan untuk §8.1 dan §8.6 fondasi | — |
| Kode kunci §7.3 | Tambahan untuk §8.4 fondasi | — |
| Tahap "Pengusulan" di kartu tahap | Tahap sebelum Persiapan | Fondasi §8.6 belum punya cap untuk fase A. |
| Layar `USL-00` – `USL-10` | Tambahan untuk screen inventory §7 fondasi | — |

## 9. Pertanyaan terbuka

Tiga pertanyaan v0.2 sudah dijawab (§2.3): longlist sama dengan peran `sekolahpilih` tanpa perangkingan dinas; enam foto wajib dan bernama sisi; sekolah di luar longlist ditolak saat masuk.

1. **Nama dan petunjuk enam sisi** (§7.1): apakah Depan, Belakang, Kiri, Kanan, Plafon, Lantai sudah sesuai juknis, atau direktorat punya daftar sendiri?
2. **Peran dinas sesudah perangkingan dihapus:** desain ini tetap menampilkan "Verifikasi dinas" karena `hasVervalDinas` masih ada. Apakah dinas masih memverifikasi, atau usulan langsung ke pusat? Bila langsung, langkah dan kolom Dinas di USL-08 dihapus.
3. **Perubahan yang diminta dari BE:**
   (a) `GET /api/sso` menolak sekolah di luar longlist tanpa memberi token, dengan kode galat, nama sekolah, NPSN, dan nama dinas (K3);
   (b) simpan rehabilitasi dan kirim usulan menolak bila foto kurang dari enam (K2);
   (c) kode kunci per menu (§7.3);
   (d) ID menu pada tiap kalimat di `validation/errors`;
   (e) siapa yang menolak dan alasannya untuk status `Tolak`;
   (f) tanggal kirim usulan.
4. **Menu rehabilitasi yang sudah tersimpan dengan kurang dari enam foto** sebelum aturan K2 berlaku: dibiarkan, atau kembali berstatus belum lengkap? Usul: kembali belum lengkap selama usulan belum dikirim; yang sudah terkirim dibiarkan.
5. **Lima status tanah** (Milik, Hak Guna Pakai, Sewa, Hibah, Bukan Milik): apakah "Sewa" dan "Bukan Milik" boleh dipakai untuk pembangunan asalkan ada sertifikat? Dokumen apa yang diunggah untuk "Hibah" yang belum bersertifikat?
6. **Jarak tanah** (`validJarak`): berapa batasnya, dan apakah BE menolak simpan atau hanya menandai?
7. **Update data dari Dapodik:** apakah akan ada endpoint tarik ulang? Bila ya, tombolnya kembali ke USL-02 dan USL-05.
8. **Batalkan kirim:** apakah sekolah boleh menarik kembali usulan yang sudah dikirim sebelum diverifikasi?
9. **Kode galat fitur 01.** AUTH-04 punya `SSO_SEKOLAH_TIDAK_TERDAFTAR` ("belum terdaftar di Revit untuk tahun program"). Usul: diganti `SSO_TIDAK_MASUK_LONGLIST` dengan teks USL-00, supaya hanya ada satu halaman untuk kasus ini. Fitur 01 belum diubah.
10. **Tenggat kirim:** kode tidak punya tanggal tutup pengusulan, hanya tahap. Apakah ada tanggal yang perlu ditampilkan?
11. **Revisi sekali simpan:** bila sekolah salah lagi saat revisi, siapa yang membuka kunci? (fondasi A-03 "Buka kunci" baru untuk fase pelaksanaan)
12. **Revisi data tanah:** permintaan revisi di kode menunjuk rincian menu. Apakah tanah bisa diminta direvisi sendiri?
13. **Kepala lembaga PAUD/Kesetaraan:** label "sekolah" menjadi "lembaga" (fondasi §16 butir 6); apakah daftar ruang dan bangunan mereka tersedia dengan bentuk yang sama?

## 10. Tugas uji pengguna

Prototipe klik, diuji di ponsel Android. 5 kepala sekolah per putaran dari minimal dua jenjang; sebaiknya yang pernah memakai halaman sekarang, supaya bisa dibandingkan. Tugas 4 dilakukan di ruang kelas sungguhan.

| # | Tugas | Yang diamati | Metrik |
|---|---|---|---|
| 1 | "Sekolah Anda diminta dinas melengkapi usulan di Revit. Cari tahu apa saja yang harus Anda isi." | Memahami beranda dan urutan tanah → menu → kirim | Menyebut tiga langkah; waktu; SEQ 1–7 |
| 2 | "Lengkapi data Tanah/Lahan 2 dengan sertifikat ini." (satu kali dengan berkas 8 MB) | Ubah, status tanah, unggah, pesan ukuran | Berhasil; jumlah galat; memahami pesan |
| 3 | "Ruang UKS akan dibangun di lahan kosong sebelah kantor. Isi menunya." | Jenis pembangunan, reaksi terhadap tanah yang belum bisa dipilih | Berhasil tanpa bantuan; salah pilih jenis |
| 4 | "Ambil foto ruang perpustakaan untuk usulan rehabilitasi." | Enam sisi bernama, petunjuk sisi, izin lokasi, ambil ulang | Sisi yang salah difoto; jumlah foto ditolak; waktu sampai enam sisi lengkap |
| 5 | "Kirim usulan Anda." lalu "Apakah dinas sudah bisa melihat usulan Anda?" (ditanyakan sebelum dan sesudah kirim) | Beda tersimpan dan dikirim | Jawaban benar di kedua titik |
| 6 | "Ada menu yang diminta direvisi. Cari tahu yang mana, mengapa, dan perbaiki." | USL-08, USL-09, pemahaman "terkunci permanen" | Menemukan alasan; menyebut akibat simpan revisi |

Tambahan satu sesi singkat untuk USL-00 dengan 3 kepala sekolah: "Apa arti halaman ini, dan apa yang akan Anda lakukan?" Yang diamati: apakah mereka mengira akun SSO-nya rusak.

Temuan dicatat dengan keparahan Kritis/Mayor/Minor/Kosmetik dan ID layar. Etika dan persetujuan mengikuti fondasi §14.

## 11. Checklist

| Item | Status |
|---|---|
| Sepuluh butir permintaan terpetakan ke layar (§1, §5) | ✔ |
| Alur berjalan di `revit-fe-react` dibaca dan dicatat (§2.2); tiap layar menyebut asalnya (§5) | ✔, hanya FE; `revit-be` belum dibaca |
| Aturan yang berjalan dipertahankan: PeranId, `flagSekolah`, tahap, 5 status tanah, 3 jenis pembangunan, ruang Dapodik, Form Evaluasi PDF, foto ber-GPS, simpan dengan konfirmasi, kirim sekali, revisi sekali simpan | ✔ |
| Tiga keputusan 7 Des 2026 diterapkan: tanpa pemeringkatan, enam foto wajib bernama sisi, ditolak saat masuk (§2.3) | ✔ |
| Tidak ada layar yang butuh endpoint baru; perubahan perilaku BE didaftar (§7.5, §9 butir 3) | ✔ |
| Flow punya jalur gagal: tidak masuk longlist, tahap berbeda, gagal memuat, izin lokasi ditolak, lokasi gagal, foto tanpa GPS, unggah gagal, kirim ditolak server, tenggat revisi lewat (§4) | ✔ |
| Semua layar punya state memuat, kosong, galat, sukses, terkunci (§5) | ✔ |
| Satu tombol utama per layar | ✔ |
| Kontras dihitung; pasangan tipis punya aturan pakai (§8.1) | ✔ |
| Token dan komponen dari fondasi; yang baru ditandai usulan (§8.9) | ✔ |
| Status tidak hanya lewat warna; "Tersimpan" dibedakan dari "Terverifikasi" | ✔ |
| Target sentuh ≥ 44 px; unggah dan titik peta punya padanan tanpa seret | ✔ |
| Tanpa banner sambutan, kartu statistik hias, emoji ikon, copy promosi, lorem ipsum; data contoh fiktif | ✔ |
| Referensi diverifikasi dengan tanggal (§2.1) | ✔ sebagian: juknis 2027 belum ditemukan |
| Kontrak komponen Auro (`auro-accordion`, `auro-combobox`, `auro-radio`, `auro-dialog`) dibaca di dokumentasinya | Belum |
| Fondasi diperbarui dengan usulan §8.9 | Belum: menunggu persetujuan |
| Mockup high-fi dan prototipe | Belum: langkah berikutnya |
