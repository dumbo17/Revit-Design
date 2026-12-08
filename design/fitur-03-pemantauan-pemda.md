# Fitur 03: Pemantauan Berkas oleh Pemda (tampilan baru untuk halaman yang sudah ada)

> **Status:** draf desain v0.4 (2026-12-08; K8–K10: istilah mengikuti aplikasi, ambang Tertinggal 7 hari, satu istilah "Verval Pusat"; K4: dinas hanya memantau; K5–K7: detail sekolah, persen verifikasi direktorat, beranda disesuaikan, tanpa verifikasi dinas) · **Fondasi:** `00-fondasi.md` v0.2 · **Rujukan PRD:** §8.1 fase A, §9 baris Dinas · **Dasar:** `revit-fe-react` commit `96cf4a7`, peran `dinas`
>
> **Aturan file ini:** sama dengan fitur 02. Tata letak dan isi halaman mengikuti halaman yang sudah ada di `revit-fe-react`. Yang diubah hanya desain dan tampilan. Perubahan perilaku hanya yang diputuskan pemilik produk: K4–K7 (§2.3).
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. ID layar memakai prefiks `PMD-`.

## 1. Ruang lingkup & peran

Peran: pegawai dinas pendidikan kabupaten/kota (pemda) yang masuk dengan email dan password. Di kode perannya `dinas` (PeranId `93001101`, atau diawali `930011` dan diakhiri `1`).

**Dinas tidak lagi mengusulkan dan tidak memeringkat sekolah. Dinas hanya memantau proses unggah berkas sekolah** (keputusan K4, 8 Des 2026).

| Yang dikerjakan pemda | Tempatnya di aplikasi sekarang | Layar |
|---|---|---|
| Masuk dengan akun dinas | `/login`, tab Dinas & Pusat → `/dinas/beranda` | fitur 01 (AUTH-01) |
| Melihat ringkasan wilayahnya | `/dinas/beranda` ("Dashboard Revitalisasi") | PMD-01 |
| Memantau unggah berkas dan persen verifikasi direktorat tiap sekolah, sampai tingkat menu | `/dinas/monitoring-berkas` ("Monitoring Berkas") | PMD-02 |
| Melihat detail satu sekolah: data sekolah, tanah, dan daftar menu | `/dinas/perencanaan/:id` (halaman detail yang sudah ada) | PMD-03 |
| Melihat berkas dan foto satu menu, hanya baca | `/dinas/perencanaan/rehab/:id`, `/dinas/perencanaan/pembangunan/:id` | PMD-04, PMD-05 |

**Dihapus dari desain** (ada di v0.1): Pengusulan Prioritas Awal, Detail Sekolah Usulan, Pemeringkatan Sekolah, dan Daftar Sekolah. Halaman detail sekolah, Detail Rehabilitasi, dan Detail Pembangunan sempat ikut keluar di v0.2 dan **masuk lagi di v0.3** (keputusan K5), sekarang dibuka dari Monitoring Berkas.

**Dinas tidak memverifikasi berkas** (keputusan K7). Verifikasi hanya oleh direktorat (pusat). Semua halaman dinas hanya baca.

**Di luar cakupan.** Halaman masuk dan registrasi dinas (fitur 01); menu **Pengguna** dan **Pengaturan**, yang mengurus akun; dan dinas provinsi bila halamannya berbeda.

**Catatan nama.** Berkas ini semula bernama `fitur-03-pengusulan-pemda.md`. Diganti karena pemda tidak lagi mengusulkan.

**Catatan terhadap fondasi.** Sama dengan fitur 02: kerangka halaman yang sudah ada dipertahankan. Yang diambil dari fondasi hanya §9 (token, tipografi, komponen), §8.6 (cap status), §11 (ejaan), dan §12 (aksesibilitas).

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-08. Referensi umum ada di `00-fondasi.md` §3.

### 2.1 Sumber

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| `revit-fe-react`, commit `96cf4a7` | dibaca 8 Des 2026 | **Sumber tata letak dan isi halaman.** Berkas: `App.tsx` (rute `/dinas/*`), `utils/roleRouting.ts`, `hooks/use-role-navigation.ts`, `components/templates/Layout.tsx`, `components/organisms/Sidebar.tsx`, `services/dinasApi.ts`, `pages/dinas/Dashboard.tsx`, `pages/dinas/MonitoringBerkas.tsx`, `pages/dinas/Perencanaan.tsx` (asal kolom persen verifikasi dan jumlah revisi), `pages/dinas/PerencanaanDetail.tsx`, `pages/dinas/DetailRehab.tsx`, `pages/dinas/DetailPembangunan.tsx`. |
| `00-fondasi.md` §9 (Auro Design System tema Alaska) | v0.2 | Sumber tampilan: token warna dan tipe, komponen, ikon. |
| `fitur-02-pengusulan.md` | v0.4 | Kerangka halaman, spesifikasi elemen per state (§8.5), keputusan K1. Bagian yang sama dirujuk, tidak ditulis ulang. |
| [Bisnis: Mulai 2026 sekolah bisa ajukan revitalisasi secara online](https://kabar24.bisnis.com/read/20251124/15/1931125/mulai-2026-sekolah-bisa-ajukan-revitalisasi-secara-online-lewat-aplikasi) | 24 Nov 2025 | Sekolah mengajukan sendiri lewat aplikasi. Sejalan dengan K4. |
| WCAG 2.2 (fondasi §3, §12) | Rekomendasi W3C | Kontras, fokus terlihat, status tidak hanya lewat warna, ukuran target. |

Juknis tahun program 2027 belum ditemukan. `revit-be` tidak dibaca dan aplikasinya tidak dijalankan; susunan halaman diturunkan dari kode FE.

### 2.2 Keadaan di kode sekarang

| Hal | Keadaan | Asal di kode |
|---|---|---|
| Menu samping dinas | Beranda; Perencanaan Thp 1 (Pengusulan Prioritas, Pemeringkatan Sekolah); Perencanaan Thp 2 (Daftar Sekolah); Pengguna; Pengaturan; FAQ; Sign Out. **Monitoring Berkas tidak ada di menu.** | `use-role-navigation.ts` |
| Rute Monitoring Berkas | `/dinas/monitoring-berkas` terdaftar untuk peran `dinas`, hanya bisa dibuka dengan mengetik alamatnya. | `App.tsx` |
| Data Monitoring Berkas | **Data contoh yang ditulis di berkas** (empat sekolah). Belum memanggil server. | `dummyData` di `MonitoringBerkas.tsx` |
| Susunan Monitoring Berkas | Judul → empat kartu angka → panel "Daftar Sekolah" berisi cari, filter Jenjang, filter Kabupaten/Kota, tombol Export, lalu tabel. Baris sekolah diklik untuk membuka "Daftar Kebutuhan Revitalisasi" sekolah itu. Tidak ada paginasi. | `MonitoringBerkas.tsx` |
| Kartu angka | Total Sekolah; Dokumen Lengkap (progres 100%); Belum Lengkap (< 100%); Perlu Revisi (selalu 0). | `stats` |
| Status menu | `Siap`, `Proses`, `Belum`, `Tolak`. | `getStatusBadge` |
| Kolom verifikasi | Hanya "Verval Pusat". Data punya `hasVervalDinas`, tetapi kolomnya tidak digambar. | tabel dalam |
| Tombol Export | Digambar, belum punya aksi. | `Button` tanpa `onClick` |
| Beranda | Empat kartu angka; Kuota per Bentuk Pendidikan dan Progres Verifikasi Dokumen berdampingan; Log Aktivitas Sekolah. Datanya dari server. | `Dashboard.tsx` |
| Persen verifikasi direktorat dan jumlah revisi | Sudah ada per sekolah di halaman Daftar Sekolah: `persentaseVervalDirektorat` (cap "N%") dan `jumlahRevisiMenu` (cap "N Revisi"), di kolom "Info Verifikasi". Tidak ada di data contoh Monitoring Berkas. | `Perencanaan.tsx` |
| Halaman detail | Detail sekolah (`PerencanaanDetail.tsx`) dibuka dari Daftar Sekolah dengan tombol "Detail"; dari tabel menunya ke Detail Rehabilitasi atau Detail Pembangunan, keduanya berlencana "Read Only". Monitoring Berkas tidak punya tautan ke sana. | `App.tsx`, `PerencanaanDetail.tsx` |

### 2.3 Keputusan pemilik produk

| # | Keputusan | Akibat di layar | Akibat di kode |
|---|---|---|---|
| K4 (8 Des 2026) | Tidak ada lagi pengusulan dan pemeringkatan oleh dinas pendidikan. Dinas hanya memantau proses unggah berkas sekolah. Halaman yang dipakai: **Monitoring Berkas**. | Menu dinas menjadi Beranda, Monitoring Berkas, Pengguna, Pengaturan, FAQ, Sign Out. Kelompok "Perencanaan Thp 1" dan "Perencanaan Thp 2" hilang. | Butir menu diganti di `use-role-navigation.ts`. Rute `/dinas/pengusulan`, `/dinas/perencanaan`, `/dinas/daftar-sekolah`, dan turunannya tidak lagi punya jalan masuk; dihapus atau dialihkan ke Monitoring Berkas (keputusan tim FE). `MonitoringBerkas.tsx` perlu disambung ke server (§9 butir 1). |

| K5 (8 Des 2026) | Monitoring Berkas diberi jalan ke **detail sekolah** dan menampilkan **persen verifikasi direktorat** per sekolah. | PMD-02: kolom "Verval Pusat" (batang + persen), cap "N Revisi" di bawah nama sekolah, kolom "Aksi" berisi tombol "Detail". PMD-03, PMD-04, PMD-05 masuk lagi; "Kembali" di PMD-03 menuju Monitoring Berkas. | Data Monitoring Berkas perlu `persentaseVervalDirektorat`, `jumlahRevisiMenu`, dan id sekolah. Rute `/dinas/perencanaan/:id`, `/rehab/:id`, `/pembangunan/:id` dipertahankan; tombol kembali diarahkan ke `/dinas/monitoring-berkas`. |
| K6 (8 Des 2026) | Beranda disesuaikan dengan peran memantau. Kartu yang tidak lagi relevan diganti. | PMD-01 (§6.2): keterangan "Sekolah diusulkan" diganti; kartu "Kuota per Bentuk Pendidikan" diganti "Progres Unggah per Jenjang"; panel baru "Sekolah yang Perlu Ditindaklanjuti". | Data beranda perlu tambahan (§6.2, tabel "Data yang dibutuhkan"). |
| K7 (8 Des 2026) | Verifikasi oleh dinas dihapus. Yang memverifikasi hanya direktorat. | Tidak ada kolom, angka, atau tombol verifikasi dinas di layar mana pun. Fitur 02 ikut disesuaikan (fitur 02 §9 butir 7). | `hasVervalDinas` dan `percentDinas` tidak lagi ditampilkan; penghapusan dari data diputuskan tim BE. |
| K8 (8 Des 2026) | Istilah mengikuti yang sudah ada di aplikasi, supaya cocok dengan BE. | Keterangan kartu Total Sekolah kembali "Sekolah diusulkan" (teks dan arti `statistics.totalSekolah` sekarang). "Sekolah sasaran" tidak dipakai. | Tidak ada. |
| K9 (8 Des 2026) | Sekolah disebut "Tertinggal" bila 7 hari tanpa unggahan. Sementara, sampai ada tenggat resmi. | Cap "Tertinggal" di panel Sekolah yang Perlu Ditindaklanjuti. | Ambang disimpan sebagai satu konstanta atau konfigurasi, supaya mudah diganti. |
| K10 (8 Des 2026) | Istilah verifikasi diseragamkan. Dipakai **"Verval Pusat"**: istilah yang sudah tampil di Monitoring Berkas dan halaman sekolah, dan sama dengan nama data `hasVervalPusat`. | Kolom tingkat sekolah di PMD-02 bernama "Verval Pusat"; di beranda "Status persetujuan direktorat" menjadi "Status verval pusat"; keterangan revisi "Pusat meminta revisi {n} menu". | Teks beranda diganti. |
| K15 (8 Des 2026, dari fitur 04) | Menu yang lewat tenggat revisi tanpa unggah ulang terkunci dan otomatis ditolak. Di PMD-03: banner revisi menyebut akibatnya; keadaan baru dengan cap "1 Menu Ditolak", banner galat, dan baris "Ditolak · lewat tenggat" (mockup `PMD-03b`). Dinas tetap hanya membaca. | | |

K4 menegaskan K1 fitur 02 (sekolah tidak diperingkat dinas) dan melangkah lebih jauh: dinas juga tidak memilih sekolah.

## 3. Keputusan desain (dan alasannya)

Keputusan 1–4 dan 6–8 fitur 02 §3 berlaku sama (satu layar untuk satu rute, hanya lapisan tampilan yang diganti, kartu bergaris tepi tanpa bayangan, status selalu ikon + teks, warna di kode diganti token, hiasan gerak dihapus, teks tidak ditulis ulang). Tambahan untuk fitur ini:

1. **Susunan Monitoring Berkas dipakai apa adanya, ditambah dua kolom dari K5.** Kartu angka, panel, filter sebaris, dan tabel yang bisa dibuka tetap di tempatnya. Kolom "Verval Pusat" dan "Aksi" diletakkan paling kanan, sesudah "Progress Berkas", supaya urutan kolom yang sudah ada tidak bergeser. Paginasi tidak ditambah.
2. **Baris sekolah dibuka dengan tombol, bukan hanya dengan klik baris.** Sekarang seluruh baris bisa diklik tetapi tidak bisa dicapai dengan keyboard. Chevron menjadi `<button>` dengan `aria-expanded` dan nama "Rincian {nama sekolah}"; klik di mana pun pada baris tetap berfungsi.
3. **Kartu angka tidak lagi diwarnai.** Sekarang tiap kartu punya ikon di kotak berlatar warna. Diganti garis kiri 4 px dan ikon 20 px `text/secondary`: `action/primary` untuk Total, `status/info` untuk Dokumen Lengkap, `border/strong` untuk Belum Lengkap, garis `border/strong` dengan ikon peringatan untuk Perlu Revisi. "Dokumen Lengkap" tidak hijau, karena lengkap diunggah belum berarti disetujui (fitur 02 §3 butir 5).
4. **Hijau hanya untuk Verval Pusat.** Kolom "Kelengkapan Berkas" memakai ikon netral dan biru info; kolom "Verval Pusat" yang memakai hijau.
5. **Empat status menu menjadi empat cap yang berbeda bentuk isinya, bukan hanya warnanya:** Siap (`status/info` + cek), Proses (`status/neutral` + jam), Belum (`status/neutral`, tanpa ikon), Tolak (`status/danger` + silang).
6. **Batang Progress Berkas satu warna.** Isi `brand-primary-subtle`, angka `text/primary` di sampingnya. Angka 100% diberi bobot 700.
7. **Menu samping kembali satu tingkat.** Dengan K4 tidak ada lagi kelompok bertingkat; semua butir sejajar.
8. **Di beranda, titik berkedip di Log Aktivitas dihapus.** Cap status di kanan baris (yang sudah ada) diberi ikon; artinya sama dengan titik itu.
9. **Dua batang, dua warna, dua arti.** Progress Berkas (yang diunggah sekolah) biru `brand-primary-subtle`; Verval Pusat (yang disetujui pusat) hijau `status/success`. Pembedanya bukan hanya warna: tiap batang punya kepala kolom dan angka persen sendiri.
10. **Jumlah revisi menempel di nama sekolah,** sebagai cap peringatan "N Revisi" dengan ikon, bukan kolom tersendiri. Hanya muncul bila ada revisi, jadi baris yang perlu perhatian terlihat saat tabel dipindai.
11. **Beranda menjawab tiga pertanyaan pemantau, berurutan dari atas:** seberapa jauh unggahan (kartu angka, per jenjang), seberapa jauh verifikasi direktorat, dan sekolah mana yang harus dihubungi. Panel "Sekolah yang Perlu Ditindaklanjuti" adalah satu-satunya bagian beranda yang berujung tindakan, jadi tombol "Detail" ada di situ.
12. **Halaman detail hanya baca.** Tidak ada tombol ubah, verifikasi, atau revisi bagi dinas (K7). Cap "Read Only" di Detail Rehabilitasi dan Detail Pembangunan dipertahankan.

## 4. User flow

```mermaid
flowchart TD
  L[⬚ AUTH-01 Masuk, tab Dinas & Pusat] -->|kredensial salah| LE[⚠ pesan galat di halaman masuk]
  L --> B[⬚ PMD-01 Beranda]
  B -->|gagal memuat| BE[⚠ banner galat di tempat isi]
  B --> M[⬚ PMD-02 Monitoring Berkas]
  M --> F[Cari / filter Jenjang / filter Kabupaten-Kota]
  F -->|tidak ada yang cocok| K[⚠ baris: Tidak ada data yang ditemukan]
  B -->|Detail di Sekolah yang Perlu Ditindaklanjuti| D
  M --> R[Buka baris sekolah → Daftar Kebutuhan Revitalisasi]
  M -->|Detail| D[⬚ PMD-03 Detail sekolah]
  D -->|Kembali| M
  D -->|Detail menu rehabilitasi| DR[⬚ PMD-04 Detail Rehabilitasi, hanya baca]
  D -->|Detail menu pembangunan| DP[⬚ PMD-05 Detail Pembangunan, hanya baca]
  DR -->|Kembali ke Daftar| D
  DP -->|Kembali ke Daftar| D
  D -->|data tidak ada| DK[⚠ pesan di tengah + Kembali]
  R -->|sekolah tanpa menu| RK[⚠ baris: Tidak ada data revitalisasi]
  M --> E[Export]
  M -->|gagal memuat ≈| ME[⚠ banner galat + Coba lagi]
```

State "gagal memuat" dan "memuat" untuk Monitoring Berkas belum ada di kode karena halamannya belum memanggil server; digambar di sini supaya siap saat disambung (≈).

## 5. Daftar layar

| ID | Layar | Rute | State |
|---|---|---|---|
| PMD-01 | Beranda | `/dinas/beranda` | memuat (skeleton), gagal memuat, tidak ada data, isi; per jenjang kosong; tidak ada sekolah yang perlu ditindaklanjuti; log aktivitas kosong |
| PMD-02 | Monitoring Berkas | `/dinas/monitoring-berkas` | isi dengan semua baris tertutup, satu atau lebih baris terbuka, sekolah tanpa menu, filter tanpa hasil; (≈) memuat, gagal memuat |
| PMD-03 | Detail sekolah | `/dinas/perencanaan/:id` | memuat, data tidak ada, isi; dengan/tanpa banner revisi; baris menu biasa, perlu revisi, galat; filter tanpa hasil, ditolak karena lewat tenggat (K15) |
| PMD-04 | Detail Rehabilitasi | `/dinas/perencanaan/rehab/:id` | memuat, data tidak ada, isi; dengan/tanpa Form PUPR; penampil foto |
| PMD-05 | Detail Pembangunan | `/dinas/perencanaan/pembangunan/:id` | memuat, data tidak ada, isi; dengan/tanpa Informasi Bangunan; penampil foto |

## 6. Wireframe

Data contoh fiktif: Dinas Pendidikan Kabupaten Gunungkidul; sekolah contoh SDN 2 Wonosari, NPSN 20312345.

### 6.1 Kerangka halaman

Sama dengan fitur 02 §6.1, dengan menu peran dinas sesudah K4:

```
┌──────────────────┬───────────────────────────────────────────────────────────┐
│ [Logo]           │ [≡]                                    [tema] [avatar ▾]  │
│ Revitalisasi     ├───────────────────────────────────────────────────────────┤
│ Sekolah          │                                                           │
│                  │  (isi halaman)                                            │
│ ▌Beranda         │                                                           │
│  Monitoring      │                                                           │
│  Berkas          │                                                           │
│  Pengguna        │                                                           │
│  Pengaturan      │                                                           │
│ ──────────────── │                                                           │
│  FAQ             │                                                           │
│  Sign Out        │                                                           │
└──────────────────┴───────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Butir menu | dua kelompok bertingkat untuk perencanaan | **K4:** satu butir "Monitoring Berkas" menggantikan keduanya; ikon dokumen |
| Bilah atas | tanpa judul: halaman dinas tidak mengirim judul ke `Layout` | Tetap tanpa judul; judul halaman di isi memakai `type/h1` |
| Lainnya | — | Sama dengan fitur 02 §6.1 |

### 6.2 PMD-01 Beranda

Susunan baru sesudah K6. Urutan: kartu angka → dua panel berdampingan → sekolah yang perlu ditindaklanjuti → log aktivitas.

```
Dashboard Revitalisasi
Ringkasan progres unggah berkas dan verifikasi satuan pendidikan

┌ Total Sekolah ──┐ ┌ Sudah Upload ───┐ ┌ Belum Upload ───┐ ┌ Progress Berkas ┐
│ 64              │ │ 41              │ │ 23              │ │ 58%             │
│ Sekolah         │ │ 64.1% dari      │ │ 35.9% dari      │ │ ▓▓▓▓▓▓░░░░      │
│ diusulkan       │ │ total           │ │ total           │ │                 │
└─────────────────┘ └─────────────────┘ └─────────────────┘ └─────────────────┘

┌ Progres Unggah per Jenjang ───────────┐ ┌ Progres Verifikasi Dokumen ─────────┐
│ Rata-rata kelengkapan berkas sekolah  │ │ Status verval pusat                 │
│ PAUD                              31% │ │ Sudah Disetujui                 38% │
│ ▓▓▓░░░░░░░  8 sekolah · 1 lengkap     │ │ Belum Disetujui                 62% │
│ SD                                62% │ │ [✓ 16 Disetujui] [◷ 25 Menunggu]    │
│ ▓▓▓▓▓▓░░░░  38 sekolah · 9 lengkap    │ │                                     │
│ SMP                               57% │ │                                     │
│ ▓▓▓▓▓▓░░░░  18 sekolah · 4 lengkap    │ │                                     │
└───────────────────────────────────────┘ └─────────────────────────────────────┘

┌ Sekolah yang Perlu Ditindaklanjuti ─────────────────── [Lihat semua sekolah] ┐
│ Ada permintaan revisi, belum mulai mengunggah, atau lama tidak mengunggah    │
│ Nama Sekolah     │ NPSN     │ Keadaan        │ Keterangan            │ Progress │ Aksi
│ SMPN 1 Playen    │ 20215044 │ [! 2 REVISI]   │ Pusat meminta revisi… │ ▓▓░ 50%  │ ◉ Detail
│ TK Negeri Pemb…  │ 69874120 │ [BELUM MULAI]  │ Belum ada berkas …    │ ░░░  0%  │ ◉ Detail
│ SDN Siraman 2    │ 20312390 │ [◷ TERTINGGAL] │ Tidak ada unggahan …  │ ▓░░ 40%  │ ◉ Detail
└─────────────────────────────────────────────────────────────────────────────┘

┌ Log Aktivitas Sekolah ──────────────────────────────────────────────────────┐
│ Update terkini dari sekolah-sekolah                                         │
│ SDN 2 Wonosari mengunggah Form Evaluasi Tingkat Kerusakan      [✓ BERHASIL] │
│ SMPN 1 Playen belum melengkapi foto ruang                        [◷ PENDING]│
│ SDN Karangrejek 1 diminta merevisi foto ruang kelas     [! PERLU PERHATIAN] │
└─────────────────────────────────────────────────────────────────────────────┘
```

**Apa yang berubah karena K6, dan alasannya**

| Bagian | Sebelum | Sesudah | Alasan |
|---|---|---|---|
| Subjudul halaman | "Ringkasan progres dan kuota revitalisasi satuan pendidikan" | "Ringkasan progres unggah berkas dan verifikasi satuan pendidikan" | Dinas tidak lagi mengurus kuota |
| Kartu Total Sekolah, keterangan | "Sekolah diusulkan" | Tetap (K8) | Teks aplikasi dan arti angka dari BE; sekolah tetap diusulkan, hanya bukan oleh dinas |
| Kartu Sudah Upload, Belum Upload, Progress Berkas | — | Tetap | Inilah yang dipantau |
| Kuota per Bentuk Pendidikan | daftar jenjang + jumlah kuota | **Diganti** "Progres Unggah per Jenjang": per jenjang, batang rata-rata kelengkapan berkas, jumlah sekolah, dan berapa yang sudah lengkap | Kuota dipakai untuk memilih sekolah; pemantau perlu tahu jenjang mana yang tertinggal |
| Progres Verifikasi Dokumen | subjudul "Status persetujuan direktorat" | Isi tetap; subjudul "Status verval pusat" (K10) | Sudah menampilkan verifikasi pusat; sejalan dengan K5 dan K7 |
| Sekolah yang Perlu Ditindaklanjuti | tidak ada | **Baru.** Paling banyak lima sekolah, diurutkan: ada revisi (terbanyak dulu) → belum mulai (0%) → tertinggal. Tiap baris punya "Detail" ke PMD-03; "Lihat semua sekolah" ke PMD-02 | Beranda sebelumnya hanya angka gabungan; pemantau tidak tahu sekolah mana yang harus dihubungi |
| Log Aktivitas Sekolah | — | Tetap | Masih relevan |

**Yang dipertimbangkan tetapi tidak dipakai:** kartu "Perlu Revisi" kelima di baris atas (angkanya sudah ada di Monitoring Berkas dan di panel tindak lanjut; lima kartu membuat baris turun di laptop 1366 px); diagram lingkaran status menu (empat irisan kecil sulit dibandingkan; angka dan batang lebih cepat dibaca); hitung mundur tenggat unggah (tanggal tenggat tidak ada di data; §9 butir 9).

**Data yang dibutuhkan** (bentuk `DashboardData` sekarang → tambahan)

| Bagian | Sudah ada | Perlu ditambah |
|---|---|---|
| Empat kartu | `statistics.totalSekolah`, `sudahUploadVerval`, `belumUpload`, `progressKeseluruhan` | — |
| Progres Unggah per Jenjang | — | per jenjang: jumlah sekolah, jumlah yang 100%, rata-rata `persentaseBerkas` |
| Progres Verifikasi Dokumen | `progress.uploadDokumen` | — |
| Sekolah yang Perlu Ditindaklanjuti | per sekolah sudah ada di daftar sekolah: `persentaseBerkas`, `jumlahRevisiMenu` | tanggal unggahan terakhir per sekolah, untuk "Tertinggal" (7 hari tanpa unggahan, K9). Tanpa itu, panel tetap bisa tampil dengan dua keadaan pertama |
| Log Aktivitas | `recentActivities` | — |

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Judul halaman dan subjudul | 30 px tebal | `type/h1` + `type/body` `text/secondary` |
| Empat kartu angka | kartu berbayang, garis kiri berwarna, angka hijau/merah, ikon berwarna | Panel bergaris tepi; garis kiri 4 px (`action/primary` total dan progres, `status/info` sudah, `border/strong` belum); angka `type/display` `text/primary`; ikon 20 px `text/secondary` |
| Batang Progress Berkas | batang shadcn | Batang persen Revit 8 px, isi `brand-primary-subtle` |
| Progres Unggah per Jenjang | (kartu kuota: baris berbingkai bulat, lingkaran ikon, lencana besar) | Daftar bergaris pemisah; nama jenjang dan persen `type/h3`; batang 8 px `brand-primary-subtle`; keterangan `type/body-sm` `text/secondary` |
| Progres Verifikasi Dokumen | angka hijau dan kuning, batang kuning, kotak berlatar warna | Angka `text/primary` 700; batang "Sudah Disetujui" `status/success`, "Belum Disetujui" `border/strong`; dua kotak `bg/subtle` dengan ikon + angka + label |
| Sekolah yang Perlu Ditindaklanjuti | — | Tabel Revit; cap keadaan: "N Revisi" `status/warning` + ikon peringatan, "Belum mulai" `status/neutral`, "Tertinggal" `status/neutral` + ikon jam; tombol ghost "Detail" + ikon mata; tombol secondary "Lihat semua sekolah" |
| Log Aktivitas | baris berbingkai, titik berkedip, lencana pil | Daftar bergaris pemisah; cap status dengan ikon; waktu `type/body-sm` |
| Per jenjang kosong / tidak ada yang perlu ditindaklanjuti | — | Satu baris `text/secondary`: "Belum ada data jenjang" / "Tidak ada sekolah yang perlu ditindaklanjuti" (≈ teks baru) |
| Gagal memuat | teks merah di tengah | Banner galat `role="alert"`; kalimat tidak diubah |

### 6.3 PMD-02 Monitoring Berkas

```
Monitoring Berkas
Pantau progres kelengkapan dokumen sekolah

┌ ▤ 8            ┐ ┌ ✓ 2             ┐ ┌ ◷ 6            ┐ ┌ ! 2            ┐
│ Total Sekolah  │ │ Dokumen Lengkap │ │ Belum Lengkap  │ │ Perlu Revisi   │
└────────────────┘ └─────────────────┘ └────────────────┘ └────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ Daftar Sekolah                                                              │
│ Status kelengkapan dokumen per sekolah                                      │
│ [⌕ Cari sekolah atau NPSN...        ] [Semua Jenjang ▾] [Semua Kabupaten ▾] [⭳ Export]
│ ┌───┬──────────┬────────────────┬───────┬───────────┬──────┬──────┬───────────┬─────────────┬────────┐
│ │   │ NPSN     │ Nama Sekolah   │Jenjang│ Kab./Kota │ Vol. │ Vol. │ Progress  │ Verifikasi  │ Aksi   │
│ │   │          │                │       │           │ Pemb.│ Rehab│ Berkas    │ Direktorat  │        │
│ ├───┼──────────┼────────────────┼───────┼───────────┼──────┼──────┼───────────┼─────────────┼────────┤
│ │ ⌄ │ 20312345 │ SDN 2 Wonosari │ [SD]  │ Gunungki… │  2   │  3   │ ▓▓▓▓░ 80% │ ▓▓░░░ 40%   │ Detail │
│ │   │          │ [! 1 REVISI]   │       │           │      │      │           │             │        │
│ │   │  ▤ Daftar Kebutuhan Revitalisasi                                                               │
│ │   │  No │ Nama Menu Revitalisasi     │ Jenis          │ Satuan │ Kelengkapan│ Verval │ Status    │
│ │   │     │                            │                │        │ Berkas     │ Pusat  │           │
│ │   │  1  │ Rehabilitasi ruang kelas 1 │ [REHABILITASI] │ Ruang  │ ✓ Sudah    │ ✓ Sudah│ [✓ SIAP]  │
│ │   │  2  │ Rehabilitasi ruang perpus… │ [REHABILITASI] │ Ruang  │ ✓ Sudah    │ ○ Belum│ [◷ PROSES]│
│ │   │  3  │ Pembangunan toilet 1       │ [PEMBANGUNAN]  │ Unit   │ ✕ Belum    │ ○ Belum│ [BELUM]   │
│ │ › │ 20312377 │ SDN Karangrej… │ [SD]  │ Gunungki… │  1   │  4   │ ▓▓▓░░ 60% │ ░░░░░  0%   │ Detail │
│ │ › │ 20312512 │ SDN Playen 3   │ [SD]  │ Gunungki… │  0   │  5   │ ▓▓▓▓▓100% │ ▓▓▓▓▓100%   │ Detail │
│ └───┴──────────┴────────────────┴───────┴───────────┴──────┴──────┴───────────┴─────────────┴────────┘
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Judul dan subjudul | 24 px tebal | `type/h1` + `type/body` `text/secondary` |
| Empat kartu angka | ikon di kotak berlatar warna, angka tebal | §3 butir 3: panel bergaris kiri 4 px; ikon 20 px; angka `type/display`; label `type/body-sm` `text/secondary` |
| Kepala panel | "Daftar Sekolah" + keterangan | `type/h2` + `type/body-sm` `text/secondary` |
| Cari | input dengan ikon, hanya `placeholder` | `auro-input` 48 px; `placeholder` tetap, ditambah `aria-label="Cari sekolah atau NPSN"` |
| Filter Jenjang, Kabupaten/Kota | select tanpa label | `auro-select` 48 px; `aria-label` sesuai placeholder-nya; pilihan tetap (Semua Jenjang, PAUD, SD, SMP, SMA, SMK, SLB) |
| Export | tombol garis tepi | `auro-button` secondary + ikon unduh |
| Kepala kolom pertama | kosong | Tetap kosong di layar; teks tersembunyi "Rincian" |
| Baris sekolah | seluruh baris bisa diklik; hover berlatar abu | Tetap; chevron menjadi tombol 44 px (§3 butir 2); baris terbuka berlatar `bg/subtle` |
| NPSN | huruf mono | `type/mono` |
| Jenjang | lencana garis tepi | Cap netral |
| Jml Volume Pembangunan / Rehab | angka di tengah | Angka rata kanan, `tabular-nums` |
| Progress Berkas | batang + persen | Batang 8 px lebar 64 px + angka (§3 butir 6) |
| **Verval Pusat (K5)** | tidak ada di halaman ini; di Daftar Sekolah berupa cap "N%" hijau/abu | Kolom baru: batang 8 px lebar 48 px, isi `status/success`, + angka persen. Artinya: bagian menu sekolah itu yang sudah disetujui direktorat (`persentaseVervalDirektorat`) |
| **Jumlah revisi (K5)** | tidak ada di halaman ini; di Daftar Sekolah cap "N Revisi" oranye | Cap `status/warning` + ikon peringatan "N Revisi" di bawah nama sekolah; hanya bila `jumlahRevisiMenu` > 0 |
| **Aksi (K5)** | tidak ada | Kolom baru paling kanan: tombol ghost "Detail" ke PMD-03, `aria-label="Detail {nama sekolah}"`. Klik tombol tidak ikut membuka baris |
| Kartu Perlu Revisi | selalu 0 | Jumlah sekolah yang `jumlahRevisiMenu` > 0 |
| Baris rincian | sel gabungan berlatar abu, judul kecil + ikon, tabel dalam berbingkai | Sel gabungan `bg/subtle`; judul `type/h3` + ikon dokumen; tabel dalam berlatar `bg/surface`, garis tepi `border/subtle` |
| Jenis | lencana dua warna | Cap netral; keduanya sama, teksnya yang membedakan |
| Kelengkapan Berkas, Verval Pusat | ikon centang hijau / silang merah saja | Ikon + teks "Sudah" / "Belum" (§3 butir 4) |
| Status | empat lencana berwarna | Empat cap (§3 butir 5) |
| Sekolah tanpa menu | "Tidak ada data revitalisasi" di tengah | Kalimat sama, `text/secondary` |
| Filter tanpa hasil | "Tidak ada data yang ditemukan" di tengah | Kalimat sama, `text/secondary`, tinggi baris 96 px |
| Memuat (≈) | belum ada | `auro-skeleton`: empat kartu, baris filter, lima baris tabel |
| Gagal memuat (≈) | belum ada | Banner galat + tombol secondary "Coba lagi" di tempat tabel |
| Ponsel | filter turun bertumpuk; tabel digulir mendatar | Tetap; kartu angka dua kolom; filter satu per baris; petunjuk "Geser tabel ke samping" di atas tabel (≈ teks baru) |

### 6.4 PMD-03 Detail sekolah

Halaman detail yang sudah ada (`PerencanaanDetail.tsx`), sekarang dibuka dari Monitoring Berkas dan dari beranda (K5). Isi dan urutannya tidak diubah.

```
[← Kembali]                                  [! SEKOLAH PERLU REVISI] [TERPILIH]
SDN 2 Wonosari
Detail informasi sekolah

┌ SDN 2 Wonosari ────────────────────────────────────── [AKREDITASI B] ───────┐
│ NPSN · Alamat · Kepala Sekolah · Telepon · Email                            │
│ Keterangan Wilayah 3T · Sinkronisasi 4 Semester · Penerima BOSP · Koordinat │
│ Siswa · Guru · Tahun Berdiri · Total Luas Tanah                             │
└─────────────────────────────────────────────────────────────────────────────┘
┌ ⓘ Informasi Revisi Dokumen ───────────────────────────── (bila ada) ───────┐
│ Sekolah ini memiliki dokumen yang perlu direvisi. …                         │
└─────────────────────────────────────────────────────────────────────────────┘
┌ Informasi Tanah/Lahan Berdasarkan Dapodik ──────────────────────────────────┐
│ Daftar Tanah/Lahan │ Tanah/Lahan 1: Status, Luas, Koordinat, Sertifikat,    │
│ ▌1. Pemkab …       │ Atas Nama, Tanggal Terbit, Lihat Dokumen, Foto Lahan   │
│  2. Pemdes …       │                                                        │
└─────────────────────────────────────────────────────────────────────────────┘
┌ Daftar Kebutuhan Revitalisasi ──────────────────────────────────────────────┐
│ [⌕ Cari berdasarkan nama atau satuan...                ] [Semua Status ▾]   │
│ No │ Nama Menu Revitalisasi ⇅ │ Jenis Revitalisasi ⇅ │ Satuan │ Kelengkapan │ Status ⇅ │ Aksi
│ ▓▓ Rehabilitasi ruang kelas, Jumlah: 2                 Kelengkapan Berkas: 100%           │
│ 1  │ Rehabilitasi ruang kelas 1 │ [REHABILITASI]     │ Ruang  │ ✓ Sudah     │ [SIAP]   │◉ Detail
│ 1 ▌│ Rehab. ruang perpustakaan 1 [PERLU REVISI]      │ Ruang  │ ✓ Sudah     │[MENUNGGU]│◉ Detail
│ 1 ▌│ Pembangunan toilet 1 [! GALAT]                  │ Unit   │ ✕ Belum     │[MENUNGGU]│◉ Detail
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Tombol Kembali | kembali ke Daftar Sekolah | **K5:** kembali ke Monitoring Berkas. Tombol secondary + ikon panah |
| Kepala halaman | lencana "Sekolah Perlu Revisi" dan status | Cap "Sekolah Perlu Revisi" `status/warning` + ikon; status: "Terpilih" `status/info`, lainnya `status/neutral` (sekarang hijau/merah) |
| Kartu sekolah | kartu berbayang, ikon berwarna | Panel; label `type/body-sm` `text/secondary`, nilai `type/body`; NPSN dan koordinat mono; empat angka `type/h2` |
| Keterangan Wilayah 3T | "Ya" berwarna merah tebal | "Ya" 700 `text/primary` + cap "3T" `status/info`; bukan merah, karena 3T adalah prioritas dan bukan galat |
| Informasi Revisi Dokumen | kartu oranye | Banner peringatan `role="status"`; kalimat tidak diubah |
| Informasi Tanah/Lahan | daftar di kiri, rincian di kanan, foto, penampil PDF | Tetap. Butir terpilih: latar `status/info` subtle + garis kiri 4 px `action/primary`; "Lihat Dokumen" tautan + ikon dokumen; kartu foto bergaris tepi dengan nama berkas, ukuran, koordinat mono atau cap "Tidak ada data GPS" |
| Tabel menu | sama pola dengan fitur 02 USL-02 bagian C, **tanpa kolom verifikasi dinas** (K7) | Tabel Revit fitur 02 §8.5: baris kelompok `bg/subtle` dengan batang 4 px `brand-primary-subtle` (sekarang `#22c55e`) |
| Baris galat (`hasError`) | latar merah tipis | Latar `status/danger` subtle + garis kiri 4 px `action/danger` + cap "Galat" (≈ teks baru, §7.2) |
| Baris bisa direvisi | latar oranye tipis | Latar `status/warning` subtle + garis kiri 4 px `border/strong` + cap "Perlu revisi" |
| Kelengkapan Berkas | ikon centang/silang saja | Ikon + teks "Sudah"/"Belum" |
| Status | "Siap" / "Menunggu" lencana | Cap: "Siap" `status/info`, "Menunggu" `status/neutral` |
| Aksi | "Detail" | Tombol ghost + ikon mata, ke PMD-04 (rehabilitasi) atau PMD-05 (pembangunan) |
| Memuat | skeleton kartu dan tabel | `auro-skeleton` |
| Data tidak ada | pesan di tengah + Kembali | Panel kosong dengan kalimat yang sama + tombol secondary |

Persen verifikasi direktorat sekolah ini **tidak ditambahkan** ke kepala PMD-03: halaman itu tidak menampilkannya sekarang, dan angkanya sudah terlihat di baris Monitoring Berkas tempat pengguna datang. Bila diinginkan di sini juga, lihat §9 butir 4.

### 6.5 PMD-04 Detail Rehabilitasi dan PMD-05 Detail Pembangunan

```
[←]  Detail Rehabilitasi                                          [READ ONLY]
     Data rehabilitasi (Hanya dapat dilihat)
┌ Informasi Sekolah ──────────────────────────────────────────────────────────┐
│ Nama Sekolah · NPSN · Nama Ruang · Nama Bangunan                            │
└─────────────────────────────────────────────────────────────────────────────┘
┌ Dokumen Form PUPR ───────────────────────────────────── (bila ada) ─────────┐
│ ▤ Form PUPR · Dokumen formulir PUPR                       [↗ Lihat Dokumen] │
└─────────────────────────────────────────────────────────────────────────────┘
┌ Foto/Dokumentasi Ruang ─────────────────────────────────────────────────────┐
│ [Foto #1] [Foto #2] [Foto #3] …   nama berkas · Ukuran · Tanggal · Waktu · ⌖│
└─────────────────────────────────────────────────────────────────────────────┘
[← Kembali ke Daftar]
```

Detail Pembangunan memakai kepala yang sama, lalu: Informasi Sekolah (Nama Sekolah, NPSN) → Jenis Pembangunan (nama + satu kalimat keterangan) → Informasi Tanah/Lahan (Atas Nama, Status Tanah, Luas Tanah, Nomor Sertifikat, Koordinat GPS + Lihat di Maps, Sertifikat Tanah + Lihat) → Informasi Bangunan (hanya jenis 2 dan 3) → Foto Tanah/Lahan + Lihat Fullscreen → Kembali ke Daftar.

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Kepala halaman | tombol ikon kembali, lencana "Read Only" | Tombol ikon 44 px berlabel; cap netral "Read Only" + ikon gembok |
| Kartu informasi | kartu berbayang, kisi label–nilai | Panel; label `type/body-sm` `text/secondary`, nilai `type/body`; NPSN dan koordinat mono |
| Form PUPR, Sertifikat Tanah | baris berlatar abu dengan ikon, tombol di kanan | Panel info `bg/subtle`; tombol secondary. "Lihat Dokumen" membuka tab baru, diberi ikon tautan-luar |
| Kartu foto ruang | muncul bertahap (animasi 500 ms berjeda), lencana "Foto #n" di atas gambar | Tanpa animasi masuk; nomor foto dan, bila K2 fitur 02 berlaku, nama sisinya di atas pratinjau; koordinat sebagai tautan mono |
| Penampil foto | dialog dengan gambar + Nama File, Ukuran, Tanggal Upload, Waktu Upload, Koordinat GPS, Buka di Google Maps | `auro-dialog`; isi dan urutan tetap (pola dialog: fitur 02 §8.5) |
| Pratinjau dokumen | dialog dengan "Buka di Tab Baru" | `auro-dialog`; tombol ghost + ikon tautan-luar |
| Kembali ke Daftar | kembali ke detail sekolah | Tetap; tombol secondary |
| Data tidak ada | pesan di tengah + Kembali | Panel kosong dengan kalimat yang sama + tombol secondary |

## 7. Aturan & teks khusus fitur

### 7.1 Cap status yang dipakai

| Teks (tidak diubah) | Sekarang | Cap |
|---|---|---|
| Siap | lencana hijau | `status/info` + ikon cek |
| Proses | lencana biru | `status/neutral` + ikon jam |
| Belum | lencana abu | `status/neutral` |
| Tolak | lencana merah | `status/danger` + ikon silang |
| SD, SMP, … (jenjang) | lencana garis tepi | `status/neutral` |
| Pembangunan, Rehabilitasi | lencana tema / abu | `status/neutral` |
| N Revisi (PMD-01, PMD-02), Sekolah Perlu Revisi, Perlu revisi (PMD-03) | lencana oranye | `status/warning` + ikon peringatan |
| Belum mulai / Tertinggal (PMD-01, teks baru; Tertinggal = 7 hari tanpa unggahan, K9) | — | `status/neutral` / `status/neutral` + ikon jam |
| Menunggu (PMD-03) | lencana abu | `status/neutral` |
| Terpilih (PMD-03) | lencana hijau | `status/info` |
| Galat (PMD-03, ≈ teks baru) | — | `status/danger` + ikon peringatan |
| Read Only (PMD-04, PMD-05) | lencana garis tepi | `status/neutral` + ikon gembok |
| Berhasil / Pending / Perlu Perhatian (beranda) | lencana tema / abu / merah | `status/success` / `status/neutral` + jam / `status/danger` + peringatan |

"Siap" memakai biru info, bukan hijau, dengan alasan yang sama seperti di fitur 02: menu yang siap belum tentu disetujui pusat.

### 7.2 Teks yang berubah

| Tempat | Sekarang | Menjadi | Alasan |
|---|---|---|---|
| Menu samping | Perencanaan Thp 1 (Pengusulan Prioritas, Pemeringkatan Sekolah), Perencanaan Thp 2 (Daftar Sekolah) | Monitoring Berkas | K4 |
| Kepala kolom chevron | kosong | teks tersembunyi "Rincian" | Pembaca layar |
| Tombol chevron | tanpa nama | `aria-label="Rincian {nama sekolah}"` | Nama tombol |
| Cari dan dua filter | hanya placeholder | `aria-label` berisi kata yang sama | Nama isian |
| Kelengkapan Berkas, Verval Pusat | ikon saja | ikon + "Sudah" / "Belum" | Status tidak hanya lewat warna |
| PMD-02, kepala kolom | — | "Verval Pusat", "Aksi" | K5; istilah K10 |
| PMD-01, subjudul Progres Verifikasi Dokumen | "Status persetujuan direktorat" | "Status verval pusat" | K10 |
| PMD-02, tombol baris | — | "Detail" | K5; sama dengan tombol di Daftar Sekolah |
| PMD-02, di bawah nama sekolah | — | "N Revisi" | K5; sama dengan cap di Daftar Sekolah |
| PMD-01, subjudul | "Ringkasan progres dan kuota revitalisasi satuan pendidikan" | "Ringkasan progres unggah berkas dan verifikasi satuan pendidikan" | K6 |
| PMD-01, kartu kiri | "Kuota per Bentuk Pendidikan" / "Distribusi kuota berdasarkan jenjang" | "Progres Unggah per Jenjang" / "Rata-rata kelengkapan berkas sekolah di tiap jenjang"; baris: "{n} sekolah · {m} sudah lengkap" | K6 |
| PMD-01, panel baru | — | "Sekolah yang Perlu Ditindaklanjuti" / "Ada permintaan revisi, belum mulai mengunggah, atau lama tidak mengunggah"; kolom Nama Sekolah, NPSN, Keadaan, Keterangan, Progress Berkas, Aksi; cap "N Revisi", "Belum mulai", "Tertinggal"; keterangan "Pusat meminta revisi {n} menu", "Belum ada berkas yang diunggah", "Tidak ada unggahan sejak {n} hari lalu"; tombol "Lihat semua sekolah" | K6 |
| PMD-03, baris galat | latar merah saja | cap "Galat" (≈) | Status tidak hanya lewat warna |
| Di atas tabel, ponsel | — | "Geser tabel ke samping untuk melihat kolom lain." (≈) | Kolom di kanan tidak terlihat |

Teks lain, termasuk "Export", "Progress Berkas", "Verval Pusat", "Tolak", "Read Only", tidak diubah. "Verval Pusat" dipakai di dua tingkat: per menu (Sudah/Belum) dan per sekolah (persen); K10.

### 7.3 Keadaan nonaktif

| Elemen | Kapan nonaktif | Tampilan |
|---|---|---|
| Export | saat mengekspor (≈, sesudah tombol punya aksi) | label + `auro-loader`, lebar tetap, `aria-busy` |
| Export | bila tidak ada baris | `aria-disabled` + keterangan tertulis "Tidak ada data untuk diekspor" (≈) |

### 7.4 Pesan galat

Monitoring Berkas belum punya pesan galat karena belum memanggil server. Saat disambung, pakai pola beranda: banner galat `role="alert"` berisi pesan dari server, dengan tombol "Coba lagi" (≈).

## 8. Design system yang dipakai

Token, tipografi, spasi, radius, gerak, dan pemetaan komponen sama dengan `fitur-02-pengusulan.md` §8, yang nilainya dari `00-fondasi.md` §9. **Bila berbeda, fondasi yang berlaku.** Di bawah hanya yang khas fitur ini.

### 8.1 Warna

| Token Revit | Nilai | Dipakai di fitur ini |
|---|---|---|
| `bg/surface` | `#ffffff` | Halaman, panel, sel tabel, tabel dalam |
| `bg/subtle` | `#f7f7f7` | Kepala tabel, baris terbuka dan sel rinciannya, kotak Disetujui/Menunggu |
| `bg/hover` | `#f2f2f2` | Hover baris dan butir menu; lintasan batang |
| `text/primary` | `#2a2a2a` | Semua angka, termasuk persentase |
| `text/secondary` | `#676767` | Subjudul, label kartu, keterangan, pesan kosong |
| `action/primary` | `#01426a` | Butir menu aktif, garis kiri kartu total, tombol |
| `brand-primary-subtle` | `#2875b5` | Isi batang persen; ikon "Sudah" di Kelengkapan Berkas |
| `status/success` / subtle | `#447a1f` / `#d6eac7` | Verval Pusat "Sudah", isi batang Verval Pusat, Sudah Disetujui, Berhasil |
| `status/warning` subtle | `#fff0b2` | Cap "N Revisi", "Sekolah Perlu Revisi"; banner revisi; latar baris perlu revisi |
| `status/danger` / subtle | `#e31f26` / `#fbc6c6` | Tolak, Perlu Perhatian, banner galat |
| `status/info` subtle | `#ebf3f9` | Cap Siap |
| `border/subtle` / `border/strong` | `#dddddd` / `#585e67` | Garis panel dan baris / garis cap, input, ikon "Belum" |

Kontras (dihitung dengan rumus WCAG 2.x):

| Pasangan | Rasio | Ambang | Hasil |
|---|---|---|---|
| `text/primary` di `bg/surface` / `bg/subtle` | 14,35 / 13,40 | 4,5 | Lolos |
| `text/primary` di `status/info` subtle (cap Siap) | 12,80 | 4,5 | Lolos |
| `text/primary` di `status/danger` subtle (cap Tolak) | 9,57 | 4,5 | Lolos |
| `text/secondary` di `bg/surface` / `bg/subtle` | 5,66 / 5,28 | 4,5 | Lolos |
| `brand-primary-subtle` (isi batang) di `bg/hover` (lintasan) | 4,36 | 3,0 | Lolos |
| `brand-primary-subtle` (ikon Sudah) di `bg/surface` | 4,88 | 3,0 | Lolos |
| `status/success` (ikon Verval) di `bg/surface` | 5,19 | 3,0 | Lolos |
| `status/success` (isi batang Verval Pusat) di `bg/hover` (lintasan) | 4,63 | 3,0 | Lolos |
| `text/primary` di `status/warning` subtle (cap Revisi, banner, baris perlu revisi) | 12,55 | 4,5 | Lolos |
| `border/strong` (ikon Belum) di `bg/surface` | 6,54 | 3,0 | Lolos |

### 8.2 Elemen khas fitur ini, per state

**Baris sekolah**

| State | Tampilan |
|---|---|
| Tertutup | `bg/surface`, chevron kanan, `aria-expanded="false"` |
| Hover | `bg/hover`, kursor tangan |
| Terbuka | `bg/subtle`, chevron bawah, `aria-expanded="true"`; baris rincian tepat di bawahnya |
| Fokus (tombol chevron) | `focus/ring` |
| Memuat (≈) | lima baris `auro-skeleton` |
| Tombol "Detail" di baris | ghost 44 px; hover `bg/hover`; fokus `focus/ring`; kliknya tidak membuka baris |

**Batang Verval Pusat**

| State | Tampilan |
|---|---|
| 0% | lintasan `bg/hover` saja + "0%" |
| 1–99% | isi `status/success` + angka |
| 100% | isi penuh + angka (bobot biasa; tidak diberi cap, karena statusnya sudah terlihat di tabel menu) |

**Baris menu di PMD-03**

| State | Tampilan |
|---|---|
| Default / hover | `bg/surface` / `bg/hover` |
| Perlu revisi | latar `status/warning` subtle, garis kiri 4 px `border/strong`, cap "Perlu revisi" |
| Galat | latar `status/danger` subtle, garis kiri 4 px `action/danger`, cap "Galat" |
| Baris kelompok | `bg/subtle`, nama + "Jumlah: n", "Kelengkapan Berkas: n%" + batang 4 px |

**Kartu angka**

| State | Tampilan |
|---|---|
| Default | panel, garis kiri 4 px, ikon 20 px, angka `type/display`, label `type/body-sm` |
| Memuat (≈) | `auro-skeleton` untuk angka dan label |

Kartu angka bukan tombol dan tidak menyaring tabel (sama dengan sekarang).

Tombol, isian, cap, banner, toast: fitur 02 §8.5.

### 8.3 Ikon

Ikon lucide diganti padanannya di `auro-icon`, tempat dan artinya tetap: dokumen, cek-lingkar, silang-lingkar, jam, peringatan, cari, unduh, chevron (kanan, bawah), sekolah, orang, mata, panah-kiri, pin-lokasi, gembok, tautan-luar, urut. Ukuran 16/20/24 px.

### 8.4 Yang sengaja tidak dipakai

Sama dengan fitur 02 §8.8, ditambah: titik berkedip, kotak berlatar warna di belakang ikon kartu, lencana berwarna penuh untuk status, dan hijau untuk "lengkap diunggah".

## 9. Pertanyaan terbuka

Terjawab 8 Des 2026: halaman detail dan persen verifikasi (K5), sisa pengusulan di beranda (K6), verifikasi dinas (K7), istilah sekolah (K8), ambang Tertinggal (K9), istilah verifikasi (K10).

1. **Monitoring Berkas belum tersambung ke server.** Halamannya menampilkan empat sekolah contoh dan Export belum punya aksi. Desain ini mengasumsikan datanya sama bentuknya dengan data contoh, ditambah `persentaseVervalDirektorat`, `jumlahRevisiMenu`, dan id sekolah (K5). Endpoint dan paginasi untuk kabupaten dengan ratusan sekolah perlu ditetapkan tim BE dan FE.
2. **Halaman lama dinas** (Pengusulan Prioritas, Pemeringkatan Sekolah, Daftar Sekolah): dihapus dari kode, atau dibiarkan tanpa jalan masuk? Halaman detailnya tetap dipakai (K5).
3. **Cap status "Terpilih"** di kepala PMD-03 berasal dari data pengusulan lama. Masih dikirim BE dan masih bermakna bagi pemantau?
4. **Persen verifikasi direktorat di PMD-03.** Sekarang hanya di Monitoring Berkas. Perlu juga di kepala halaman detail?
5. **Pengguna dan Pengaturan** untuk dinas: masuk fitur ini atau fitur tersendiri?
6. **Dinas provinsi.** Filter Kabupaten/Kota hanya berguna bagi provinsi; untuk dinas kabupaten isinya satu. Apakah provinsi memakai halaman yang sama?
7. **Teks berbahasa Inggris** ("Export", "Progress Berkas", "Pending", "Read Only", "Sign Out"): dibiarkan; sama dengan fitur 02 §9 butir 5.
8. **Mode gelap** dan **komponen Auro atau token saja:** sama dengan fitur 02 §9 butir 4 dan 9.
9. **Data baru untuk beranda** (§6.2): rekap per jenjang dan tanggal unggahan terakhir per sekolah belum ada di `DashboardData`. Ambang "Tertinggal" 7 hari tanpa unggahan (K9, sementara); diganti bila ada tenggat unggah resmi.
10. **Arti "Perlu Revisi" di kartu Monitoring Berkas:** desain ini menghitung sekolah yang punya minimal satu menu diminta revisi oleh direktorat.

## 10. Tugas uji pengguna

5 pegawai dinas pendidikan kabupaten/kota, di laptop kantor.

| # | Tugas | Yang diamati | Metrik |
|---|---|---|---|
| 1 | "Berapa sekolah yang berkasnya belum lengkap?" | Kartu angka tanpa warna | Jawaban benar; waktu |
| 2 | "Sekolah mana yang paling tertinggal unggahannya?" | Batang satu warna + angka | Jawaban benar |
| 3 | "Di SDN 2 Wonosari, menu mana yang belum diunggah?" | Membuka baris; kolom Kelengkapan Berkas ikon + teks | Menemukan tombol buka; menyebut menu yang benar |
| 4 | "Menu mana yang sudah diunggah tetapi belum diperiksa pusat?" | Beda Kelengkapan Berkas (biru) dan Verval Pusat (hijau) | Jawaban benar; salah baca |
| 5 | "Apa arti Siap, Proses, Belum, Tolak?" | Empat cap | Penjelasan peserta; bahan untuk memperjelas istilah |
| 6 | "Apakah Anda bisa mengubah berkas sekolah dari sini?" | Halaman tanpa tombol ubah | Menjawab tidak |
| 7 | "Dari beranda, sekolah mana yang perlu Anda hubungi hari ini, dan kenapa?" | Panel Sekolah yang Perlu Ditindaklanjuti | Menyebut sekolah dan alasannya tanpa membuka halaman lain |
| 8 | "Berapa persen berkas SMPN 2 Wonosari yang sudah diverval pusat?" | Beda batang Progress Berkas dan Verval Pusat | Jawaban benar (67%); salah baca ke kolom sebelah |
| 9 | "Buka foto ruang perpustakaan SDN 2 Wonosari." | Detail → tabel menu → Detail Rehabilitasi | Sampai di PMD-04; jumlah salah klik |

## 11. Checklist

| Item | Status |
|---|---|
| Keputusan K4 diterapkan: tanpa pengusulan dan pemeringkatan, hanya pemantauan | ✔ |
| K5: kolom Verval Pusat, cap revisi, tombol Detail; PMD-03, 04, 05 | ✔ |
| K6: beranda disesuaikan; kartu kuota diganti; panel tindak lanjut | ✔ desain; data tambahan belum ada (§9 butir 9) |
| K7: tidak ada verifikasi dinas di layar mana pun | ✔ |
| K8–K10: "Sekolah diusulkan", Tertinggal 7 hari, satu istilah "Verval Pusat" | ✔ |
| Susunan halaman sama dengan `revit-fe-react`, kecuali yang diubah K5 dan K6 (§2.2, §6) | ✔ dari pembacaan kode; aplikasi tidak dijalankan |
| Perubahan perilaku hanya K4–K7 | ✔ |
| Tiap bagian punya tabel "sekarang → tampilan baru" (§6) | ✔ |
| Teks tidak ditulis ulang; teks tambahan terdaftar (§7.2) | ✔ |
| Kontras dihitung (§8.1) | ✔ |
| Status tidak hanya lewat warna | ✔ |
| Target sentuh ≥ 44 px untuk tombol ikon | ✔ |
| Tanpa gradien, bayangan kartu, lencana pil, emoji ikon | ✔ |
| Data nyata untuk Monitoring Berkas | Belum: halaman masih memakai data contoh (§9 butir 1) |
| Pengguna dan Pengaturan | Belum: di luar cakupan |
| Mode gelap | Belum: menunggu fondasi |
| Mockup high-fi | ✔ `mockup/src/fitur-03-pemantauan-pemda/` |
