# Fitur 02: Pengusulan oleh Sekolah (tampilan baru untuk alur yang sudah ada)

> **Status:** draf desain v0.4 (2026-12-07; lingkup dipersempit menjadi **ubah tampilan saja**) · **Fondasi:** `00-fondasi.md` v0.2 · **Rujukan PRD:** §8.1 fase A (A1 submit sekolah, A2 data dukung, A3 verifikasi + revisi), §9 baris Sekolah · **Dasar:** `revit-fe-react` commit `96cf4a7`, peran `sekolahpilih`
>
> **Aturan file ini:** tata letak, fitur, dan alur mengikuti halaman yang sudah berjalan di `revit-fe-react`. Yang diubah hanya desain dan tampilan: warna, tipografi, spasi, bentuk komponen, ikon, state, dan aksesibilitas. Tidak ada halaman yang dipecah, digabung, atau dipindah.
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. ID layar memakai prefiks `USL-`.

## 1. Ruang lingkup & peran

| Butir permintaan | Tempatnya di aplikasi sekarang | Layar |
|---|---|---|
| 1. Sekolah login SSO Dapodik akun kepsek | `/login` → SSO → `/sso` | fitur 01 |
| 2. Sekolah longlist berhasil login | PeranId `93001901` → `/sekolahpilih/beranda` | USL-01 |
| 3. Sekolah tidak masuk longlist: "sekolah tidak masuk" | ditolak saat login (keputusan K3, §2.3) | USL-00 |
| 4. Sekolah masuk Dashboard | `/sekolahpilih/beranda` | USL-01 |
| 5. Melengkapi dokumen per menu | `/sekolahpilih/dokumen` ("Kelengkapan Dokumen") | USL-02 |
| 6. Tanah: sertifikat, status tanah | bagian "Informasi Tanah/Lahan Berdasarkan Dapodik" di halaman yang sama | USL-02 bagian B |
| 7. Pembangunan: pilihan status pembangunan | `/sekolahpilih/dokumen/pembangunan/:id` | USL-03 |
| 8. Rehab: ruang Dapodik, dokumen PUPR, foto | `/sekolahpilih/dokumen/rehab/:id` | USL-04 |
| 9. Submit setujui dokumen | tombol Submit + dialog "Konfirmasi Pengiriman Data" di halaman Dokumen | USL-02 bagian D |
| 10. Pantau progres verval | kartu "Capaian Verifikasi per Menu Bantuan" di beranda, kolom "Verifikasi Berkas" di tabel menu, kartu "Permintaan Revisi Data" | USL-01, USL-02 bagian C |

Peran: kepala sekolah yang masuk lewat SSO Dapodik dan sekolahnya masuk longlist (`sekolahpilih`, "Revit Sekolah Pilihan").

Di luar cakupan: layar masuk (fitur 01), semua halaman peran lain, perubahan alur atau struktur halaman, dan perubahan di `revit-be`, kecuali tiga keputusan di §2.3.

**Catatan penomoran.** README semula merencanakan nomor 02 untuk "Persiapan & tolak bantuan". Pengusulan (fase A) terjadi lebih dulu, jadi rencana lain bergeser satu nomor.

**Catatan terhadap fondasi.** Fondasi §5 dan §8.1 menggambar kerangka dan beranda baru (pemilih tahun dan jenjang di top bar, navigasi bawah di ponsel, kartu tahap). Itu berlaku untuk fase B–F yang dibangun baru. Untuk fitur ini kerangka yang sudah ada dipertahankan (§6.1); yang diambil dari fondasi hanya §9 (token, tipografi, komponen), §8.6 (cap status), §11 (ejaan), dan §12 (aksesibilitas).

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-07. Referensi umum ada di `00-fondasi.md` §3.

### 2.1 Sumber

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| `revit-fe-react`, commit `96cf4a7` | dibaca 7 Des 2026 | **Sumber tata letak, fitur, dan alur.** Berkas: `SSOCallback.tsx`, `AuthContext.tsx`, `utils/roleRouting.ts`, `utils/informasiFlagSekolah.ts`, `hooks/use-tahap-match.ts`, `hooks/use-role-navigation.ts`, `services/sekolahApi.ts`, `components/templates/Layout.tsx`, `components/organisms/{Sidebar,DashboardStats,RoomConditionTable}.tsx`, dan `pages/sekolahpilih/{Dashboard,Dokumen,DokumenPembangunan,DokumenRehab}.tsx`. |
| `00-fondasi.md` §9 (Auro Design System tema Alaska) | v0.2 | Sumber tampilan: token warna dan tipe, komponen, ikon. |
| [Siaran pers Kemendikdasmen: Revitalisasi sekolah 2026](https://www.kemendikdasmen.go.id/siaran-pers/14786-revitalisasi-sekolah-2026-prioritaskan-yang-rusak-berat-3t-dan-terdampak-bencana) | 2025–2026 | Menyebut foto kerusakan ber-geotag dari enam sisi dan formulir kerusakan sesuai ketentuan Kementerian PUPR; cocok dengan halaman rehab yang berjalan. Juknis tahun program 2027 belum ditemukan. |
| WCAG 2.2 (fondasi §3, §12) | Rekomendasi W3C | Kontras, fokus terlihat, status tidak hanya lewat warna, ukuran target. |

`revit-be` tidak dibaca dan aplikasinya tidak dijalankan; susunan halaman diturunkan dari kode FE.

### 2.2 Alur yang berjalan (tidak diubah)

```mermaid
flowchart TD
  L[/login: Masuk dengan SSO/] --> S[sso.datadik…/app/APP_ID]
  S --> C[/sso?code=… → GET /api/sso/]
  C -->|gagal, tanpa kode, atau lebih dari 15 dtk| LF[toast galat → kembali ke /login]
  C --> T[Simpan token + config 'tahap']
  T --> B[/sekolahpilih/beranda/]
  B --> D[/sekolahpilih/dokumen: ringkasan → tanah → daftar menu → Submit/]
  D --> DP[/dokumen/pembangunan/:id → Simpan → kembali/]
  D --> DR[/dokumen/rehab/:id → Simpan → kembali/]
  D --> SB[Submit → dialog pernyataan + centang setuju → POST /api/sekolah/submit]
  SB --> K[Data terkunci, menunggu verifikasi]
  K -->|ada permintaan revisi| RV[Kartu Permintaan Revisi di beranda → baris bertanda di tabel menu → Simpan Revisi → terkunci permanen]
```

Aturan yang menentukan apa yang tampil:

| Hal | Aturan | Asal di kode |
|---|---|---|
| Menu samping | Dua butir: **Beranda**, **Kelengkapan Dokumen**; lalu FAQ dan Sign Out | `use-role-navigation.ts` |
| Status sekolah | `flagSekolah`: `BelumTerpilih`, `SudahTerpilih`, `SudahPengurutan`, `SudahApproved`. Isian bisa diubah hanya saat `SudahTerpilih`, atau saat ada revisi. | `informasiFlagSekolah.ts`, `Dokumen.tsx` |
| Tahap usulan | Config `tahap` dibandingkan dengan `SekolahData.tahap`. Bila berbeda: banner "Data Terkunci, Sekolah sudah pernah masuk dalam usulan sebelumnya" dan bagian Submit tidak tampil. | `use-tahap-match.ts` |
| Sudah dikirim | Tahap cocok, `urutan > 0`, dan tidak ada revisi. | `Dokumen.tsx` |
| Tanah | Status tanah (Milik, Hak Guna Pakai, Sewa, Hibah, Bukan Milik), luas lahan siap bangun, koordinat lewat peta, nomor sertifikat, atas nama, tanggal terbit, sertifikat PDF ≤ 5 MB, foto lahan maks. 6 (JPG/PNG ≤ 5 MB). | `Dokumen.tsx` |
| Menu | Dikelompokkan per rincian. Tiap menu: `jenis`, `hasUpload`, `hasError`, `hasVervalPusat`, `status` (`Siap`, `Proses`, `Belum`, `Tolak`), `canRevisi`. Data juga membawa `hasVervalDinas`; **tidak ditampilkan** (K7, `fitur-03-pemantauan-pemda.md` §2.3). | `PerencanaanData` |
| Pembangunan | Jenis pembangunan (3 pilihan) → data tanah yang sudah bersertifikat → bangunan Dapodik untuk dua jenis "bangunan berlantai" → Simpan dengan konfirmasi. | `DokumenPembangunan.tsx` |
| Rehabilitasi | Ruang dari Dapodik → Form Evaluasi Tingkat Kerusakan (PDF) → Foto/Dokumentasi 6 Sisi Ruang (JPG/PNG ≤ 5 MB, wajib ber-GPS, bernomor) → Simpan dengan konfirmasi. | `DokumenRehab.tsx` |
| Kunci dan revisi | Per menu: `hasLocked`, `canRevisi`. Menyimpan revisi mengunci menu itu permanen. | banner "Data Terkunci", "Mode Revisi" |

### 2.3 Keputusan pemilik produk (7 Des 2026)

Tiga hal ini diputuskan langsung dan menjadi **satu-satunya** perubahan perilaku di file ini. Selebihnya hanya tampilan.

| # | Keputusan | Akibat di layar | Akibat di kode |
|---|---|---|---|
| K1 | Longlist sama dengan peran `sekolahpilih`. Kali ini sekolah tidak melalui perangkingan oleh dinas. | Tidak ada tampilan "pemeringkatan". Dua kalimat yang menyebutnya diganti (§7.2). Susunan halaman tidak berubah. | `SudahPengurutan`, bila masih dikirim BE, ditampilkan sebagai "sudah dikirim". |
| K2 | Foto ruang wajib enam dan diberi informasi sisi. | Galeri foto di Detail Rehab tetap di tempatnya; tiap foto diberi nama sisi, dan ada daftar sisi yang belum ada (§6.5). | Aturan "minimal 1, kurang dari 6 diberi peringatan" menjadi "wajib 6". Perlu validasi yang sama di BE. |
| K3 | Sekolah di luar longlist ditolak saat login. | Halaman penolakan di sisi halaman masuk (§6.6). | `GET /api/sso` tidak memberi token dan mengembalikan kode galat. |
| K15 (8 Des 2026, dari fitur 04) | Menu yang lewat tenggat revisi tanpa unggah ulang terkunci dan otomatis ditolak. | Kartu "Permintaan Revisi Data" (USL-01) dan banner "Informasi Revisi Data" (USL-02) menyebut akibatnya; tenggat di kartu menjadi cap dengan jam dan sisa hari; keadaan baru tabel menu: baris "Ditolak · lewat tenggat" dengan banner galat (mockup `USL-02c`). Halaman detail menu itu tampil terkunci seperti "Data Terkunci". | Server yang menolak; FE hanya menampilkan. Perlu penanda sebab di data menu (fitur 04 §6.4a). |

## 3. Keputusan desain (dan alasannya)

1. **Satu layar desain untuk satu rute yang ada, dengan urutan bagian yang sama.** Kepala sekolah yang sudah memakai aplikasi tidak perlu belajar ulang letak apa pun; tim FE mengganti gaya, bukan struktur.
2. **Yang diganti adalah lapisan tampilan.** Halaman sekarang memakai shadcn/ui, Tailwind, dan ikon lucide dengan warna tema bawaan. Lapisan itu diganti token dan komponen fondasi §9 (Auro tema Alaska). Apakah komponennya benar-benar diganti ke Auro atau cukup tokennya yang dipetakan ke shadcn adalah pertanyaan fondasi §16 butir 2; spesifikasi di §8 berlaku untuk kedua cara.
3. **Kartu dibedakan dengan garis tepi, bukan bayangan dan latar berwarna.** Sekarang kartu informasi, kartu revisi, dan kartu kirim memakai latar berwarna tipis dan bayangan. Diganti garis tepi 1 px dan garis kiri 4 px berwarna status, sesuai fondasi §9.4 (dokumen resmi bersudut tegas).
4. **Status selalu ikon + teks.** Ikon centang/silang di kolom tabel diberi teks yang terbaca (terlihat di ponsel, `aria-label` di desktop). Baris yang bisa direvisi, yang sekarang hanya ditandai latar biru, diberi cap "Perlu revisi" di samping latarnya.
5. **Hijau hanya untuk hasil verifikasi.** "Sudah Unggah" dan "Tingkat Kesiapan" sekarang hijau, sama dengan "terverifikasi". Di desain ini unggahan sekolah memakai biru info; hijau disimpan untuk hasil pemeriksaan, supaya menu yang sudah diunggah tidak dikira sudah disetujui.
6. **Warna yang ditulis langsung di kode diganti token.** Batang persen `#22c55e` dan `#3b82f6` di baris kelompok tabel menjadi `status-success` dan `brand-primary-subtle`.
7. **Hiasan gerak dihapus, fungsi tetap.** Efek gelembung dan sudut beranimasi pada foto lahan dihapus; pratinjau saat diklik tetap.
8. **Teks tidak ditulis ulang.** Yang dirapikan hanya ejaan ("anda" → "Anda") dan beberapa kalimat yang terdampak keputusan §2.3 (§7.2).

## 4. User flow

Alurnya adalah §2.2, tidak diubah. Yang berbeda hanya cabang penolakan saat login (K3):

```mermaid
flowchart TD
  L[⬚ AUTH-01 Masuk dengan SSO Dapodik] --> CB[⬚ AUTH-03 Memproses masuk, maks. 15 dtk]
  CB -->|SSO gagal, tanpa kode, waktu habis| A4[⚠ kembali ke halaman masuk dengan pesan galat]
  CB --> Q{Sekolah masuk longlist?}
  Q -->|tidak| X[⚠ USL-00 Ditolak: sekolah tidak masuk longlist, tanpa sesi]
  Q -->|ya| H[⬚ USL-01 Beranda]
  H -->|tahap sekolah ≠ tahap aktif| HT[⚠ banner Data terkunci, bagian Submit tidak tampil]
  H --> D[⬚ USL-02 Kelengkapan Dokumen]
  D --> T[Bagian B: ubah data tanah → Simpan]
  T -->|unggah atau simpan gagal| TE[⚠ pesan galat, isian tetap]
  D --> MP[⬚ USL-03 Detail Pembangunan → Simpan + konfirmasi]
  D --> MR[⬚ USL-04 Detail Rehab → Simpan + konfirmasi]
  MR -->|foto tanpa GPS / lebih dari 5 MB / bukan JPG, PNG| ME[⚠ foto ditolak + alasan]
  MR -->|kurang dari 6 sisi| ME2[⚠ belum bisa simpan: daftar sisi yang kurang]
  MP --> D
  MR --> D
  D --> SB[Bagian D: Submit → dialog pernyataan → centang setuju → kirim]
  SB -->|server menolak / jaringan| SE[⚠ pesan galat, dialog tetap terbuka]
  SB --> K[Tombol menjadi Sudah Dikirim, data terkunci]
  K --> V[Pantau: kartu Capaian Verifikasi di beranda, kolom Verifikasi Berkas di tabel]
  V -->|ada revisi| RV[Kartu Permintaan Revisi → buka menu → Mode Revisi → Simpan Revisi + konfirmasi]
```

## 5. Daftar layar

| ID | Layar | Rute | State yang sudah ada dan diberi tampilan |
|---|---|---|---|
| USL-00 | Ditolak: sekolah tidak masuk longlist | sisi `/login` (K3) | tidak masuk longlist |
| USL-01 | Beranda | `/sekolahpilih/beranda` | memuat (skeleton), gagal memuat, data terkunci (tahap), informasi per `flagSekolah`, data telah dikirim, ada permintaan revisi, ada galat validasi |
| USL-02 | Kelengkapan Dokumen | `/sekolahpilih/dokumen` | memuat, gagal memuat + Coba Lagi; ringkasan terbuka/tertutup (ponsel); tanah: lihat, ubah, menyimpan, mengunggah foto, GPS tidak aktif; tabel: filter tanpa hasil, tidak ada data, baris bisa direvisi; submit: belum, sudah dikirim, tidak tampil; satu menu ditolak karena lewat tenggat (K15) |
| USL-03 | Detail Pembangunan | `/sekolahpilih/dokumen/pembangunan/:id` | memuat, data belum tersedia, isi, belum ada tanah bersertifikat, menyimpan, data terkunci, mode revisi |
| USL-04 | Detail Rehab | `/sekolahpilih/dokumen/rehab/:id` | memuat, memuat data ruang, belum pilih ruang, Form Evaluasi belum/sudah, foto 0–6, GPS tidak aktif, mengunggah, foto ditolak, data terkunci, mode revisi |
| USL-05 | Dialog | di atas USL-02/03/04 | Konfirmasi Pengiriman Data; Konfirmasi Penyimpanan; Revisi Berhasil Disimpan; Konfirmasi Hapus Foto; pemilih peta; penampil foto; penampil PDF |

## 6. Wireframe

Wireframe di bawah menggambar **susunan yang sudah ada**. Yang baru hanya gayanya; perubahan tampilan per bagian ditulis di tabel sesudah tiap gambar. Data contoh fiktif: SDN 2 Wonosari, NPSN 20312345, Kabupaten Gunungkidul.

### 6.1 Kerangka halaman (dipakai semua layar)

```
┌───────────────┬──────────────────────────────────────────────────────────────┐
│ [Logo]        │ [≡]  Beranda                              [tema] [avatar ▾]  │
│ Revitalisasi  ├──────────────────────────────────────────────────────────────┤
│ Sekolah       │                                                              │
│ Kemendikdasmen│  (isi halaman)                                               │
│               │                                                              │
│ ▌Beranda      │                                                              │
│  Kelengkapan  │                                                              │
│  Dokumen      │                                                              │
│               │                                                              │
│  FAQ          │                                                              │
│  Sign Out     │                                                              │
└───────────────┴──────────────────────────────────────────────────────────────┘
Ponsel: sidebar menjadi laci yang dibuka tombol [≡]. Sidebar desktop bisa diciutkan menjadi ikon.
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Sidebar | Lebar 256 px (ciut 64 px), latar tema, butir aktif berlatar warna | Lebar tetap. Latar `bg/surface`, garis kanan `border/subtle`. Butir aktif: garis kiri 4 px `action/primary` + teks 700 + `aria-current="page"`; hover `bg/hover`. |
| FAQ, Sign Out | di kaki sidebar; FAQ membuka panduan | Tetap, dipisah garis `border/subtle` dari menu; tinggi 48 px, ikon 20 px |
| Judul halaman di bilah atas | teks tebal | `type/h1` (24/31, bobot 300) |
| Bilah atas | latar tema, bayangan | Latar `bg/surface`, garis bawah `border/subtle`, tanpa bayangan |
| Menu avatar (Edit Profil, Sign out) | dropdown shadcn | `auro-dropdown` + `auro-menu`; isi tetap |
| Tombol tema (terang/gelap) | ada | Tetap ada. Fondasi baru punya nilai mode terang; nilai gelap belum ditetapkan (§9 butir 4). |
| Lencana "Development Mode" | ada di lingkungan pengembangan | Cap `status/warning`; tidak tampil di produksi (tetap) |

### 6.2 USL-01 Beranda

Urutan bagian sama dengan sekarang, dari atas ke bawah:

```
┌ 1. Banner Data terkunci (hanya bila tahap berbeda) ──────────────────────────┐
│ [gembok] Data Terkunci, Sekolah sudah pernah masuk dalam usulan sebelumnya   │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 2. Banner sambutan ──────────────────────────────────────────────────────────┐
│ (gambar)  Selamat Datang di Sistem Revitalisasi Sekolah                      │
│           Kelola program revitalisasi sekolah dengan mudah dan efisien       │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 3. Informasi (bila tidak ada revisi) ────────────────────────────────────────┐
│ [info] Informasi                                                             │
│ Sekolah Anda masuk dalam calon penerima Revitalisasi Sekolah. Mohon segera   │
│ lengkapi dokumen yang dibutuhkan.                                            │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 4. Data Telah Dikirim (bila sudah submit) ───────────────────────────────────┐
│ [cek] Data Telah Dikirim                                                     │
│ Seluruh data kelengkapan dokumen sudah Anda submit dan kini menunggu proses  │
│ verifikasi oleh pihak yang berwenang. Data tidak dapat diubah hingga proses  │
│ verifikasi selesai.                                                          │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 5. Permintaan Revisi Data (bila ada) ────────────────────────────────────────┐
│ [peringatan] Permintaan Revisi Data                                          │
│ Terdapat 1 data yang memerlukan revisi. Silakan periksa dan lakukan revisi   │
│ sebelum deadline.                                                            │
│ ┌──────────────────────────────────────────────────────────────────────────┐ │
│ │ 1  01.02.03 - Rehabilitasi ruang perpustakaan          [jam] 28 Feb 2027 │ │
│ │    Jenis: Rehabilitasi                                                   │ │
│ │    Alasan: Foto plafon buram, kerusakan tidak terlihat.                  │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 6. Capaian Verifikasi per Menu Bantuan ──────────── [3 / 5 terverifikasi] ───┐
│ Total Capaian Verifikasi                                               60%   │
│ ████████████████████░░░░░░░░░░░░░                                            │
│ Rehabilitasi ruang kelas        Rehabilitasi   [2/2]  ██████████             │
│ Rehabilitasi ruang perpustakaan Rehabilitasi   [0/1]  ░░░░░░░░░░             │
│ Pembangunan ruang UKS           Pembangunan    [1/1]  ██████████             │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 7. Informasi Validasi (bila ada galat) ──────────────────────────────────────┐
│ Pembangunan:  [▲] (kalimat galat dari server)                                │
│ Rehab:        [▲] (kalimat galat dari server)                                │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 8. Statistik ────────────────────────────────────────────────────────────────┐
│ Jumlah Rehab  3 · 3 ruang   Jumlah Pembangunan  2 · 2 ruang   Jumlah Keluhan 0│
└──────────────────────────────────────────────────────────────────────────────┘
┌ 9. Profil Sekolah Lengkap ───────────────────────────────────────────────────┐
│ Nama · NPSN · Bentuk · Status · Telepon · Email Kepala Sekolah ·             │
│ Kepala Sekolah · Operator · Desa · Kecamatan · Kabupaten/Kota · Provinsi     │
└──────────────────────────────────────────────────────────────────────────────┘
┌ 10. Tabel kondisi ruang ─────────────────────────────────────────────────────┐
│ Baik · Rusak Ringan · Rusak Sedang · Rusak Berat                             │
│ Jenis Ruang │ Baik │ Rusak Ringan │ Rusak Sedang │ Rusak Berat │ Total  (▸)  │
└──────────────────────────────────────────────────────────────────────────────┘
```

| # | Bagian | Sekarang | Tampilan baru |
|---|---|---|---|
| 1 | Banner Data terkunci | Latar berwarna, ikon gembok SVG | Banner `status/warning`: latar `#fff0b2`, garis kiri 4 px `border/strong`, ikon gembok dan teks `text/primary` |
| 2 | Banner sambutan | Gambar dengan lapisan warna, judul besar putih | Tetap ada, tinggi tetap. Lapisan gambar menjadi `bg/inverse` rata (tanpa gradien); judul `type/h1` dan subjudul `type/body` berwarna `text/on-inverse` (kontras 15.12). Gambar diberi `alt=""` karena hiasan. |
| 3 | Kartu Informasi | Latar hijau/merah tipis menurut flag | Banner `status/info`; untuk kalimat "tidak masuk" banner `status/danger`. Ikon + judul "Informasi" `type/h3`, isi `type/body`. |
| 4 | Data Telah Dikirim | Kartu berlatar hijau | Banner `status/info` dengan ikon cek. Tidak hijau, karena belum diverifikasi (§3 butir 5). |
| 5 | Permintaan Revisi Data | Kartu berlatar kuning/oranye, butir bernomor bulat | Banner `status/warning`. Tiap butir: panel `bg/surface` bergaris `border/subtle`, nomor `type/h3`, kode rincian `type/mono`, tenggat dengan ikon jam + teks tanggal `28 Feb 2027`. |
| 6 | Capaian Verifikasi | Batang persen warna tema, lencana bulat | Batang: isi `status-success` `#447a1f`, lintasan `bg/hover`, tinggi 8 px, sudut 2 px. Angka persen dan "n/m" selalu tampil sebagai teks. Lencana menjadi cap (`status/success` bila penuh, `status/neutral` bila belum). |
| 7 | Informasi Validasi | Kartu dengan ikon segitiga per baris | Banner `status/warning`; label "Pembangunan:" dan "Rehab:" `type/h3`; tiap baris ikon + teks `text/primary`. |
| 8 | Statistik | Kartu berikon dalam lingkaran berwarna | Tiga kartu tetap. Garis tepi `border/subtle`, tanpa bayangan dan tanpa lingkaran warna; angka `type/display` (32/42, bobot 300), label `type/body-sm` `text/secondary`, ikon 24 px `text/secondary`. |
| 9 | Profil Sekolah Lengkap | Kisi butir berikon | Kisi tetap (ponsel 1 kolom, tablet 2, desktop 3–4). Label `type/body-sm` `text/secondary`, nilai `type/body`; NPSN `type/mono`. Gagal memuat: banner `status/danger` "Gagal memuat data". |
| 10 | Tabel kondisi ruang | Tabel shadcn dengan baris yang bisa dibuka | Kepala tabel `bg/subtle` + `type/h3`; baris 48 px; angka rata tengah dan tabular. Empat kondisi memakai cap: Baik `status/success`, Rusak Ringan `status/neutral`, Rusak Sedang `status/warning`, Rusak Berat `status/danger`, masing-masing dengan teks. Tombol buka baris ≥ 44 px dengan `aria-expanded`. |
| — | Memuat | Skeleton abu-abu | `auro-skeleton` dengan bentuk yang sama per bagian |

### 6.3 USL-02 Kelengkapan Dokumen

Satu halaman dengan empat bagian berurutan, seperti sekarang.

**Bagian A. Ringkasan Menu Bantuan**

```
┌ Ringkasan Menu Bantuan ────────────────────────────── (ponsel: Buka/Tutup ringkasan) ┐
│ Total Menu  5        Sudah Unggah  2        Belum Unggah  3        40%               │
│ Rehabilitasi: 3 · Pembangunan: 2                                                     │
│ Tingkat Kesiapan  ████████████░░░░░░░░░░░░░░░░░░                                     │
│ ┌ Informasi Revisi Data (bila ada baris yang bisa direvisi) ───────────────────────┐ │
│ │ Baris bertanda "Perlu revisi" menunjukkan data yang dapat direvisi. Setelah      │ │
│ │ revisi disimpan, data akan terkunci permanen.                                    │ │
│ └──────────────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Empat angka ringkasan | Kotak berwarna (biru, hijau, kuning) | Empat kotak tetap, bergaris `border/subtle`. Angka `type/display`; label `type/body-sm`. Pembeda memakai ikon + label, tidak latar warna. |
| Rincian per jenis ("Rehabilitasi: 3") | Lencana kecil | Cap `status/neutral` |
| Batang Tingkat Kesiapan | Hijau | Isi `brand-primary-subtle` `#2875b5`, lintasan `bg/hover`; persen tetap ditulis (§3 butir 5) |
| Informasi Revisi Data | Kotak biru; teksnya menyebut "latar belakang biru" | Banner `status/info`. Teks menyebut "bertanda Perlu revisi" karena penandanya tidak lagi hanya warna (§7.2). |
| Tombol buka/tutup di ponsel | Tombol ikon | Tetap; `aria-expanded`, target ≥ 44 px |

**Bagian B. Informasi Tanah/Lahan Berdasarkan Dapodik**

```
┌ Informasi Tanah/Lahan Berdasarkan Dapodik ─────────── [ Update Data dari Dapodik ] ┐
│ ┌ Daftar Tanah/Lahan ┐ ┌ Tanah/Lahan 2 ──────── [Hak Guna Pakai] [ Ubah ] ───────┐ │
│ │  Tanah/Lahan 1     │ │ Status Tanah        [ Hak Guna Pakai            ▾ ]     │ │
│ │ ▌Tanah/Lahan 2     │ │ Luas Tanah          3.500 m²                            │ │
│ │                    │ │ Luas Lahan Siap Bangun   [ 1.500 ] m²                   │ │
│ │                    │ │ Koordinat Lokasi    -7.9655, 110.6018 [Pilih koordinat] │ │
│ │                    │ │ Nomor Sertifikat    [                    ]              │ │
│ │                    │ │ Atas Nama           [                    ]              │ │
│ │                    │ │ Tanggal Terbit      [ Pilih tanggal    ▾ ]              │ │
│ │                    │ │ Sertifikat Tanah    [ Upload Sertifikat ] / Lihat Dokumen│ │
│ │                    │ │ ──────────────────────────────────────────────────────  │ │
│ │                    │ │ Foto Lahan                    [ Kamera ] [ Tambah Foto ]│ │
│ │                    │ │ (foto) (foto) (foto) (foto)                             │ │
│ │                    │ │ * Data ini diambil dari sistem Dapodik dan dapat        │ │
│ │                    │ │   berbeda dengan kondisi aktual                         │ │
│ └────────────────────┘ └─────────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────────────────────────┘
Ponsel: "Daftar Tanah/Lahan" menjadi dropdown "Pilih Tanah/Lahan"; lencana status dan tombol pindah ke bawah judul.
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Tombol Update Data dari Dapodik | Nonaktif | Tetap nonaktif, memakai `LockedAction` dengan alasan tertulis "Belum tersedia" (≈ teks). Gaya `auro-button` secondary. |
| Daftar tanah (kiri) | Butir aktif berlatar warna | Butir aktif: garis kiri 4 px `action/primary` + teks 700; hover `bg/hover`; daftar memakai `aria-current` |
| Dropdown tanah (ponsel) | select shadcn | `auro-select` |
| Lencana status tanah | Lencana garis | Cap `status/neutral` |
| Tombol Ubah / Simpan / Batal | Ikon pensil; Simpan dan X | Ubah: ghost dengan ikon + teks "Ubah". Simpan: primary ("Menyimpan..." + loader saat proses). Batal: secondary. Nonaktif di luar `SudahTerpilih`: `aria-disabled` + alasan (§7.3). |
| Mode lihat | Teks label–nilai | Label `type/body-sm` `text/secondary`; nilai `type/body`; nomor sertifikat dan koordinat `type/mono`; kosong ditulis "-" |
| Mode ubah | Input shadcn | `auro-select` (status), `auro-input` (angka, teks), `auro-datepicker`; tinggi 48 px; garis `border/strong`; fokus `focus/ring` |
| Sertifikat | Tombol unggah, kotak "Siap diupload", tautan "Lihat Dokumen" | Tombol secondary; berkas terpilih tampil sebagai baris nama berkas + ukuran + tombol hapus (X ≥ 44 px, berlabel); "Lihat Dokumen" sebagai `auro-hyperlink` dengan ikon dokumen |
| Foto lahan | Kisi foto dengan efek gelembung dan sudut beranimasi; "Tidak ada data GPS" | Kisi tetap. Tanpa animasi hias. Foto: sudut 4 px, garis `border/subtle`, hover garis `action/primary`. Foto tanpa GPS diberi cap `status/warning` "Tidak ada data GPS". Tombol hapus per foto ≥ 44 px dan berlabel. |
| Peringatan GPS (ponsel) | Kotak "GPS Tidak Aktif" | Banner `status/warning` dengan ikon |
| Progres unggah foto | Batang + "Mengunggah foto..." | Batang isi `action/primary`; teks tetap; `role="status"` |
| Lapisan "Mengupload data... Mohon tunggu, jangan tutup halaman ini" | Lapisan penuh | Tetap sebagai lapisan (alur tidak diubah): tirai `advanced/shared-scrim`, panel `bg/surface` bersudut 4 px, `auro-loader`, teks `type/body` |
| Catatan Dapodik | Teks kecil miring | `type/body-sm` `text/secondary`, tegak |

**Bagian C. Daftar Kebutuhan Revitalisasi**

```
┌ Daftar Kebutuhan Revitalisasi ───────────────────────────────────────────────────────┐
│ [ Cari berdasarkan nama atau volume... ]  [ Semua Status ▾ ]  [x Hapus semua filter] │
│ No │ Nama Menu Revitalisasi ⇅ │ Jenis Revitalisasi ⇅ │ Satuan │ Kelengkapan │ Verifikasi │ Status │ Aksi │
│    │                          │                      │        │ Berkas      │ Berkas     │        │      │
│ ▌ Rehabilitasi ruang kelas, Jumlah: 2   Kelengkapan Berkas: 50%   Verifikasi Berkas: 0%          │
│ 1  │ Rehabilitasi ruang kelas 1 │ [Rehabilitasi] │ Ruang │ ✓ Sudah │ – Belum │ [Menunggu] │ Detail │
│ 2  │ Rehabilitasi ruang kelas 2 │ [Rehabilitasi] │ Ruang │ – Belum │ – Belum │ [Menunggu] │ Detail │
│ ▌ Pembangunan ruang UKS beserta perabotnya, Jumlah: 1   Kelengkapan Berkas: 100% …               │
│ 1  │ Pembangunan ruang UKS 1    │ [Pembangunan]  │ Ruang │ ✓ Sudah │ ✓ Sudah │ [Siap]     │ Detail │
└──────────────────────────────────────────────────────────────────────────────────────┘
Filter: Semua Status · Sudah Verifikasi · Sudah Unggah · Belum Unggah
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Kolom dan urutannya | seperti gambar | Tidak berubah (≈ susunan persis kolom dicek ulang saat mockup) |
| Kepala tabel | Teks kecil, ikon urut | Latar `bg/subtle`, `type/h3`; kepala yang bisa diurutkan adalah tombol dengan `aria-sort` |
| Baris kelompok | Dua batang persen (`#22c55e`, `#3b82f6`) di latar baris, tembus pandang 18% | Baris kelompok `bg/subtle`, nama rincian `type/h3`. Dua batang tetap ada, setinggi 4 px di bawah teks: kelengkapan `brand-primary-subtle`, verifikasi `status-success`. Persen tetap ditulis. |
| Lencana Jenis | Dua warna lencana | Cap `status/neutral` untuk keduanya; pembeda adalah teksnya |
| Ikon Kelengkapan dan Verifikasi | Centang hijau / silang | Ikon + teks: cek-lingkar `status-success` "Sudah", lingkar-kosong `border/strong` "Belum". Di desktop teks boleh disembunyikan secara visual tetapi tetap ada untuk pembaca layar. |
| Lencana Status | "Siap" / "Menunggu" | Cap: Siap `status/success`; Menunggu (`Proses`, `Belum`) `status/neutral`; `Tolak` `status/danger` "Ditolak" (≈ sekarang ikut "Menunggu", §9 butir 6) |
| Baris yang bisa direvisi | Latar biru | Latar `brand-primary-muted` `#ebf3f9` + garis kiri 4 px `action/primary` + cap "Perlu revisi" (`status/warning`) di kolom Status |
| Tombol Detail | Ghost dengan ikon | `auro-button` ghost "Detail", tinggi ≥ 44 px di ponsel. Tooltip saat terkunci menjadi teks yang juga terbaca tanpa hover (§7.2). |
| Hover baris | Abu tipis | `bg/hover`; tautan di baris memakai `action/primary` bergaris bawah |
| Pencarian dan filter | Input dan select shadcn | `auro-input` dengan ikon cari, `auro-select`; "Hapus semua filter" tombol ghost berlabel |
| Kosong | Teks di tengah | "Tidak ada data yang sesuai dengan filter" / "Tidak ada data tersedia", `type/body` `text/secondary`, tanpa ilustrasi |
| Ponsel | Tabel digeser mendatar | Tetap tabel yang digeser; kolom No dan Nama menempel di kiri (≈) supaya nama menu tidak hilang saat digeser |

**Bagian D. Submit**

```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ Pastikan seluruh data telah lengkap dan benar sebelum dikirim. Setelah dikirim,      │
│ data tidak dapat diubah kembali.                                       [ Submit ]    │
└──────────────────────────────────────────────────────────────────────────────────────┘
Tampil hanya bila tahap cocok dan tidak ada revisi. Sesudah terkirim: tombol nonaktif "Sudah Dikirim".

Dialog: Konfirmasi Pengiriman Data
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ Konfirmasi Pengiriman Data                                                           │
│ Saya menyatakan bahwa seluruh data yang saya kirimkan telah lengkap, benar, dan      │
│ dapat dipertanggungjawabkan. Saya bertanggung jawab penuh atas seluruh data yang     │
│ disampaikan serta memahami bahwa setelah data dikirim, data tidak dapat diubah       │
│ kembali hingga proses verifikasi selesai dilakukan oleh pihak yang berwenang.        │
│                                                                                      │
│ Ringkasan Data yang Akan Dikirim                                                     │
│ Pembangunan  2      Rehabilitasi  3      Total  5                                    │
│                                                                                      │
│ [ ] Saya setuju dengan pernyataan di atas.                                           │
│                                                        [ Batal ]  [ Kirim ]          │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Kotak Submit | Kartu berlatar warna | Panel `bg/surface` bergaris `border/subtle`, garis kiri 4 px `action/primary`; teks `type/body`; tombol `auro-button` primary 48 px. Ini satu-satunya tombol primary di halaman. |
| "Sudah Dikirim" | Tombol nonaktif | Tombol nonaktif (`button-primary-background-disabled` `#acc9e2`) + teks di sampingnya `text/secondary`: "Data sudah dikirim dan menunggu verifikasi." Kontras label nonaktif dikecualikan WCAG; alasannya ditulis terpisah. |
| Dialog | AlertDialog shadcn | `auro-dialog`: judul `type/h2`, isi `type/body`, ringkasan sebagai tiga pasang label–angka (angka `type/h2`), `auro-checkbox`. Fokus terperangkap, `Esc` menutup, fokus kembali ke tombol Submit. |
| Tombol kirim di dialog | Nonaktif sampai dicentang | Tetap. Selama nonaktif ada teks bantuan di bawah kotak centang: "Centang pernyataan untuk mengirim." Saat mengirim: label + `auro-loader`, lebar tetap, `aria-busy`. |
| Hasil | Toast "Data Berhasil Dikirim" / "Gagal Mengirim Data" | `auro-toast` sukses untuk berhasil. Gagal: toast galat **dan** pesan yang sama sebagai banner `status/danger` di dalam dialog, karena galat yang butuh tindakan tidak boleh hanya toast (fondasi §9.6). |

### 6.4 USL-03 Detail Pembangunan

```
[ ← Kembali ke Dokumen ]
Detail Pembangunan
Kelola dokumen pendukung dan jenis pembangunan untuk paket ini.

┌ Menu Pembangunan: Pembangunan ruang UKS beserta perabotnya ── Jenis Pembangunan: – ──┐
└──────────────────────────────────────────────────────────────────────────────────────┘
┌ (bila terkunci) Data Terkunci ───────────────────────────────────────────────────────┐
│ Data pembangunan ini telah terkunci dan tidak dapat diubah. Semua informasi bersifat │
│ hanya untuk dilihat.                                                                 │
└──────────────────────────────────────────────────────────────────────────────────────┘
┌ (bila revisi) Mode Revisi ───────────────────────────────────────────────────────────┐
│ Anda dapat melakukan revisi pada data ini. Setelah menyimpan revisi, data akan       │
│ terkunci secara permanen dan tidak dapat diubah lagi.                                │
└──────────────────────────────────────────────────────────────────────────────────────┘
┌ Jenis Pembangunan ───────────────────────────────────────────────────────────────────┐
│ Pilih Jenis Pembangunan *                                                            │
│ (•) Pembangunan di tanah/Lahan kosong                                                │
│     Pembangunan baru di lokasi yang belum ada bangunan                               │
│ ( ) Pembangunan di bangunan berlantai, sudah tersedia dak/plat lantai                │
│     Pembangunan tambahan pada bangunan yang sudah memiliki dak                       │
│ ( ) Pembangunan di bangunan berlantai, belum tersedia dak/plat lantai                │
│     Pembangunan tambahan dengan penambahan struktur dak/plat                         │
└──────────────────────────────────────────────────────────────────────────────────────┘
┌ Mapping Tanah/Lahan ─────────────────────────────────────────────────────────────────┐
│ Pilih Data Tanah *   [ Pilih data tanah yang sudah dilengkapi sertifikat        ▾ ]  │
│ (tanah terpilih: status, luas, tautan Sertifikat Tanah)                              │
│ Data tanah diambil dari informasi yang sudah diisi di halaman Dokumen.               │
│ Bangunan Dapodik *   [ Pilih bangunan...                                        ▾ ]  │
│ (hanya untuk dua jenis "bangunan berlantai")                                         │
└──────────────────────────────────────────────────────────────────────────────────────┘
                                                              [ Batal ]  [ Simpan ]
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Tombol kembali | Outline dengan panah | `auro-button` ghost dengan ikon panah-kiri + teks |
| Judul dan subjudul | h1 tebal, teks abu | `type/h1`; subjudul `type/body` `text/secondary` |
| Kartu info menu | Kartu dengan dua kolom | Panel `bg/subtle` tanpa garis; label `type/body-sm`, nilai `type/h3` |
| Banner Data Terkunci | Alert shadcn | Banner `status/info` dengan ikon gembok; judul `type/h3` |
| Banner Mode Revisi | Alert shadcn | Banner `status/warning` dengan ikon dokumen-ubah |
| Kartu isi | Kartu berbayangan | Panel `bg/surface`, garis `border/subtle`, sudut 4 px, tanpa bayangan; judul kartu `type/h2` |
| Pilihan jenis | Radio dalam kotak, yang terpilih berlatar warna | `auro-radio`. Kotak opsi bergaris `border/subtle`; terpilih: garis kiri 4 px `action/primary` + label 700. Label `type/h3`, keterangan `type/body-sm` `text/secondary`. |
| Dropdown tanah dan bangunan | Select shadcn | `auro-select`. Keadaan kosong di dalam dropdown tetap: "Belum ada data tanah yang dilengkapi sertifikat. Silakan lengkapi data tanah di halaman Dokumen." |
| Rincian tanah terpilih | Kotak info | Panel `bg/subtle`; tautan sertifikat `auro-hyperlink` |
| Tombol bawah | Batal (outline), Simpan | Batal/Kembali secondary; **Simpan** / **Simpan Revisi** primary 48 px. Terkunci: hanya "Kembali". Ponsel: kedua tombol lebar penuh, Simpan di atas. |
| Dialog Konfirmasi Penyimpanan, Revisi Berhasil Disimpan | Dialog shadcn | `auro-dialog`; teks tetap |
| Penampil berkas (perbesar, perkecil, Buka di Tab Baru) | Dialog dengan tombol ikon | `auro-dialog`; tombol ikon ≥ 44 px dan berlabel ("Perbesar", "Perkecil") |
| Data belum tersedia | Toast | Tetap toast info; isi halaman tampil kosong siap diisi |

### 6.5 USL-04 Detail Rehab

```
[ ← Kembali ]
Detail Rehab
┌ Menu: Rehabilitasi ruang perpustakaan ───────────────────────────────────────────────┐
└──────────────────────────────────────────────────────────────────────────────────────┘
(banner Data Terkunci / Mode Revisi, sama seperti USL-03)
┌ Perpustakaan ────────────────────────────────────────────────────────────────────────┐
│ Ruang                        [ Pilih ruang dari data Dapodik                    ▾ ]  │
│ Bangunan                     [ Gedung Perpustakaan ]            (terisi otomatis)    │
│ Form Evaluasi Tingkat Kerusakan           [ Ya ▾ ]              (terisi otomatis)    │
│ Lihat File Form Evaluasi Tingkat Kerusakan  [ Lihat Form Evaluasi Tingkat Kerusakan ]│
│ Unggah Form Evaluasi Tingkat Kerusakan                                               │
│ ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐ │
│ │ Klik untuk mengunggah Form Evaluasi Tingkat Kerusakan (PDF)                      │ │
│ └ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘ │
│ Foto/Dokumentasi 6 Sisi Ruang                 [ Kamera ] [ Tambah Foto ]             │
│ Sisi: ✓ 1 Depan  ✓ 2 Belakang  ✓ 3 Kiri  ✓ 4 Kanan  ○ 5 Plafon  ○ 6 Lantai          │
│ Foto berikutnya: 5 Plafon. Arahkan kamera ke plafon atau atap di atas ruang.         │
│ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐                                          │
│ │ Foto #1│ │ Foto #2│ │ Foto #3│ │ Foto #4│                                          │
│ │ Depan  │ │Belakang│ │ Kiri   │ │ Kanan  │                                          │
│ │ (foto) │ │ (foto) │ │ (foto) │ │ (foto) │                                          │
│ │ koord. │ │ koord. │ │ koord. │ │ koord. │                                          │
│ │ tgl·jam│ │ tgl·jam│ │ tgl·jam│ │ tgl·jam│                                          │
│ └────────┘ └────────┘ └────────┘ └────────┘                                          │
└──────────────────────────────────────────────────────────────────────────────────────┘
                                                         [ Batal ]  [ Simpan Data ]
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Kartu ruang | Kartu berbayangan, judul nama ruang | Panel bergaris `border/subtle`; judul `type/h2` ("Pilih Ruang" bila belum dipilih) |
| Ruang | Select shadcn, "Memuat data ruang..." | `auro-combobox` (≈ atau `auro-select` bila pencarian tidak dibutuhkan); teks memuat tetap |
| Bangunan, Form Evaluasi Ya/Tidak | Kolom nonaktif | Tetap ada. Ditampilkan sebagai isian baca saja: latar `bg/subtle`, garis `border/subtle`, teks `text/primary` (bukan abu nonaktif, supaya terbaca), keterangan "terisi otomatis" `text/secondary` |
| Lihat Form Evaluasi | Tombol outline | `auro-button` secondary dengan ikon dokumen |
| Area unggah Form Evaluasi | Kotak garis putus | Kotak garis putus 1.5 px `border/strong`, latar `bg/subtle`, sudut 4 px, ikon unggah 24 px, teks `type/body`. Seluruh kotak adalah tombol yang bisa difokus; jenis berkas "PDF" ditulis. |
| Tombol Kamera | Hanya di ponsel dengan izin lokasi | Tetap. `auro-button` secondary dengan ikon kamera |
| Peringatan izin lokasi (ponsel) | Kotak peringatan | Banner `status/warning`: "Izin Lokasi Diperlukan. Silakan aktifkan GPS dan izinkan akses lokasi untuk menggunakan kamera." |
| Tombol Tambah Foto | "Tambah Foto/Dokumentasi 6 Sisi Ruang" (desktop), "File" (ponsel) | Tetap; secondary dengan ikon unggah |
| **Daftar sisi** (K2) | tidak ada | Satu baris di bawah judul bagian foto: enam butir sisi dengan ikon cek/lingkar-kosong + nomor + nama. `type/body-sm`. |
| **Petunjuk foto berikutnya** (K2) | tidak ada | Satu kalimat `type/body-sm` `text/secondary` di bawah daftar sisi. Hilang bila enam sisi lengkap. |
| Kartu foto | "Foto #n", koordinat, tanggal, waktu, tombol lihat dan hapus | Susunan tetap. Di bawah "Foto #n" ditambah **nama sisi** `type/h3` (K2). Koordinat `type/mono`; "Tidak tersedia" memakai cap `status/warning`. Garis `border/subtle`, sudut 4 px. |
| Penampil foto | Dialog dengan koordinat dan "Buka di Google Maps" | `auro-dialog`; judul "Foto #n · {sisi}"; tautan peta `auro-hyperlink` dengan ikon tautan-luar |
| Hapus foto | Dialog "Konfirmasi Hapus Foto", "Setelah Simpan, foto ini tidak dapat dibatalkan." | `auro-dialog` dengan tombol danger; teks tetap |
| Tombol bawah | Batal / Simpan Data / Simpan Revisi | Sama dengan USL-03 |
| Konfirmasi Penyimpanan | Kurang dari 6: "Anda hanya mengunggah n foto dari 6 foto yang direkomendasikan… yakin?" | (K2) Varian "kurang dari 6" dihapus. Simpan dengan sisi kosong menampilkan banner `status/danger` di atas kartu: "Foto belum lengkap. Belum ada: Plafon, Lantai." Dua varian lain tetap. |

Urutan sisi mengikuti nomor foto yang sudah ada (`fotoKe`), jadi cara mengunggah tidak berubah: foto berikutnya selalu mengisi nomor berikutnya. Menghapus foto menggeser nomor seperti sekarang; nama sisi ikut bergeser, dan petunjuk "foto berikutnya" menyesuaikan (≈ lihat §9 butir 2).

### 6.6 USL-00 Ditolak: sekolah tidak masuk longlist (K3)

Satu-satunya layar baru. Tampil di sisi halaman masuk dengan kerangka kartu halaman `/sso` yang sudah ada (logo di atas, satu kartu di tengah, tombol di bawah).

```
┌──────────────────────────────────────────────────────┐
│                [Logo Tut Wuri Handayani]             │
│ Sekolah tidak masuk                                  │
│ SDN 2 Wonosari (NPSN 20312345) tidak masuk dalam     │
│ program revitalisasi sekolah tahun ini.              │
│                                                      │
│ ┌ [info] ──────────────────────────────────────────┐ │
│ │ Akun SSO Dapodik Anda tidak bermasalah. Untuk    │ │
│ │ kepastian usulan, hubungi Dinas Pendidikan       │ │
│ │ Kabupaten Gunungkidul.                           │ │
│ └──────────────────────────────────────────────────┘ │
│ [ Kembali ke Login ]                                 │
└──────────────────────────────────────────────────────┘
```

- Kalimat utama memakai teks yang sudah ada di kode ("Mohon maaf, sekolah anda tidak masuk dalam program revitalisasi sekolah tahun ini."), ditambah nama sekolah dan NPSN.
- Kotak info memakai gaya kotak petunjuk di halaman `/sso` sekarang.
- Tidak ada sesi; tombol kembali ke `/login`.
- Nama sekolah, NPSN, dan nama dinas dikirim BE bersama galat (§9 butir 1). Bila tidak dikirim, kalimat memakai "Sekolah Anda" dan "dinas pendidikan setempat".

## 7. Aturan & teks khusus fitur

### 7.1 Sisi foto ruang (K2)

| Foto # (`fotoKe`) | Sisi | Petunjuk |
|---|---|---|
| 1 | Depan | Dinding tempat papan tulis atau sisi depan ruang. |
| 2 | Belakang | Dinding di seberang sisi depan. |
| 3 | Kiri | Dinding kiri, dilihat dari pintu masuk. |
| 4 | Kanan | Dinding kanan, dilihat dari pintu masuk. |
| 5 | Plafon | Plafon atau atap di atas ruang. |
| 6 | Lantai | Lantai ruang. |

Nama dan petunjuk sisi adalah usulan desain (≈); keputusan hanya menyebut "diberi informasi sisi".

### 7.2 Teks yang berubah

Semua teks lain tetap seperti di kode. Daftar ini lengkap.

| Tempat | Sekarang | Menjadi | Alasan |
|---|---|---|---|
| Semua kalimat | "Sekolah anda…" | "Sekolah Anda…" | Ejaan (fondasi §11) |
| Tooltip tombol Detail saat terkunci | "Sekolah anda sudah masuk ke pemeringkatan" | "Data sudah dikirim dan tidak dapat diubah." | K1 |
| Informasi untuk `SudahPengurutan` di tahap 1 | "…tidak dapat melakukan perubahan karena data telah masuk ke dalam proses pemeringkatan." | "Sekolah Anda sudah melakukan submit." (kalimat tahap lain yang sudah ada) | K1 |
| Informasi Revisi Data | "Baris dengan latar belakang biru menunjukkan data yang dapat direvisi." | "Baris bertanda Perlu revisi menunjukkan data yang dapat direvisi." | Penanda tidak hanya warna |
| Toast SSO | "SSO Error", "Login SSO gagal" | "Masuk lewat SSO gagal" | Bahasa Indonesia; pesan isinya tetap |
| Konfirmasi simpan rehab, kurang dari 6 foto | "Anda hanya mengunggah n foto dari 6 foto yang direkomendasikan…" | Dihapus; diganti pesan "Foto belum lengkap. Belum ada: {sisi}." | K2 |
| Validasi simpan rehab | "Minimal harus ada 1 foto yang diunggah" | "Foto belum lengkap. Belum ada: {sisi}." | K2 |
| Teks alternatif gambar banner | "Educational Revitalization Program" | kosong (`alt=""`) | Gambar hiasan |

Istilah "Submit", "Upload", dan "Mapping" pada tombol dan judul **dibiarkan** karena sudah dikenal pengguna aplikasi ini; mengubahnya di luar lingkup tampilan (§9 butir 5).

### 7.3 Keadaan nonaktif

Semua kontrol yang sekarang nonaktif tetap nonaktif pada kondisi yang sama. Tampilannya diseragamkan dengan `LockedAction` (fondasi §8.4): kontrol tetap bisa difokus (`aria-disabled="true"`) dan alasannya tertulis dengan `text/secondary`, tidak hanya di tooltip.

| Kontrol | Kondisi nonaktif (tidak diubah) | Alasan yang ditampilkan |
|---|---|---|
| Ubah data tanah, unggah foto lahan | `flagSekolah` bukan `SudahTerpilih` dan tidak ada revisi | Data sudah dikirim dan tidak dapat diubah. |
| Isian Detail Pembangunan dan Detail Rehab | `hasLocked` dan bukan `canRevisi` | banner "Data Terkunci" yang sudah ada |
| Tombol Submit | sudah dikirim | Data sudah dikirim dan menunggu verifikasi. |
| Tombol Kirim di dialog | pernyataan belum dicentang | Centang pernyataan untuk mengirim. |
| Update Data dari Dapodik | selalu | Belum tersedia. |

### 7.4 Pesan galat

Pesan validasi sekarang berupa toast. Susunannya dipertahankan; tampilannya memakai `auro-toast` (sukses 5 detik, `role="status"`). Untuk pesan yang butuh tindakan (berkas ditolak, simpan gagal, kirim gagal), pesan yang sama juga tampil sebagai banner `status/danger` di dekat sumbernya dan bertahan sampai diperbaiki (fondasi §9.6: toast tidak untuk galat yang butuh tindakan). Ini penambahan tampilan, bukan perubahan alur.

## 8. Design system yang dipakai

Nilai di bawah sama dengan `00-fondasi.md` §9 (v0.2). **Bila ada perbedaan, fondasi yang berlaku.**

### 8.1 Warna

| Token Revit | Nilai | Dipakai di fitur ini |
|---|---|---|
| `bg/page`, `bg/surface` | `#ffffff` | Latar halaman, sidebar, bilah atas, kartu, input, dialog |
| `bg/subtle` | `#f7f7f7` | Kepala tabel, baris kelompok, isian baca saja, area unggah, panel info menu |
| `bg/hover` | `#f2f2f2` | Hover baris tabel dan butir menu; lintasan batang persen |
| `bg/inverse` | `#00274a` | Lapisan banner sambutan |
| `text/primary` | `#2a2a2a` | Judul, label, nilai, teks cap, isi banner |
| `text/secondary` | `#676767` | Subjudul, label kecil, keterangan, alasan nonaktif |
| `text/on-inverse` | `#ffffff` | Teks di banner sambutan |
| `text/link` / hover | `#2875b5` / `#01426a` | Lihat Dokumen, Sertifikat Tanah, Buka di Google Maps |
| `action/primary` / hover | `#01426a` / `#00274a` | Submit, Kirim, Simpan, Simpan Data, Simpan Revisi; penanda butir aktif |
| `action/danger` / hover | `#e31f26` / `#b1161c` | Tombol hapus foto di dialog konfirmasi |
| `border/subtle` | `#dddddd` | Tepi kartu, pemisah baris |
| `border/strong` | `#585e67` | Tepi input, radio, area unggah |
| `focus/ring` | `#01426a`, 3 px, jarak putih 2 px | Semua elemen yang bisa difokus |
| `status/neutral` | latar `#f7f7f7`, garis `#585e67` | Cap Menunggu, jenis menu, status tanah, Rusak Ringan |
| `status/info` | latar `#ebf3f9`, garis `#01426a` | Kartu Informasi, Data Telah Dikirim, Informasi Revisi Data, Data Terkunci (detail) |
| `status/warning` | latar `#fff0b2`, garis `#585e67` | Data terkunci (tahap), Permintaan Revisi, Mode Revisi, Informasi Validasi, cap Perlu revisi, tanpa GPS, Rusak Sedang |
| `status/success` | latar `#d6eac7`, garis `#447a1f` | Cap Siap, ikon terverifikasi, batang Capaian Verifikasi, Baik |
| `status/danger` | latar `#fbc6c6`, garis `#e31f26` | Banner galat, cap Ditolak, Rusak Berat |
| `basic/brand-primary-subtle` | `#2875b5` | Batang Tingkat Kesiapan dan Kelengkapan Berkas |
| `basic/brand-primary-muted` | `#ebf3f9` | Latar baris yang bisa direvisi |

Rasio kontras pasangan yang dipakai (rumus WCAG, dihitung 7 Des 2026):

| Pasangan | Rasio | Syarat | Hasil |
|---|---|---|---|
| `text/primary` di putih / `bg/subtle` | 14.35 / 13.40 | 4.5 | Lolos |
| `text/secondary` di putih / `bg/subtle` | 5.66 / 5.28 | 4.5 | Lolos |
| Putih di `action/primary` / di `bg/inverse` | 10.56 / 15.12 | 4.5 | Lolos |
| `text/link` di putih / `bg/subtle` | 4.88 / 4.56 | 4.5 | Lolos, tipis |
| Tautan di baris revisi dan banner info: `action/primary` di `#ebf3f9` | 9.41 | 4.5 | Lolos (`text/link` di sini 4.35, tidak dipakai) |
| Teks cap dan banner `#2a2a2a` di latar netral / info / peringatan / sukses / galat | 13.40 / 12.80 / 12.55 / 11.25 / 9.57 | 4.5 | Lolos |
| Garis cap netral `#585e67` di `#f7f7f7` / peringatan di `#fff0b2` | 6.10 / 5.72 | 3.0 | Lolos |
| Ikon dan garis sukses `#447a1f` di putih / di `#d6eac7` | 5.19 / 4.06 | 3.0 | Lolos |
| Garis galat `#e31f26` di `#fbc6c6` | 3.12 | 3.0 | Lolos, tipis |
| Batang `#2875b5` di lintasan `#f2f2f2` | 4.36 | 3.0 | Lolos |
| Batang `#447a1f` di lintasan `#f2f2f2` | 4.63 | 3.0 | Lolos |
| Ikon "Belum" `#585e67` di putih | 6.54 | 3.0 | Lolos |
| Pesan galat `#e31f26` di putih | 4.68 | 4.5 | Lolos, tipis |

Kuning `#fac200` tidak dipakai sebagai teks, ikon, atau garis (1.64 di putih).

### 8.2 Tipografi

Plus Jakarta Sans; IBM Plex Mono untuk nomor.

| Elemen | Token | Ukuran / tinggi baris | Bobot |
|---|---|---|---|
| Judul di bilah atas, "Detail Pembangunan", "Detail Rehab", judul banner sambutan | `type/h1` | 24 / 31 | 300 |
| Judul kartu ("Ringkasan Menu Bantuan", "Jenis Pembangunan", nama ruang), judul dialog | `type/h2` | 20 / 26 | 300 |
| Judul banner, label kolom, kepala tabel, nama kelompok, label opsi radio, teks tombol, nama sisi | `type/h3` | 16 / 24 | 700 |
| Isi, nilai, isian, pernyataan | `type/body` | 16 / 26 | 450 |
| Label kecil, keterangan, isi tabel, catatan Dapodik | `type/body-sm` | 14 / 20 | 450 |
| Teks cap | `type/caption` | 12 / 16 | 450, kapital, 0.05em |
| Angka ringkasan dan statistik | `type/display` | 32 / 42 | 300 |
| NPSN, kode rincian, nomor sertifikat, koordinat | `type/mono` | 14 / 20 | 500 |

Isian tidak pernah di bawah 16 px di ponsel. Angka di tabel memakai angka tabular.

### 8.3 Spasi & tata letak

Kisi dan titik putus halaman yang ada dipertahankan; yang diseragamkan jaraknya.

- Jarak antar kartu dalam satu halaman 24 px (`space/5`); padding kartu 24 px di desktop, 16 px di ponsel.
- Label → input 8 px; antar kolom isian 24 px; antar kelompok di dalam kartu 32 px dengan garis `border/subtle`.
- Baris tabel 48 px; kepala tabel 48 px.
- Target sentuh ≥ 44 × 44 px di ponsel, termasuk tombol ikon (hapus foto, buka/tutup ringkasan, perbesar/perkecil).
- Kisi foto: jumlah kolom per titik putus seperti sekarang, jarak 16 px.

### 8.4 Radius, border, elevasi

| Elemen | Sekarang | Tampilan baru |
|---|---|---|
| Kartu | sudut besar, bayangan lembut | `radius/md` 4 px, 1 px `border/subtle`, tanpa bayangan |
| Banner (informasi, revisi, terkunci, validasi) | kartu berlatar warna, sudut besar | 4 px, latar status subtle, garis kiri 4 px warna status |
| Lencana | pil bulat | Cap: `radius/sm` 2 px, garis 1.5 px, teks kapital kecil |
| Foto | sudut besar, bayangan saat hover | 4 px, 1 px `border/subtle`, tanpa bayangan |
| Batang persen | bulat penuh | sudut 2 px, tinggi 8 px (4 px di baris kelompok tabel) |
| Input, tombol, dialog | shadcn | bawaan Auro; dialog memakai `elevation/modal` |

### 8.5 Spesifikasi elemen per state

**Tombol**

| Varian | Dipakai | Default | Hover / tekan | Fokus | Memuat | Nonaktif |
|---|---|---|---|---|---|---|
| Primary | Submit, Kirim, Simpan, Simpan Data, Simpan Revisi | latar `action/primary`, teks putih 16/700, tinggi 48 px | latar `action/primary-hover` | `focus/ring` | label + `auro-loader` 16 px, lebar tetap, `aria-busy` | latar `#acc9e2` + alasan tertulis (§7.3) |
| Secondary | Batal, Kembali, Kamera, Tambah Foto, Upload Sertifikat, Lihat Form | latar putih, garis dan teks `action/primary` | latar `bg/hover` | `focus/ring` | sama | garis dan teks `texticon-disabled` + alasan |
| Ghost | Detail, Kembali ke Dokumen, Hapus semua filter, Ubah | teks `action/primary` | latar `bg/hover` | `focus/ring` | — | sama |
| Danger | Hapus foto (di dialog) | latar `action/danger`, teks putih | latar `#b1161c` | `focus/ring` | sama | — |

**Input, select, datepicker**

| State | Tampilan |
|---|---|
| Default | tinggi 48 px, latar `bg/surface`, garis 1 px `border/strong` |
| Hover | garis `text/secondary` |
| Fokus | garis 2 px `action/primary` + `focus/ring` |
| Galat | garis 2 px `#e31f26`, ikon galat, pesan `type/body-sm` di bawah, `aria-invalid` |
| Baca saja (Bangunan, Form Evaluasi Ya/Tidak, mode lihat) | latar `bg/subtle`, garis `border/subtle`, teks `text/primary` |

**Baris tabel menu**

| State | Tampilan |
|---|---|
| Default | latar `bg/surface`, garis bawah `border/subtle` |
| Hover | latar `bg/hover` |
| Bisa direvisi | latar `#ebf3f9`, garis kiri 4 px `action/primary`, cap "Perlu revisi" |
| Baris kelompok | latar `bg/subtle`, teks `type/h3`, dua batang 4 px |
| Memuat | `auro-skeleton` setinggi baris |

**Kartu foto** (foto lahan dan foto ruang)

| State | Tampilan |
|---|---|
| Default | pratinjau, nomor, (foto ruang) nama sisi, koordinat |
| Hover / fokus | garis 1 px `action/primary` / `focus/ring`; tanpa animasi |
| Mengunggah | batang progres `action/primary` di bawah judul bagian, "Mengunggah foto..." |
| Tanpa GPS (foto lahan) | cap `status/warning` "Tidak ada data GPS" |
| Terkunci | tombol hapus tidak tampil; klik tetap membuka penampil |

**Cap, banner, toast, dialog:** mengikuti fondasi §8.6 dan §9.6. Banner galat `role="alert"`; banner info dan peringatan `role="status"`.

### 8.6 Ikon

Ikon lucide yang sekarang dipakai diganti padanannya di `auro-icon` (`@alaskaairux/icons`, fondasi §9.7), ukuran 16/20/24 px. Tempat dan arti tiap ikon tidak berubah: beranda, daftar-dokumen, info, cek-lingkar, peringatan, segitiga-peringatan, jam, gembok, sekolah, dokumen, telepon, surat, orang, peta-penanda, gedung, bola-dunia, kamera, unggah, pensil, simpan, silang, panah-kiri, cari, urut, perbesar, perkecil, tautan-luar. Padanan yang tidak ada di pustaka digambar dengan ketebalan garis yang sama (≈ dicek saat mockup). Dua set ikon tidak dicampur dalam satu halaman.

### 8.7 Gerak

`motion/fast` (120 ms) untuk hover dan tekan; `motion/base` (200 ms) untuk buka/tutup ringkasan, laci sidebar, dan dialog. Efek gelembung dan sudut beranimasi pada foto dihapus. Progres unggah tetap bergerak walau `prefers-reduced-motion` aktif; yang lain berdurasi 0.

### 8.8 Yang sengaja tidak dipakai

Gradien pada banner sambutan, bayangan pada kartu, latar kartu berwarna sebagai satu-satunya pembeda, lencana pil, lingkaran berwarna di belakang ikon statistik, warna yang ditulis langsung di kode, dan hijau untuk hal yang belum diverifikasi.

### 8.9 Komponen

Pemetaan dari komponen yang dipakai sekarang ke fondasi §9.6:

| Sekarang (shadcn/ui) | Menjadi |
|---|---|
| Card | Panel Revit (garis tepi, tanpa bayangan) |
| Alert, kartu informasi berwarna | Banner (`auro-alert` ≈) |
| Badge | StatusStamp (cap) |
| Button | `auro-button` |
| Input, Select, DatePicker, Checkbox, RadioGroup | `auro-input`, `auro-select`, `auro-datepicker`, `auro-checkbox`, `auro-radio` |
| Table | `auro-table` untuk tabel kondisi ruang; tabel menu memakai tabel Revit karena punya baris kelompok dan urut |
| Dialog, AlertDialog | `auro-dialog` |
| Toast | `auro-toast` |
| Skeleton, Progress | `auro-skeleton`; batang persen Revit |
| Tooltip | `auro-popover`, ditambah teks tertulis untuk alasan nonaktif |
| DropdownMenu | `auro-dropdown` + `auro-menu` |
| Sidebar, Layout | Tetap komponen Revit; gaya §6.1 |

Usulan untuk fondasi (ditandai *usulan* sampai disetujui): batang persen (`ProgressBar`: isi, lintasan, angka tertulis); cap "Perlu revisi", "Siap", "Menunggu", "Ditolak", dan empat kondisi ruang; panel info `bg/subtle`.

## 9. Pertanyaan terbuka

1. **USL-00:** apakah BE bisa mengirim kode galat, nama sekolah, NPSN, dan nama dinas saat menolak SSO? Bila tidak, halaman memakai kalimat umum.
2. **Nomor foto bergeser saat foto dihapus.** Sekarang menghapus Foto #2 membuat Foto #3 menjadi #2. Dengan nama sisi (K2), foto "Kiri" akan berubah label menjadi "Belakang". Pilihannya: (a) biarkan, kepala sekolah mengunggah ulang sesuai urutan; (b) nomor tidak digeser, foto baru mengisi nomor yang kosong. Pilihan (b) mengubah perilaku, jadi butuh keputusan.
3. **Menu rehabilitasi yang sudah tersimpan dengan kurang dari enam foto** sebelum K2 berlaku: dibiarkan, atau diminta dilengkapi?
4. **Mode gelap.** Aplikasi punya tombol tema, fondasi belum punya nilai gelap (fondasi §16 butir 8). Tombol tetap ada; nilai gelap perlu ditetapkan sebelum tampilan baru dipasang, atau tombol disembunyikan sementara.
5. **Istilah "Submit", "Upload", "Mapping", "Sign Out".** Dibiarkan sesuai lingkup. Bila ingin diseragamkan ke bahasa Indonesia (fondasi §11), itu keputusan terpisah.
6. **Status `Tolak`** sekarang tampil sebagai "Menunggu". Desain menampilkannya sebagai cap "Ditolak". Setuju, atau tetap "Menunggu"?
7. **Verifikasi dinas: terjawab 8 Des 2026 (K7, `fitur-03-pemantauan-pemda.md` §2.3).** Dinas tidak memverifikasi; yang memverifikasi hanya direktorat. Kolom "Verifikasi" dan angka "Verifikasi Berkas: n%" di USL-02 berarti verifikasi pusat (`hasVervalPusat`), dan kartu Capaian Verifikasi di USL-01 juga. Tidak ada layar yang berubah: halaman sekolah memang hanya menampilkan verifikasi pusat. Di kode, `percentDinas` dihitung di baris kelompok `Dokumen.tsx` tetapi tidak dipakai; bisa dibuang.
8. **Nama dan petunjuk enam sisi** (§7.1): sesuai juknis, atau direktorat punya daftar sendiri?
9. **Komponen Auro atau token saja?** Sama dengan fondasi §16 butir 2. Fitur ini bisa dipasang dengan mengganti nilai tema shadcn/Tailwind ke token fondasi lebih dulu, lalu komponen menyusul.

Empat temuan di kode yang bukan urusan tampilan dicatat di catatan perubahan (status "sudah dikirim" dari `localStorage`, "Batalkan submit" tanpa panggilan server, Update Dapodik nonaktif, unggah berkas tanpa perpanjangan token). Tidak dirancang dan tidak diubah di sini.

## 10. Tugas uji pengguna

Karena alur tidak berubah, yang diuji adalah keterbacaan tampilan baru. 5 kepala sekolah yang sudah memakai halaman sekarang, di ponsel Android; bandingkan dengan tampilan lama.

| # | Tugas | Yang diamati | Metrik |
|---|---|---|---|
| 1 | "Lihat beranda. Apakah data Anda sudah dikirim? Sudah diverifikasi?" | Beda "dikirim" (biru) dan "terverifikasi" (hijau) | Jawaban benar; waktu |
| 2 | "Menu mana yang belum Anda unggah?" | Kolom Kelengkapan Berkas dengan ikon + teks | Menyebut menu yang benar; salah baca ikon |
| 3 | "Ada data yang diminta direvisi. Tunjukkan barisnya." | Cap "Perlu revisi" + latar baris | Menemukan tanpa bantuan |
| 4 | "Unggah foto ruang perpustakaan sampai lengkap." (di ruang sungguhan) | Daftar sisi, petunjuk foto berikutnya, nama sisi di kartu | Sisi yang salah urut; waktu sampai enam lengkap |
| 5 | "Mengapa tombol ini tidak bisa ditekan?" (Ubah tanah sesudah kirim) | Alasan nonaktif tertulis | Menyebut alasan tanpa hover |
| 6 | Baca layar di bawah sinar matahari (judul bobot 300, teks abu) | Keterbacaan | Skor 1–5; bila rendah, lihat fondasi §16 butir 9 |

Satu sesi singkat untuk USL-00 dengan 3 kepala sekolah: "Apa arti halaman ini, dan apa yang akan Anda lakukan?"

## 11. Checklist

| Item | Status |
|---|---|
| Sepuluh butir permintaan terpetakan ke rute yang ada (§1) | ✔ |
| Tata letak, urutan bagian, fitur, dan alur sama dengan `revit-fe-react` (§2.2, §6) | ✔ dari pembacaan kode; belum dibandingkan dengan aplikasi yang berjalan |
| Tidak ada halaman dipecah, digabung, atau dipindah; tidak ada endpoint baru | ✔ |
| Perubahan perilaku hanya tiga keputusan K1–K3 (§2.3) | ✔ |
| Tiap bagian punya tabel "sekarang → tampilan baru" (§6) | ✔ |
| Semua state yang sudah ada diberi tampilan (§5, §8.5) | ✔ |
| Teks tidak ditulis ulang; daftar teks yang berubah lengkap (§7.2) | ✔ |
| Kontras dihitung; pasangan tipis dicatat (§8.1) | ✔ |
| Status tidak hanya lewat warna; alasan nonaktif tertulis | ✔ |
| Target sentuh ≥ 44 px untuk tombol ikon | ✔ |
| Token dan komponen dari fondasi; yang baru ditandai usulan (§8.9) | ✔ |
| Tanpa gradien, bayangan kartu, lencana pil, emoji ikon | ✔ |
| Mode gelap | Belum: menunggu fondasi (§9 butir 4) |
| Kontrak komponen Auro dibaca di dokumentasinya | Belum |
| Mockup high-fi | Belum: langkah berikutnya |
