# Fitur 01: Masuk, Registrasi Dinas, Lupa Password, SSO Dapodik

> **Status:** draf desain v0.2 (2026-12-07; §8 disesuaikan dengan fondasi v0.2 berbasis Auro) · **Fondasi:** `00-fondasi.md` (token, komponen, aturan teks) · **Rujukan PRD:** §6 (SSO kepala sekolah), §10.1 butir 5–7, §15 Keamanan/Sesi/Data pribadi, §16.2
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. ID layar memakai prefiks `AUTH-`.

## 1. Ruang lingkup & peran

| Jalur | Siapa | Cara masuk |
|---|---|---|
| **SSO Dapodik** | Kepala sekolah/lembaga (peran Sekolah) | Akun SSO Dapodik milik kepala sekolah. Revit tidak menyimpan password-nya. |
| **Email + password** | Dinas pendidikan (Admin/Bidang Dinas), BPMP, direktorat (PPK, Admin, Teknis, Koordinator, Fasilitator), keuangan, KPA, Bendahara, PTN | Akun Revit. Dinas mendaftar sendiri; peran lain dibuat oleh atasan dalam hierarki [PRD §10.1 butir 6]. |
| **Registrasi** | Hanya dinas pendidikan provinsi dan kab/kota | Formulir pengajuan → verifikasi email → verifikasi pemeriksa → akun aktif. |
| **Lupa password** | Hanya pemilik akun email + password | Tautan atur ulang lewat email. Kepala sekolah diarahkan ke SSO Dapodik. |

Di luar cakupan fitur ini: pembuatan akun pusat/fasilitator oleh admin (masuk fitur Admin), pengelolaan profil setelah masuk.

**Catatan penamaan:** PRD menyebut "SSO Datadik" (layanan teknisnya di domain `sso.datadik…`). Di UI dipakai **"SSO Dapodik"** karena itu nama yang dikenal kepala sekolah dan operator. Di kode dan dokumen teknis tetap boleh "SSO Datadik".

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-07. Referensi umum (WCAG 2.2, identitas visual) ada di `00-fondasi.md` §3.

| Sumber | Versi | Yang dipakai |
|---|---|---|
| [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) | Final, Juli 2025 | Aturan password: panjang minimum, tanpa aturan komposisi, blocklist, boleh tempel & pengelola password, tombol tampilkan, tanpa ganti berkala, rate limiting. |
| WCAG 2.2 SC 3.3.8 *Accessible Authentication (Minimum)* | Rekomendasi W3C | Tidak ada tes kognitif (teka-teki CAPTCHA, mengingat ulang) tanpa alternatif; paste dan autofill tidak diblokir. |
| WCAG 2.2 SC 3.3.7 *Redundant Entry* | Rekomendasi W3C | Data registrasi tidak diminta dua kali (konfirmasi email/password tidak dipakai; diganti tombol tampilkan). |
| Ekosistem SSO Dapodik (artikel panduan pengguna 2026, perlu dikonfirmasi ke Pusdatin) | 2026 | SSO Dapodik dipakai lintas layanan Kemendikdasmen, memakai 2FA Google Authenticator, dan reset password umumnya lewat operator sekolah. Ini menentukan teks bantuan di AUTH-05 dan AUTH-07. |
| GOV.UK Design System (pola *Create accounts*, *Confirm an email address*, *Check answers*) | GOV.UK Frontend v5 | Pola: halaman "periksa jawaban" sebelum kirim pengajuan, dan halaman "cek email Anda" dengan opsi kirim ulang. |

## 3. Keputusan desain (dan alasannya)

1. **Satu halaman masuk, dua jalur, dipisah dengan pilihan "Masuk sebagai".** Kepala sekolah adalah pengguna terbanyak, jadi jalur **Sekolah** terbuka sebagai bawaan. Pilihan terakhir diingat di perangkat (localStorage, dibungkus try/catch). Setiap jalur punya satu tombol utama, jadi aturan "satu primary per layar" tetap terjaga.
2. **Kepala sekolah tidak pernah melihat kolom password Revit.** Ini mencegah mereka mencoba NPSN sebagai password (kebiasaan dari revitsd-pro, [PRD §16.2]).
3. **Password mengikuti NIST 800-63B-4, bukan aturan "huruf besar + angka + simbol".** Usulan (≈): akun dinas/pusat memakai password + **OTP email saat masuk dari perangkat baru**, sehingga minimum 8 karakter. Bila OTP tidak jadi dipakai, minimum naik menjadi 15 karakter (lihat §9 butir 1).
4. **Tanpa teka-teki CAPTCHA.** Perlindungan memakai rate limiting di BE ditambah tantangan tak terlihat (≈ mis. Turnstile mode non-interaktif) yang hanya muncul setelah beberapa kali gagal. Memenuhi [PRD §16.2 "login tanpa captcha" tidak diulang] tanpa melanggar WCAG 3.3.8.
5. **Pesan tidak membocorkan keberadaan akun.** Login gagal dan lupa password memakai pesan yang sama apa pun penyebabnya.
6. **Peran dinas tidak dipilih bebas oleh pendaftar.** Pendaftar mengisi instansi dan bidang yang ditangani sebagai *pengajuan*; pemeriksa menetapkan peran akhir [PRD §10.1 butir 6: `PeranId` dari klien tidak dipercaya].

## 4. User flow

### 4.1 Masuk (email + password)

```mermaid
flowchart TD
  E0[Titik masuk: buka revit…go.id / tautan dari email / sesi habis] --> L[⬚ AUTH-01 Masuk, tab Dinas & Pusat]
  L --> V{Validasi isian di klien}
  V -->|kosong / format email salah| L
  V --> S[Kirim]
  S -->|kredensial salah| G1[⚠ Pesan umum: email atau password tidak cocok]
  G1 -->|gagal ke-5| C[⚠ Tantangan tak terlihat diaktifkan]
  G1 -->|batas tercapai| K[⚠ AUTH-09 Dikunci sementara, coba lagi pukul …]
  S -->|akun menunggu verifikasi| P[⚠ Info: pengajuan masih diperiksa + cek status]
  S -->|akun ditolak / nonaktif| N[⚠ Info: akun tidak aktif + kontak]
  S -->|perangkat baru ≈| O[⬚ AUTH-02 Masukkan kode dari email]
  O -->|kode salah / kedaluwarsa| O
  O --> H[Beranda sesuai peran]
  S -->|perangkat dikenal| H
  S -->|server/jaringan galat| X[⚠ Banner galat + Coba lagi, isian tetap]
```

### 4.2 Masuk dengan SSO Dapodik (kepala sekolah)

```mermaid
flowchart TD
  L[⬚ AUTH-01 tab Sekolah] --> B[Tombol Masuk dengan SSO Dapodik]
  B --> R[Pindah ke halaman SSO Dapodik: username, password, kode Google Authenticator]
  R -->|batal di SSO| L1[⚠ Kembali ke AUTH-01: Anda membatalkan masuk]
  R -->|SSO tidak merespons| L2[⚠ AUTH-01 + banner: layanan SSO Dapodik sedang bermasalah]
  R --> CB[⬚ AUTH-03 Memproses masuk…]
  CB --> Q{Hasil pemeriksaan Revit}
  Q -->|kepala sekolah aktif + sekolah ada di Revit| H[Beranda sekolah]
  Q -->|akun operator/guru, bukan kepala sekolah| E1[⚠ AUTH-04 Hanya kepala sekolah yang bisa masuk]
  Q -->|sekolah tidak ada di data Revit tahun ini| E2[⚠ AUTH-04 Sekolah Anda belum terdaftar di Revit]
  Q -->|kepala sekolah tercatat berbeda / baru berganti| E3[⚠ AUTH-04 Data kepala sekolah belum sesuai]
  Q -->|state/token tidak valid, kedaluwarsa| E4[⚠ AUTH-04 Sesi masuk kedaluwarsa, ulangi]
```

### 4.3 Registrasi dinas

```mermaid
flowchart TD
  L[⬚ AUTH-01 tab Dinas & Pusat] --> R0[Tautan: Dinas pendidikan belum punya akun? Ajukan akun]
  R0 --> R1[⬚ AUTH-05a Sebelum mulai: syarat + siapa yang boleh mendaftar]
  R1 --> R2[⬚ AUTH-05b Instansi: jenis dinas, provinsi, kab/kota]
  R2 -->|sudah ada Admin Dinas untuk instansi ini ≈| W[⚠ Info: akun Anda sebaiknya dibuat oleh Admin Dinas + nama kontaknya disamarkan]
  R2 --> R3[⬚ AUTH-05c Data diri: nama, NIP, jabatan, email dinas, nomor ponsel]
  R3 --> R4[⬚ AUTH-05d Bidang yang ditangani + surat tugas PDF]
  R4 --> R5[⬚ AUTH-05e Buat password]
  R5 --> R6[⬚ AUTH-05f Periksa kembali isian → Ajukan]
  R6 -->|email sudah terdaftar| X1[⚠ Pesan umum + tautan masuk/lupa password]
  R6 --> R7[⬚ AUTH-06 Cek email Anda → klik tautan konfirmasi]
  R7 -->|tautan kedaluwarsa| R7b[⚠ Kirim ulang tautan]
  R7 --> R8[⬚ AUTH-06b Email terkonfirmasi, pengajuan menunggu pemeriksaan]
  R8 --> V{Pemeriksa ≈ Admin Direktorat / Admin All}
  V -->|disetujui + peran ditetapkan| A[Email: akun aktif → AUTH-01]
  V -->|perlu perbaikan| F[Email: tautan perbaiki pengajuan → AUTH-05 terisi]
  V -->|ditolak| T[Email: alasan penolakan]
```

### 4.4 Lupa password

```mermaid
flowchart TD
  L[⬚ AUTH-01] --> F0[Tautan Lupa password?]
  F0 --> F1[⬚ AUTH-07 Masukkan email akun]
  F1 -.->|Kotak info| SS[Kepala sekolah? Password diatur di SSO Dapodik / operator sekolah]
  F1 --> F2[⬚ AUTH-07b Pesan umum: Jika email terdaftar, tautan sudah dikirim]
  F2 -->|tidak menerima| F2b[Kirim ulang setelah 60 detik + cek folder spam]
  F2 --> F3[Klik tautan di email: berlaku 30 menit, sekali pakai ≈]
  F3 -->|kedaluwarsa / sudah dipakai| F4[⚠ AUTH-08b Tautan tidak berlaku → minta tautan baru]
  F3 --> F5[⬚ AUTH-08 Buat password baru]
  F5 -->|ada di daftar password umum/bocor| F5
  F5 --> F6[⬚ AUTH-08c Berhasil. Semua sesi lain sudah dikeluarkan → Masuk]
```

## 5. Daftar layar

| ID | Layar | State wajib | PRD/standar |
|---|---|---|---|
| AUTH-01 | Masuk (tab Sekolah / Dinas & Pusat) | default per tab, galat validasi, kredensial salah, memuat, sesi habis (pesan), keluar berhasil (pesan), banner gangguan SSO, banner pemeliharaan | §15 Sesi |
| AUTH-02 | Kode verifikasi email (perangkat baru) ≈ | menunggu, salah, kedaluwarsa, kirim ulang (hitung mundur), berhasil | NIST MFA |
| AUTH-03 | Memproses masuk SSO (callback) | memuat (maks. ±10 dtk), lalu alihkan | §6 |
| AUTH-04 | Tidak dapat masuk lewat SSO | bukan kepala sekolah, sekolah tidak terdaftar, data kepsek belum sesuai, sesi masuk kedaluwarsa | §6, §8 adendum kepsek |
| AUTH-05a–f | Registrasi dinas (6 langkah) | per langkah: default, galat validasi, simpan otomatis draf; 05b: instansi sudah punya admin; 05d: unggah gagal/terlalu besar; 05f: email sudah terdaftar | §10.1 butir 6 |
| AUTH-06 | Cek email Anda (konfirmasi registrasi) | terkirim, kirim ulang, tautan kedaluwarsa, terkonfirmasi (06b) | — |
| AUTH-06c | Status pengajuan (dari tautan di email) | menunggu, perlu perbaikan, disetujui, ditolak | — |
| AUTH-07 | Lupa password: masukkan email | default, galat format, terkirim (07b) | NIST |
| AUTH-08 | Buat password baru | default, password terlalu pendek, masuk blocklist, berhasil (08c), tautan tidak berlaku (08b) | NIST |
| AUTH-09 | Dikunci sementara | waktu buka kunci, tautan lupa password | NIST rate limiting |

## 6. Wireframe

### 6.1 AUTH-01 Masuk, desktop 1440 px

Tata letak dua kolom yang tidak simetris: kolom kiri sempit berisi identitas dan penjelasan singkat (bukan hero promosi), kolom kanan berisi formulir. Latar `bg/page` (putih), formulir di `bg/surface` dengan border, tanpa bayangan.

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ [Logo Tut Wuri Handayani] Kementerian Pendidikan Dasar dan Menengah          │
├───────────────────────────────┬──────────────────────────────────────────────┤
│                               │  Masuk ke Revit                    (h1)      │
│  Revit                (h2)    │                                              │
│  Revitalisasi Satuan          │  Masuk sebagai                               │
│  Pendidikan                   │  ┌──────────────┬────────────────────┐       │
│                               │  │▌Sekolah      │ Dinas & Pusat      │       │
│  Dipakai untuk seleksi,       │  └──────────────┴────────────────────┘       │
│  pelaksanaan, dan pertanggung-│                                              │
│  jawaban bantuan revitalisasi │  Kepala sekolah atau kepala lembaga masuk    │
│  sarana prasarana.            │  memakai akun SSO Dapodik.                   │
│                               │                                              │
│  Butuh bantuan?               │  [ Masuk dengan SSO Dapodik  → ]  (primary)  │
│  Panduan masuk · Helpdesk     │                                              │
│                               │  Tidak bisa masuk SSO Dapodik?               │
│                               │  Hubungi operator sekolah untuk mengatur     │
│                               │  ulang password atau kode autentikator.      │
├───────────────────────────────┴──────────────────────────────────────────────┤
│ © Kemendikdasmen · Kebijakan privasi · Status layanan                        │
└──────────────────────────────────────────────────────────────────────────────┘
```

Tab **Dinas & Pusat**:

```
│  Masuk sebagai  [ Sekolah | ▌Dinas & Pusat ]                │
│                                                             │
│  Email                                                      │
│  [ nama@disdik.gunungkidulkab.go.id            ]            │
│                                                             │
│  Password                               [Tampilkan]         │
│  [ ••••••••••                                   ]           │
│                                     Lupa password?          │
│                                                             │
│  [ Masuk ]  (primary, lebar penuh kolom)                    │
│  ─────────────────────────────────────────────────          │
│  Dinas pendidikan belum punya akun?                         │
│  Ajukan akun dinas →   (tertiary)                           │
│                                                             │
│  Akun direktorat, fasilitator, dan keuangan dibuat oleh     │
│  admin direktorat. Hubungi admin Anda.                      │
```

### 6.2 AUTH-01 Masuk, mobile 360 px

```
┌──────────────────────────────┐
│ [Logo] Kemendikdasmen        │
├──────────────────────────────┤
│ Masuk ke Revit               │
│ Revitalisasi Satuan          │
│ Pendidikan                   │
│                              │
│ Masuk sebagai                │
│ [▌Sekolah | Dinas & Pusat ]  │
│                              │
│ Kepala sekolah atau kepala   │
│ lembaga masuk memakai akun   │
│ SSO Dapodik.                 │
│                              │
│ [ Masuk dengan SSO Dapodik ] │
│                              │
│ Tidak bisa masuk SSO?        │
│ Hubungi operator sekolah.    │
│                              │
│ Panduan masuk · Helpdesk     │
└──────────────────────────────┘
```

Kolom identitas desktop menjadi dua baris di atas formulir; tidak ada gambar latar.

### 6.3 Pesan di AUTH-01 (banner di atas formulir)

| Kondisi | Jenis banner | Teks |
|---|---|---|
| Kredensial salah | galat | Email atau password tidak cocok. Periksa lagi, atau atur ulang password. |
| Sesi habis | info | Sesi Anda berakhir karena tidak ada aktivitas. Silakan masuk lagi. |
| Keluar berhasil | info | Anda sudah keluar dari Revit. |
| Batal di SSO | info | Anda membatalkan masuk lewat SSO Dapodik. |
| SSO bermasalah | peringatan | Layanan SSO Dapodik sedang tidak dapat dihubungi. Coba lagi beberapa saat lagi. |
| Akun menunggu verifikasi | info | Pengajuan akun Anda masih diperiksa. Kami akan mengirim email saat akun aktif. [Cek status] |
| Akun tidak aktif | galat | Akun ini tidak aktif. Hubungi admin direktorat atau helpdesk. |
| Pemeliharaan terjadwal | peringatan | Revit akan dalam pemeliharaan pada 14 Mar 2027 pukul 22.00–24.00 WIB. |

Catatan: "akun menunggu verifikasi" dan "akun tidak aktif" hanya ditampilkan **setelah** password benar, sehingga tidak membocorkan keberadaan akun.

### 6.4 AUTH-04 Tidak dapat masuk lewat SSO

```
┌ Anda belum bisa masuk ke Revit ─────────────────────────────────┐
│ Akun SSO Dapodik yang Anda pakai terdaftar sebagai operator     │
│ sekolah di SDN 2 Wonosari, bukan kepala sekolah.                │
│                                                                 │
│ Yang bisa Anda lakukan                                          │
│ 1. Keluar dari SSO Dapodik, lalu masuk dengan akun kepala       │
│    sekolah.                                                     │
│ 2. Bila Anda kepala sekolah tetapi akun belum sesuai, minta     │
│    operator sekolah memperbarui data PTK di Dapodik, lalu       │
│    tunggu sinkronisasi.                                         │
│                                                                 │
│ [ Keluar dari SSO dan coba lagi ]   Hubungi helpdesk            │
│ Kode rujukan: SSO-ROLE-7F3A (sebutkan saat menghubungi helpdesk)│
└─────────────────────────────────────────────────────────────────┘
```

Varian teks per penyebab:

| Penyebab (kode BE) | Kalimat utama | Langkah |
|---|---|---|
| `SSO_BUKAN_KEPSEK` | Akun ini terdaftar sebagai {peran PTK}, bukan kepala sekolah. | Masuk dengan akun kepala sekolah; minta operator memperbarui data PTK. |
| `SSO_SEKOLAH_TIDAK_TERDAFTAR` | {Nama sekolah} belum terdaftar di Revit untuk tahun program {tahun}. | Bila sekolah diusulkan dinas, hubungi dinas pendidikan setempat. |
| `SSO_KEPSEK_BELUM_SESUAI` | Data kepala sekolah di Revit berbeda dengan data Dapodik. | Bila kepala sekolah baru berganti, ajukan pergantian kepala sekolah lewat dinas/fasilitator (≈ fase F adendum kepsek). |
| `SSO_SESI_KEDALUWARSA` | Proses masuk terlalu lama atau tidak valid. | Ulangi masuk. |

Kode rujukan (acak, bukan data pribadi) dicatat di log BE agar helpdesk bisa menelusuri.

### 6.5 AUTH-05 Registrasi dinas (desktop, satu langkah per halaman)

Pola satu topik per halaman, dengan indikator langkah teks ("Langkah 3 dari 6"), bukan progress bar dekoratif. Draf tersimpan otomatis di perangkat (bukan di server) sampai diajukan.

**05a Sebelum mulai**
```
Ajukan akun dinas pendidikan
Formulir ini untuk pegawai dinas pendidikan provinsi atau kabupaten/kota.
Siapkan:
• Email dinas yang aktif (disarankan berdomain .go.id)
• NIP
• Surat tugas atau surat penunjukan dari Kepala Dinas (PDF, maks. 2 MB)
Pengajuan diperiksa oleh Kemendikdasmen. Anda akan menerima email hasilnya.
[ Mulai ]
```

**05b Instansi**
```
Langkah 1 dari 5 · Instansi
Jenis dinas         (•) Dinas Pendidikan Provinsi  ( ) Dinas Pendidikan Kab/Kota
Provinsi            [ Daerah Istimewa Yogyakarta      ▾ ]  (combobox cari)
Kabupaten/Kota      [ Kabupaten Gunungkidul           ▾ ]  (muncul bila Kab/Kota)
[ Lanjut ]   Kembali
```

**05c Data diri**
```
Nama lengkap sesuai SK      [                              ]
NIP                         [ 19790312 200501 1 004        ]  (mono, 18 digit, spasi otomatis)
Jabatan                     [ Kepala Seksi Sarana Prasarana ]
Email dinas                 [                              ]
  Kami akan mengirim tautan konfirmasi ke email ini.
Nomor ponsel (WhatsApp)     [ 0812 3456 7890               ]
```

**05d Bidang yang ditangani** (pilihan disaring otomatis menurut aturan jenjang–wilayah [PRD §3.2]: kab/kota → SD, SMP, PAUD, Kesetaraan; provinsi → SMA, SMK, SLB; pengecualian Papua dan DKI dari satu sumber aturan BE)
```
Bidang yang Anda tangani (boleh lebih dari satu)
[x] SD   [ ] SMP   [ ] PAUD   [ ] Kesetaraan
Bidang final ditetapkan oleh pemeriksa sesuai surat tugas.

Surat tugas / penunjukan
[ Pilih berkas PDF ]  surat-tugas-revit.pdf · 412 KB · [Ganti] [Hapus]
```

**05e Buat password**
```
Password
[ ••••••••••••••              ] [Tampilkan]
Minimal 8 karakter (≈; 15 bila OTP tidak dipakai). Boleh berupa kalimat,
mis. "atap sekolah kami bocor". Hindari password yang pernah Anda pakai
di layanan lain.
```
Tidak ada kolom "ulangi password" (diganti tombol Tampilkan, WCAG 3.3.7). Tidak ada meter kekuatan berwarna; validasi blocklist dilakukan saat kirim dan diberi alasan.

**05f Periksa kembali**
Daftar ringkasan per bagian dengan tautan **Ubah** di tiap baris (pola GOV.UK *Check answers*), pernyataan "Data yang saya isi benar dan saya pegawai instansi tersebut", lalu tombol **Ajukan akun**.

### 6.6 AUTH-07/08 Lupa password

```
Atur ulang password
Masukkan email akun Revit Anda. Kami akan mengirim tautan untuk membuat
password baru.
Email  [                                  ]
[ Kirim tautan ]     Kembali ke halaman masuk

┌ Info ─────────────────────────────────────────────────────────┐
│ Kepala sekolah? Password Anda diatur di SSO Dapodik, bukan di  │
│ Revit. Minta bantuan operator sekolah.                         │
└───────────────────────────────────────────────────────────────┘
```

Sesudah kirim (AUTH-07b), selalu tampil teks yang sama:
> Jika **{email yang diisi}** terdaftar, kami sudah mengirim tautan atur ulang. Tautan berlaku 30 menit. Tidak menerima email? Periksa folder spam, atau [Kirim ulang] (aktif setelah 60 detik).

AUTH-08 Buat password baru: satu kolom password + Tampilkan + aturan yang sama dengan 05e → **Simpan password baru**. Sesudah berhasil (08c): "Password Anda sudah diganti. Kami telah mengeluarkan akun ini dari semua perangkat lain." + **Masuk**. Email pemberitahuan "password Anda baru saja diganti" dikirim ke pemilik.

## 7. Aturan & teks khusus fitur

### 7.1 Validasi isian

| Kolom | Aturan | Pesan galat |
|---|---|---|
| Email (masuk) | wajib, format email | Masukkan email dengan format nama@domain, mis. nama@disdik.go.id |
| Password (masuk) | wajib | Masukkan password |
| Email (registrasi) | wajib, format; peringatan lunak bila bukan `.go.id` | Disarankan memakai email dinas berdomain .go.id agar pemeriksaan lebih cepat. (peringatan, bukan galat) |
| NIP | 18 digit angka | NIP terdiri dari 18 angka |
| Nomor ponsel | 10–13 digit diawali 08 atau +62 | Masukkan nomor ponsel yang diawali 08, mis. 0812 3456 7890 |
| Bidang | minimal satu | Pilih minimal satu bidang yang Anda tangani |
| Surat tugas | PDF, ≤ 2 MB (dari konfigurasi) | Berkas harus PDF dan maksimal 2 MB. Berkas Anda {ukuran}. |
| Password baru | ≥ 8 (≈) dan ≤ 64 karakter, bukan di blocklist, tanpa aturan komposisi | Password terlalu pendek, minimal 8 karakter. / Password ini terlalu umum atau pernah bocor. Pilih yang lain. |

Validasi tampil saat kirim (bukan saat mengetik), ringkasan galat di atas formulir dengan tautan ke kolom bermasalah, fokus pindah ke ringkasan.

### 7.2 Atribut formulir (penting untuk pengelola password & aksesibilitas)

| Kolom | `autocomplete` | `type` / `inputmode` |
|---|---|---|
| Email masuk | `username` | `email` |
| Password masuk | `current-password` | `password` |
| Password baru (registrasi, atur ulang) | `new-password` | `password` |
| Kode OTP | `one-time-code` | `text`, `inputmode="numeric"` |
| Nama | `name` | `text` |
| Nomor ponsel | `tel` | `tel` |
| Jabatan | `organization-title` | `text` |

Paste tidak pernah diblokir. Tombol **Tampilkan/Sembunyikan** adalah tombol nyata dengan `aria-pressed` dan label teks, bukan hanya ikon mata.

### 7.3 Sesi & keamanan yang terlihat pengguna

- Peringatan 2 menit sebelum sesi habis dengan **Tetap masuk** (WCAG 2.2.1); draf registrasi tidak hilang.
- **Keluar** mematikan refresh token di server [PRD §15 Sesi], lalu ke AUTH-01 dengan banner "Anda sudah keluar".
- Keluar dari Revit **tidak** mengeluarkan dari SSO Dapodik; AUTH-04 menyediakan tombol "Keluar dari SSO dan coba lagi" untuk kasus salah akun (≈ tergantung dukungan logout SSO).
- Tidak ada "Ingat saya" di versi pertama (≈) karena perangkat sekolah sering dipakai bersama.

### 7.4 Nada teks

Sapaan "Anda", kalimat pendek, menyebut langkah berikutnya. Hindari istilah teknis (token, callback, 401). Tidak ada kalimat promosi di halaman masuk.

## 8. Design system yang dipakai

Nilai di bawah sama dengan `00-fondasi.md` §9 (v0.2). Ditulis ulang di sini supaya file ini bisa dibaca dan dibangun tanpa membuka fondasi. **Bila ada perbedaan, fondasi yang berlaku.** Dasarnya Auro Design System tema Alaska (`data-aag-theme="aag-theme-as"`); token Revit menunjuk ke token `--ds-*` milik Auro. Nilai bisa diganti lewat `revit-theme.css` bila warna resmi Kepmendikdasmen 225/M/2025 diwajibkan (asumsi A2 di fondasi).

### 8.1 Warna

Hanya mode terang. Mode gelap ditunda di fondasi §9.1, sehingga nilai gelap dari draf sebelumnya dicabut.

| Token Revit | Token Auro | Nilai | Dipakai di layar login |
|---|---|---|---|
| `bg/page`, `bg/surface` | `page-background-default`, `surface-default` | `#ffffff` | Latar halaman, panel formulir, input |
| `bg/subtle` | `surface-neutral-subtle` | `#f7f7f7` | Opsi "Masuk sebagai" yang tidak aktif, input terkunci |
| `text/primary` | `texticon-default` | `#2a2a2a` | Judul, label, isian, isi banner |
| `text/secondary` | `texticon-muted` | `#676767` | Teks bantuan, penjelasan di kolom kiri, footer |
| `text/link` / hover | `hyperlink-text` / `-hover` | `#2875b5` / `#01426a` | Lupa password, Ajukan akun dinas, Panduan |
| `action/primary` | `button-primary-background` | `#01426a` | Tombol SSO, Masuk, Lanjut, Ajukan akun |
| `action/primary-hover` | `button-primary-background-hover` | `#00274a` | Hover dan tekan tombol utama |
| `action/on-primary` | `button-primary-text` | `#ffffff` | Teks di tombol utama |
| `border/subtle` | `border-subtle` | `#dddddd` | Garis tepi panel formulir, pemisah |
| `border/strong` | `border-bold` | `#585e67` | Garis tepi input |
| `focus/ring` | `state-focused` | `#01426a`, 3 px, jarak putih 2 px | Semua elemen yang bisa difokus |
| `status/danger` garis / latar | `status-error` / `-subtle` | `#e31f26` / `#fbc6c6` | Banner galat, garis dan pesan galat input |
| `status/warning` isi / latar | `status-warning` / `-subtle` | `#fac200` / `#fff0b2` | Banner gangguan SSO, pemeliharaan |
| `status/info` garis / latar | `status-info` / `-subtle` | `#01426a` / `#ebf3f9` | Banner sesi habis, keluar, menunggu verifikasi; kotak info kepala sekolah |

Alasan pilihan warna:
- **Biru `#01426a`** adalah `brand-primary` tema Alaska. Biru dipakai untuk satu-satunya aksi utama di layar, bukan untuk teks bacaan.
- **Latar putih** mengikuti `page-background-default`. Panel formulir dibedakan dengan garis tepi, bukan dengan warna latar.
- **Teks bacaan `#2a2a2a` dan `#676767`** mengikuti aturan Auro: warna merek tidak dipakai untuk kalimat.
- Token `action/primary-pressed` dari draf sebelumnya dihapus. Berkas tema tidak punya nilai tekan, jadi keadaan tekan memakai nilai hover.

Rasio kontras yang dipakai di layar login (dihitung dengan rumus WCAG, bukan dikira-kira):

| Pasangan | Rasio | Syarat AA | Hasil |
|---|---|---|---|
| Putih di tombol `#01426a` / hover `#00274a` | 10.56 / 15.12 | 4.5 | Lolos |
| Teks utama `#2a2a2a` di putih / `#f7f7f7` | 14.35 / 13.40 | 4.5 | Lolos |
| Teks bantuan `#676767` di putih | 5.66 | 4.5 | Lolos |
| Opsi tidak aktif `#676767` di `#f7f7f7` | 5.28 | 4.5 | Lolos |
| Tautan `#2875b5` di putih | 4.88 | 4.5 | Lolos, tipis |
| Tautan `#2875b5` di latar info `#ebf3f9` | 4.35 | 4.5 | **Gagal**: tautan di dalam banner info memakai `#01426a` bergaris bawah (9.41) |
| Garis tepi input `#585e67` di putih | 6.54 | 3.0 (komponen UI) | Lolos |
| Pesan dan garis galat `#e31f26` di putih | 4.68 | 4.5 | Lolos, tipis |
| Teks `#2a2a2a` di banner galat / peringatan / info | 9.57 / 12.55 / 12.80 | 4.5 | Lolos |
| Garis kiri banner galat `#e31f26` di `#fbc6c6` | 3.12 | 3.0 | Lolos |
| Cincin fokus `#01426a` di putih | 10.56 | 3.0 | Lolos |

Kuning `#fac200` hanya 1.64 terhadap putih, jadi di banner peringatan ia hanya menjadi garis kiri di atas latar `#fff0b2`; yang membawa arti adalah ikon `#2a2a2a` dan teksnya.

Warna tidak pernah menjadi satu-satunya penanda. Galat selalu disertai ikon dan teks, dan opsi "Masuk sebagai" yang aktif juga ditandai garis dan teks tebal.

### 8.2 Tipografi

- **Huruf: Plus Jakarta Sans** (lisensi OFL, dirancang di Indonesia), menggantikan AS Circular bawaan tema yang tidak tersedia. Dimuat sebagai satu berkas variabel dengan subset Latin, supaya bobot 300, 450, dan 700 tersedia tanpa memuat tiga berkas. `font-display: swap`; cadangan memakai tumpukan Auro `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`.
- **IBM Plex Mono** hanya untuk kolom NIP dan kode rujukan helpdesk.
- Bobot dan tinggi baris mengikuti token tipe Auro: heading 300 dengan tinggi baris 1.3, body 450, body tebal 700.

| Elemen | Token | Ukuran / tinggi baris | Bobot |
|---|---|---|---|
| "Masuk ke Revit", judul langkah registrasi | `type/h1` | 24 / 31 | 300 |
| "Revit" di kolom identitas | `type/h2` | 20 / 26 | 300 |
| Label kolom, label opsi "Masuk sebagai" yang aktif, teks tombol | `type/h3` | 16 / 24 | 700 |
| Isian, isi banner | `type/body` | 16 / 26 | 450 |
| Teks bantuan, footer, "Langkah 2 dari 5" | `type/body-sm` | 14 / 20 | 450 |
| NIP, kode rujukan | `type/mono` | 14 / 20 | 500 |

Isian di ponsel tidak pernah di bawah 16 px, supaya browser ponsel tidak memperbesar halaman otomatis saat kolom diketuk.

### 8.3 Spasi & tata letak

- Basis 4 px: `space/2`=8, `space/3`=12, `space/4`=16, `space/5`=24, `space/6`=32, `space/7`=48.
- **Desktop (≥ 1024 px):** grid 12 kolom; kolom identitas 4 kolom, formulir 5 kolom mulai kolom ke-7. Lebar formulir maks. 480 px. Panel formulir: padding 32 px.
- **Tablet (768–1023 px):** satu kolom, lebar formulir 480 px di tengah; identitas di atasnya.
- **Mobile (360–767 px):** satu kolom, margin 16 px, panel tanpa border (menyatu dengan latar), padding 0.
- Jarak: label → input 8 px; antar kolom 24 px; antar kelompok (mis. formulir → "Ajukan akun dinas") 32 px dengan garis pemisah `border/subtle`.

### 8.4 Radius, border, elevasi

| Elemen | Radius | Border | Bayangan |
|---|---|---|---|
| Panel formulir | `radius/md` 4 px | 1 px `border/subtle` | tidak ada |
| Input, tombol | bawaan `auro-input` dan `auro-button` (tidak ditimpa) | input 1 px `border/strong`; tombol tidak ada | tidak ada |
| Opsi "Masuk sebagai" | 4 px (luar) | 1 px `border/subtle` | tidak ada |
| Banner | 4 px | garis kiri 4 px warna status | tidak ada |

Sudut kecil dan tanpa bayangan dipilih sesuai kepribadian *tertib*: formulir resmi bersudut tegas. Ini sengaja menghindari kartu bulat besar dengan bayangan lembut.

### 8.5 Spesifikasi elemen per state

**Tombol utama** (SSO Dapodik, Masuk, Lanjut, Ajukan akun, Kirim tautan, Simpan password baru)

| State | Latar | Teks | Lainnya |
|---|---|---|---|
| Default | `action/primary` | `action/on-primary`, 16/700 | tinggi 48 px, padding 0 24 px, lebar penuh kolom formulir |
| Hover | `action/primary-hover` | sama | kursor pointer |
| Ditekan | `action/primary-hover` | sama | — |
| Fokus | sama dengan default | sama | `focus/ring` |
| Memuat | `action/primary` | label berubah ("Memeriksa…", "Mengalihkan ke SSO…") + `auro-loader` 16 px di kiri | lebar tetap, `aria-busy="true"`, klik ganda diabaikan |
| Nonaktif | tidak dipakai | — | Tombol login tidak dinonaktifkan; galat ditampilkan saat dikirim |

Tombol utama adalah `auro-button` varian primary. **Tombol sekunder** (Kembali, Kirim ulang): varian secondary, latar putih, border 1 px `action/primary`, teks `action/primary`. **Tombol tersier** (Ajukan akun dinas →, Ubah): `auro-hyperlink`, teks tautan bergaris bawah.

**Input** (`auro-input`: label di slot `label`, teks bantuan di slot `helpText`, validasi saat blur)

| State | Border | Lainnya |
|---|---|---|
| Default | 1 px `border/strong` | tinggi 48 px, padding 0 12 px, latar `bg/surface` |
| Hover | 1 px `text/secondary` | — |
| Fokus | 2 px `action/primary` | ditambah `focus/ring` |
| Galat | 2 px `#e31f26` | ikon galat + pesan `type/body-sm` warna `#e31f26` di bawah input (latar putih), `aria-invalid="true"` |
| Nonaktif | 1 px `border/subtle`, latar `bg/subtle` | dipakai hanya untuk email yang terkunci di AUTH-06 |

**Opsi "Masuk sebagai"** (`SegmentedChoice`): tinggi 48 px. Opsi aktif: latar `bg/surface`, garis kiri 4 px `action/primary`, teks `text/primary` 700. Opsi tidak aktif: latar `bg/subtle`, teks `text/secondary` 450.

**Banner**: latar `status/*` subtle, teks selalu `text/primary`, garis kiri 4 px warna status, ikon 20 px di kiri, padding 16 px. Banner galat memakai `role="alert"`; banner info dan peringatan memakai `role="status"`.

**Ringkasan galat** (formulir registrasi): banner galat di atas formulir berjudul "Ada yang perlu diperbaiki", berisi daftar tautan ke tiap kolom bermasalah. Fokus pindah ke banner ini saat formulir dikirim.

### 8.6 Ikon

Satu set ikon: `auro-icon` dengan pustaka `@alaskaairux/icons` (fondasi §9.7), ukuran 20 px di banner dan 16 px di tombol. Ketersediaan tiap ikon di pustaka itu dicek saat mockup (≈); yang tidak ada digambar sendiri dengan gaya yang sama. Ikon yang dipakai: kunci (tombol SSO), mata/mata-coret (Tampilkan password), lingkar-silang (galat), segitiga-peringatan, lingkar-info, cek-lingkar (berhasil), surat (cek email), unggah (surat tugas). Tidak memakai emoji. Logo pihak lain tidak dipakai tanpa izin.

### 8.7 Gerak

Hanya `motion/fast` (120 ms) untuk hover dan tekan, dan `motion/base` (200 ms) untuk banner yang muncul. Pergantian opsi "Masuk sebagai" langsung tanpa animasi. Bila `prefers-reduced-motion` aktif, semua durasi 0.

### 8.8 Yang sengaja tidak dipakai

Gradien, latar ilustrasi atau foto gedung sekolah, glassmorphism, kartu melayang di tengah layar, dan kalimat promosi ("Wujudkan sekolah impian"). Halaman masuk adalah pintu kerja, bukan halaman pemasaran.

### 8.9 Komponen

Dari `00-fondasi.md` §9.6: Button (`auro-button`), TextField (`auro-input`), Banner (`auro-alert` ≈), FileUpload (Revit), Combobox (`auro-combobox`), Checkbox dan Radio (`auro-checkbox`, `auro-radio`), ringkasan galat (Revit). Usulan komponen baru (dipindah ke fondasi bila disetujui):

| Komponen | Anatomi | Catatan |
|---|---|---|
| `SegmentedChoice` ("Masuk sebagai") | 2 opsi, label teks, penanda aktif = garis kiri tebal + teks tebal | Dibangun sebagai `radiogroup` (panah kiri/kanan berpindah), bukan tab, karena isinya mengganti formulir. |
| `PasswordField` | `auro-input` + label, tombol Tampilkan, teks bantuan, galat | `aria-pressed` pada tombol; tombol tidak mengambil fokus pertama. |
| `StepHeader` | "Langkah n dari m · Judul" + tautan Kembali | Dipakai juga di formulir panjang lain. |
| `CheckAnswers` | baris label–nilai–tautan Ubah | Dipakai juga di RAB/laporan sebelum kirim. |
| `SsoButton` | ikon kunci (set ikon fondasi) + "Masuk dengan SSO Dapodik" | Tidak memakai logo pihak lain kecuali ada izin pemakaian logo resmi. |

`bg/subtle` dan `action/primary-hover` yang dulu diusulkan di fitur ini sudah masuk ke `00-fondasi.md` §9.1 (v0.2).

## 9. Pertanyaan terbuka

1. **OTP saat masuk untuk akun dinas/pusat:** dipakai (password min. 8) atau tidak (password min. 15)? Lewat email atau aplikasi autentikator?
2. **Pemeriksa registrasi dinas:** Admin Direktorat jenjang, Admin All, atau BPMP? Bila satu dinas mengajukan beberapa bidang, apakah diperiksa oleh lebih dari satu direktorat?
3. **Hierarki akun dinas:** apakah hanya Admin Dinas yang boleh mendaftar sendiri, sedangkan Bidang Dinas dibuat oleh Admin Dinas? (perlu as-built §8.4)
4. **Surat tugas:** wajib atau opsional? Ada format resmi?
5. **SSO untuk kepala lembaga PAUD/Kesetaraan:** apakah akun SSO Dapodik tersedia dan perannya dikenali sebagai kepala lembaga? [PRD §20 butir 13]
6. **Sekolah fase A:** apakah sekolah yang masih calon sasaran (belum ditetapkan) juga masuk lewat SSO, atau aksesnya hanya saat ada tugas data dukung?
7. **Logout SSO:** apakah SSO Dapodik menyediakan endpoint logout untuk tombol "Keluar dari SSO dan coba lagi"?
8. **Izin logo/nama "SSO Dapodik"** pada tombol: perlu konfirmasi ke Pusdatin.

## 10. Tugas uji pengguna

| # | Tugas | Peserta | Metrik |
|---|---|---|---|
| 1 | "Masuk ke Revit untuk melihat tugas sekolah Anda." | 5 kepala sekolah (SD dan PAUD) | Berhasil tanpa mencoba kolom password; waktu |
| 2 | "Anda masuk memakai akun operator sekolah. Apa yang harus Anda lakukan?" (prototipe AUTH-04) | 5 kepala sekolah/operator | Memahami penyebab dan langkah tanpa bantuan |
| 3 | "Ajukan akun untuk dinas pendidikan kabupaten Anda." | 5 pegawai dinas | Berhasil, jumlah galat validasi, waktu |
| 4 | "Anda lupa password. Atur ulang dan masuk kembali." | 5 pegawai dinas | Berhasil, memahami pesan umum "jika email terdaftar" |

## 11. Checklist

| Item | Status |
|---|---|
| Empat jalur (masuk, SSO, registrasi, lupa password) punya flow + jalur gagal | ✔ |
| Semua layar punya state default, memuat, galat, sukses | ✔ |
| Satu tombol primer per layar (dipisah lewat "Masuk sebagai") | ✔ |
| Aturan password mengikuti NIST 800-63B-4; tanpa aturan komposisi & tanpa konfirmasi ganda | ✔ |
| Tanpa CAPTCHA teka-teki (WCAG 3.3.8); paste & autofill diizinkan | ✔ |
| Pesan tidak membocorkan keberadaan akun | ✔ |
| `PeranId` tidak dipilih oleh pendaftar | ✔ |
| Design system ditulis eksplisit (warna, kontras terhitung, tipografi, spasi, radius, state per elemen, ikon, gerak) di §8 | ✔ |
| Token & komponen dari fondasi; token dan komponen baru ditandai usulan | ✔ |
| Tanpa hero promosi, gradien, ilustrasi stok, atau emoji | ✔ |
| Mockup high-fi | Belum: langkah berikutnya |
