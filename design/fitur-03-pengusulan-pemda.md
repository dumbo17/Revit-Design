# Fitur 03: Pengusulan oleh Pemda (tampilan baru untuk alur yang sudah ada)

> **Status:** draf desain v0.1 (2026-12-08) · **Fondasi:** `00-fondasi.md` v0.2 · **Rujukan PRD:** §8.1 fase A, §9 baris Dinas · **Dasar:** `revit-fe-react` commit `96cf4a7`, peran `dinas`
>
> **Aturan file ini:** sama dengan fitur 02. Tata letak, fitur, dan alur mengikuti halaman yang sudah berjalan di `revit-fe-react`. Yang diubah hanya desain dan tampilan: warna, tipografi, spasi, bentuk komponen, ikon, state, dan aksesibilitas. Tidak ada halaman yang dipecah, digabung, atau dipindah, dan tidak ada perubahan perilaku.
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. ID layar memakai prefiks `PMD-`.

## 1. Ruang lingkup & peran

Peran: pegawai dinas pendidikan kabupaten/kota (pemda) yang masuk dengan email dan password. Di kode perannya `dinas` (PeranId `93001101`, atau diawali `930011` dan diakhiri `1`).

| Yang dikerjakan pemda | Tempatnya di aplikasi sekarang | Layar |
|---|---|---|
| Masuk dengan akun dinas | `/login`, tab Dinas & Pusat → `/dinas/beranda` | fitur 01 (AUTH-01) |
| Melihat ringkasan usulan wilayahnya | `/dinas/beranda` ("Dashboard Revitalisasi") | PMD-01 |
| Melihat sekolah yang membutuhkan revitalisasi, per jenjang | `/dinas/pengusulan` ("Pengusulan Prioritas Awal") | PMD-02 |
| Membuka data satu sekolah usulan | `/dinas/pengusulan/:id` ("Detail Sekolah Usulan") | PMD-03 |
| Memantau unggahan berkas dan verifikasi sekolah, tahap 1 | `/dinas/perencanaan` ("Pemeringkatan Sekolah") | PMD-04 |
| Memantau daftar sekolah tahap 2 | `/dinas/daftar-sekolah` ("Daftar Sekolah") | PMD-05 |
| Membuka kebutuhan revitalisasi satu sekolah | `/dinas/perencanaan/:id` | PMD-06 |
| Melihat isian rehabilitasi sekolah (baca saja) | `/dinas/perencanaan/rehab/:id` | PMD-07 |
| Melihat isian pembangunan sekolah (baca saja) | `/dinas/perencanaan/pembangunan/:id` | PMD-08 |

**Di luar cakupan.** Halaman masuk dan registrasi dinas (fitur 01); menu **Pengguna** (`/dinas/pengguna`) dan **Pengaturan** (`/dinas/pengaturan`), yang mengurus akun dan bukan pengusulan; halaman yang punya rute tetapi tidak ada di menu (`/dinas/pelaksanaan`, `/dinas/pelaporan`, `/dinas/monitoring-berkas`); `pages/dinas/ProfilSekolah.tsx`, yang tidak punya rute; dan peran dinas provinsi bila halamannya berbeda (tidak terlihat bedanya di kode FE).

**Catatan penomoran.** README semula merencanakan nomor 03 untuk "Persiapan & tolak bantuan". Pengusulan oleh pemda masih bagian fase A, jadi rencana lain bergeser satu nomor lagi.

**Catatan terhadap fondasi.** Sama dengan fitur 02: kerangka halaman yang sudah ada dipertahankan (§6.1). Yang diambil dari fondasi hanya §9 (token, tipografi, komponen), §8.6 (cap status), §11 (ejaan), dan §12 (aksesibilitas).

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-08. Referensi umum ada di `00-fondasi.md` §3.

### 2.1 Sumber

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| `revit-fe-react`, commit `96cf4a7` | dibaca 8 Des 2026 | **Sumber tata letak, fitur, dan alur.** Berkas: `App.tsx` (rute `/dinas/*`), `utils/roleRouting.ts`, `hooks/use-role-navigation.ts`, `components/templates/Layout.tsx`, `components/organisms/Sidebar.tsx`, `services/dinasApi.ts` (bentuk data beranda), dan `pages/dinas/{Dashboard,Pengusulan,PengusulanSekolah,Perencanaan,DaftarSekolah,PerencanaanDetail,DetailRehab,DetailPembangunan}.tsx`. |
| `00-fondasi.md` §9 (Auro Design System tema Alaska) | v0.2 | Sumber tampilan: token warna dan tipe, komponen, ikon. |
| `fitur-02-pengusulan.md` | v0.4 | Kerangka halaman, spesifikasi elemen per state (§8.5), dan keputusan K1 (sekolah tidak diperingkat dinas). Bagian yang sama dirujuk, tidak ditulis ulang. |
| [Antara: Bantul mengusulkan 60 sekolah ke Kemendikdasmen untuk direvitalisasi](https://jogja.antaranews.com/berita/807702/bantul-mengusulkan-60-sekolah-ke-kemendikdasmen-untuk-direvitalisasi) | 2025–2026 | Menyebut dinas kabupaten mengusulkan sekolah per jenjang (42 SD, 18 SMP) dan menunggu verifikasi pusat. Cocok dengan tab jenjang dan kuota di halaman yang berjalan. |
| [Bisnis: Mulai 2026 sekolah bisa ajukan revitalisasi secara online](https://kabar24.bisnis.com/read/20251124/15/1931125/mulai-2026-sekolah-bisa-ajukan-revitalisasi-secara-online-lewat-aplikasi) | 24 Nov 2025 | Sekolah mengajukan sendiri lewat aplikasi. Cocok dengan keadaan kode: dinas melihat dan memantau, tombol pilih dan ajukan disembunyikan. |
| WCAG 2.2 (fondasi §3, §12) | Rekomendasi W3C | Kontras, fokus terlihat, status tidak hanya lewat warna, ukuran target. |

Juknis tahun program 2027 belum ditemukan; yang ada di pencarian baru juknis TA 2025. `revit-be` tidak dibaca dan aplikasinya tidak dijalankan; susunan halaman diturunkan dari kode FE.

### 2.2 Alur yang berjalan (tidak diubah)

```mermaid
flowchart TD
  L[/login: email + password/] --> B[/dinas/beranda/]
  B --> P[/dinas/pengusulan: tab jenjang → 3 kartu angka → filter → tabel sekolah/]
  P --> PD[/dinas/pengusulan/:id: Detail Sekolah Usulan/]
  P -->|ikon gembok di baris terkunci| U[Dialog: Batalkan Pengajuan Sekolah?]
  B --> R[/dinas/perencanaan: dialog peringatan → tab jenjang → 2 kartu angka → filter → tabel/]
  B --> D[/dinas/daftar-sekolah: susunan sama, data tahap 2/]
  R --> RD[/dinas/perencanaan/:id: profil → tanah → Daftar Kebutuhan Revitalisasi/]
  D --> RD
  RD --> RR[/perencanaan/rehab/:id, baca saja/]
  RD --> RP[/perencanaan/pembangunan/:id, baca saja/]
```

Aturan yang menentukan apa yang tampil:

| Hal | Aturan | Asal di kode |
|---|---|---|
| Menu samping | **Beranda**; **Perencanaan Thp 1** (Pengusulan Prioritas, Pemeringkatan Sekolah); **Perencanaan Thp 2** (Daftar Sekolah); **Pengguna**; **Pengaturan**; lalu FAQ dan Sign Out. Kelompok yang berisi halaman aktif terbuka sendiri. | `use-role-navigation.ts`, `Sidebar.tsx` |
| Jenjang | Tab diambil dari data sub-bidang; tab pertama aktif. Tiap tab memuat lencana `terpilih/kuota` (di Daftar Sekolah: jumlah sekolah). | `Pengusulan.tsx`, `Perencanaan.tsx` |
| Memilih dan mengajukan | **Disembunyikan.** Tombol "Ajukan Usulan" dibungkus `false &&`; kotak centang tidak digambar; di Pemeringkatan `hideSelection = true`. Dinas hanya melihat. | `Pengusulan.tsx`, `Perencanaan.tsx` |
| Baris terkunci | Sekolah di `lockedSchools` diberi tombol gembok; menekannya membuka dialog pembatalan pengajuan. | `Pengusulan.tsx` |
| Urutan tabel Pengusulan | Sekolah terpilih di atas, lalu persentase ruang rusak dari yang terbesar. | `Pengusulan.tsx` |
| Dialog peringatan | Terbuka setiap kali halaman Pemeringkatan dibuka; tidak di Daftar Sekolah. | `rankingWarningDialogOpen` |
| Kolom "Info Verifikasi" | Hanya tampil bila ada sekolah terkunci. | `Perencanaan.tsx` |
| Cap di samping nama sekolah | "Sudah Submit" (hanya Daftar Sekolah, `urutanSekolah > 0`), "Sudah Verifikasi" (`persentaseVervalDirektorat > 0`), "Revisi" (`jumlahRevisiMenu > 0`). | `Perencanaan.tsx` |
| Detail Sekolah Usulan | Judul dan subjudul bergantung asal (`location.state.from`); dari Pengusulan selalu "Detail Sekolah Usulan". Dua kartu angka (Pembangunan, Rehabilitasi) membuka dan menutup tabel di bawahnya, satu pada satu waktu. | `PengusulanSekolah.tsx` |
| Detail perencanaan | Baris menu yang punya galat berlatar merah, yang bisa direvisi berlatar oranye; ada kartu "Informasi Revisi Dokumen" bila ada revisi. | `PerencanaanDetail.tsx` |
| Detail rehab dan pembangunan | Baca saja, berlencana "Read Only". Kartu Form PUPR, Informasi Tanah, Informasi Bangunan, dan Foto Tanah hanya tampil bila datanya ada. | `DetailRehab.tsx`, `DetailPembangunan.tsx` |

### 2.3 Hubungan dengan keputusan K1 (fitur 02)

K1 menyatakan sekolah tidak melalui perangkingan oleh dinas. Kode yang berjalan sudah sejalan: kontrol memilih, mengurutkan, menyimpan, dan membatalkan pemeringkatan tidak digambar untuk dinas. Yang tersisa adalah **nama dan teks**: menu dan judul "Pemeringkatan Sekolah", subjudul "Tentukan urutan prioritas sekolah untuk revitalisasi", judul tabel "Pilih sekolah dan tentukan pemeringkatan", dan dialog "Pemeringkatan & Unggah Berkas". Sesuai aturan file ini teks itu **tidak diubah**; keputusannya ada di §9 butir 1.

## 3. Keputusan desain (dan alasannya)

Keputusan 1–4 dan 6–8 fitur 02 §3 berlaku sama (satu layar untuk satu rute, hanya lapisan tampilan yang diganti, kartu bergaris tepi tanpa bayangan, status selalu ikon + teks, warna di kode diganti token, hiasan gerak dihapus, teks tidak ditulis ulang). Tambahan untuk fitur ini:

1. **Tabel tetap tabel, dan dirapatkan untuk layar kantor.** Pegawai dinas bekerja di laptop 1366–1920 px (fondasi A3) dan membandingkan puluhan sekolah. Baris 48 px, angka rata kanan dengan `tabular-nums`, NPSN huruf mono. Di bawah 1024 px tabel digulir mendatar di dalam panelnya, seperti sekarang.
2. **Persentase ruang rusak: angka selalu `text/primary`, batang satu warna.** Sekarang angka dan batang memakai empat warna yang ditulis di kode (`#4caf50`, `#cddc39`, `#ffa64d`, `#ff4d4d`); angka kuning-hijau di atas putih kontrasnya sekitar 1,5:1. Di desain ini angkanya hitam dan batangnya `brand-primary-subtle` (fondasi §8: grafik memakai satu hue biru). Tingkat kerusakan terbaca dari panjang batang dan angkanya. Ini menghapus empat tingkat warna (≈, §9 butir 3).
3. **Kartu angka tidak lagi diwarnai.** Di beranda, angka "Sudah Upload" hijau dan "Belum Upload" merah, dengan garis kiri berwarna. Diganti angka `text/primary` dan garis kiri 4 px: `action/primary` untuk total dan progres, `status/info` untuk sudah unggah, `border/strong` untuk belum. Hijau tetap hanya untuk hasil verifikasi (fitur 02 §3 butir 5), jadi "Sudah Disetujui" dan "Disetujui" di kartu Progres Verifikasi Dokumen yang memakainya.
4. **Tab jenjang memakai garis bawah, bukan kotak berlatar.** Tab aktif: garis bawah 4 px `action/primary`, teks 700, `aria-selected`. Lencana `terpilih/kuota` menjadi teks mono di samping nama jenjang.
5. **Menu samping bertingkat.** Induk ("Perencanaan Thp 1") adalah tombol dengan `aria-expanded` dan chevron; anak menjorok 24 px. Butir aktif tetap bergaris kiri 4 px. Induk yang berisi butir aktif tidak ikut bergaris, cukup terbuka.
6. **Titik berkedip di Log Aktivitas dihapus.** Titik `animate-pulse` berwarna diganti cap status di kanan baris (yang sudah ada: "Berhasil", "Pending", "Perlu Perhatian") dengan ikon. Tidak ada informasi yang hilang karena titik dan cap membawa arti yang sama.
7. **Baris bertanda memakai garis kiri + cap, bukan latar saja.** Baris terkunci, baris galat (merah), dan baris bisa direvisi (oranye) sekarang hanya dibedakan latarnya. Ditambah garis kiri 4 px dan cap tertulis.
8. **"Read Only" tetap sebagai cap netral** di kepala halaman detail rehab dan pembangunan; isian ditampilkan sebagai pasangan label–nilai, bukan input nonaktif (sudah begitu sekarang).

## 4. User flow

Alurnya adalah §2.2, tidak diubah. Dengan jalur gagal yang sudah ada:

```mermaid
flowchart TD
  L[⬚ AUTH-01 Masuk, tab Dinas & Pusat] -->|kredensial salah| LE[⚠ pesan galat di halaman masuk]
  L --> B[⬚ PMD-01 Beranda]
  B -->|gagal memuat| BE[⚠ pesan galat di tempat isi]
  B --> P[⬚ PMD-02 Pengusulan Prioritas Awal]
  P --> PD[⬚ PMD-03 Detail Sekolah Usulan]
  PD -->|data tidak ditemukan| PE[⚠ kartu galat + Kembali]
  PD --> X[Export PDF → toast Memproses → Berhasil / Gagal]
  P -->|gembok| U[PMD-09a Batalkan Pengajuan Sekolah?]
  U -->|gagal| UE[⚠ toast Pembatalan Gagal, dialog tetap]
  P --> E[Export Data → berkas Excel]
  B --> R[⬚ PMD-04 Pemeringkatan Sekolah]
  R --> W[PMD-09b dialog peringatan → Mengerti]
  B --> D[⬚ PMD-05 Daftar Sekolah]
  R --> RD[⬚ PMD-06 Detail sekolah]
  D --> RD
  RD -->|sertifikat belum diunggah| SE[⚠ toast galat]
  RD --> RR[⬚ PMD-07 Detail Rehabilitasi]
  RD --> RP[⬚ PMD-08 Detail Pembangunan]
```

## 5. Daftar layar

| ID | Layar | Rute | State yang sudah ada dan diberi tampilan |
|---|---|---|---|
| PMD-01 | Beranda | `/dinas/beranda` | memuat (skeleton), gagal memuat, tidak ada data, isi; kuota kosong; log aktivitas kosong |
| PMD-02 | Pengusulan Prioritas Awal | `/dinas/pengusulan` | memuat, isi, baris terpilih, baris terkunci, filter tanpa hasil, memuat ulang |
| PMD-03 | Detail Sekolah Usulan | `/dinas/pengusulan/:id` | memuat, galat/tidak ditemukan, isi, riwayat pengajuan ada/tidak, tanah ada/tidak, foto lahan ada/tidak, baris ruang terbuka, tabel kebutuhan terbuka (pembangunan atau rehabilitasi), mengekspor |
| PMD-04 | Pemeringkatan Sekolah | `/dinas/perencanaan` | memuat, isi, kolom Info Verifikasi tampil/tidak, cap Sudah Verifikasi dan Revisi, filter tanpa hasil |
| PMD-05 | Daftar Sekolah | `/dinas/daftar-sekolah` | sama dengan PMD-04, ditambah cap Sudah Submit; kartu kedua menjadi rata-rata unggah berkas |
| PMD-06 | Detail sekolah | `/dinas/perencanaan/:id` | memuat (skeleton), galat, isi, ada revisi, baris galat, baris bisa direvisi, filter tanpa hasil, tidak ada data |
| PMD-07 | Detail Rehabilitasi | `/dinas/perencanaan/rehab/:id` | memuat, data tidak ada, isi, tanpa Form PUPR, tanpa foto |
| PMD-08 | Detail Pembangunan | `/dinas/perencanaan/pembangunan/:id` | memuat, data tidak ada, isi per jenis (1–3), tanpa tanah, tanpa bangunan, tanpa foto |
| PMD-09 | Dialog | di atas PMD-02/03/04/06/07/08 | (a) Batalkan Pengajuan Sekolah?; (b) Pemeringkatan & Unggah Berkas; (c) penampil PDF sertifikat; (d) penampil foto dengan data berkas; (e) pratinjau berkas |

Dialog yang ada di kode tetapi tidak bisa dicapai dinas (karena tombolnya disembunyikan) tidak digambar: Peringatan Kuota Belum Penuh, Konfirmasi Penyimpanan Perencanaan, Konfirmasi Pembatalan Perencanaan. Begitu juga bagian "Capaian Berkas Dokumentasi" dan dialog "Setujui Berkas" di `PengusulanSekolah.tsx`, yang hanya tampil bila asal halaman `perencanaan`, padahal tabel Pemeringkatan membuka `PerencanaanDetail`.

## 6. Wireframe

Wireframe menggambar **susunan yang sudah ada**. Data contoh fiktif: Dinas Pendidikan Kabupaten Gunungkidul; sekolah contoh SDN 2 Wonosari, NPSN 20312345.

### 6.1 Kerangka halaman

Sama dengan fitur 02 §6.1, dengan menu peran dinas:

```
┌──────────────────┬───────────────────────────────────────────────────────────┐
│ [Logo]           │ [≡]                                    [tema] [avatar ▾]  │
│ Revitalisasi     ├───────────────────────────────────────────────────────────┤
│ Sekolah          │                                                           │
│                  │  (isi halaman)                                            │
│ ▌Beranda         │                                                           │
│  Perencanaan     │                                                           │
│  Thp 1         ▾ │                                                           │
│    Pengusulan    │                                                           │
│    Prioritas     │                                                           │
│    Pemeringkatan │                                                           │
│    Sekolah       │                                                           │
│  Perencanaan     │                                                           │
│  Thp 2         ▸ │                                                           │
│  Pengguna        │                                                           │
│  Pengaturan      │                                                           │
│ ──────────────── │                                                           │
│  FAQ             │                                                           │
│  Sign Out        │                                                           │
└──────────────────┴───────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Induk menu | tombol dengan chevron, anak menjorok | Tetap. Tinggi 48 px, `aria-expanded`, chevron 16 px; anak menjorok 24 px, `type/body` |
| Sidebar diciutkan | induk menjadi ikon dengan tooltip berisi anak | Tetap; tooltip menjadi `auro-popover` berisi daftar tautan |
| FAQ, Sign Out | di kaki sidebar | Tetap, dipisah garis `border/subtle` |
| Bilah atas | tanpa judul: halaman dinas tidak mengirim judul ke `Layout`, judulnya ada di isi halaman | Tetap tanpa judul; judul halaman di isi memakai `type/h1` |
| Lainnya | — | Sama dengan fitur 02 §6.1 |

Kerangka fitur 02 §6.1 tidak menggambar butir **FAQ**, padahal ada di sidebar semua peran; itu kekurangan di fitur 02, dicatat di catatan perubahan.

### 6.2 PMD-01 Beranda

```
Dashboard Revitalisasi
Ringkasan progres dan kuota revitalisasi satuan pendidikan

┌ Total Sekolah ──┐ ┌ Sudah Upload ───┐ ┌ Belum Upload ───┐ ┌ Progress Berkas ┐
│ 64              │ │ 41              │ │ 23              │ │ 58%             │
│ Sekolah         │ │ 64,1% dari      │ │ 35,9% dari      │ │ ▓▓▓▓▓▓░░░░      │
│ diusulkan       │ │ total           │ │ total           │ │                 │
└─────────────────┘ └─────────────────┘ └─────────────────┘ └─────────────────┘

┌ Kuota per Bentuk Pendidikan ──────────┐ ┌ Progres Verifikasi Dokumen ─────────┐
│ Distribusi kuota berdasarkan jenjang  │ │ Status persetujuan direktorat       │
│ ┌───────────────────────────────────┐ │ │ Sudah Disetujui                 38% │
│ │ PAUD                   4 Sekolah  │ │ │ ▓▓▓▓░░░░░░░                         │
│ │ Kode: PAUD                        │ │ │ Belum Disetujui                 62% │
│ ├───────────────────────────────────┤ │ │ ▓▓▓▓▓▓▓░░░░                         │
│ │ SD                    12 Sekolah  │ │ │ ─────────────────────────────────── │
│ │ SMP                    6 Sekolah  │ │ │ ┌ ✓ 16 Disetujui ┐ ┌ ◷ 25 Menunggu ┐│
│ └───────────────────────────────────┘ │ │ └────────────────┘ └───────────────┘│
└───────────────────────────────────────┘ └─────────────────────────────────────┘

┌ Log Aktivitas Sekolah ──────────────────────────────────────────────────────┐
│ Update terkini dari sekolah-sekolah                                         │
│ SDN 2 Wonosari mengunggah Form Evaluasi Tingkat Kerusakan      [✓ BERHASIL] │
│ ◷ 10 menit lalu                                                             │
│ SMPN 1 Playen belum melengkapi foto ruang                        [◷ PENDING]│
│ SDN Karangrejek 1: sertifikat tanah ditolak             [! PERLU PERHATIAN] │
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Judul halaman dan subjudul | 30 px tebal | `type/h1` + `type/body` `text/secondary` |
| Empat kartu angka | kartu berbayang, garis kiri berwarna, angka hijau/merah, ikon berwarna di pojok | Panel bergaris tepi; garis kiri 4 px (§3 butir 3); angka `type/display` `text/primary`; ikon 20 px `text/secondary` |
| Batang Progress Berkas | batang shadcn | Batang persen Revit 8 px, isi `brand-primary-subtle`, lintasan `bg/hover` |
| Kuota per Bentuk Pendidikan | baris berbingkai bulat, lingkaran ikon berlatar, lencana besar | Daftar bergaris pemisah; nama jenjang `type/h3`, "Kode: …" mono `text/secondary`, jumlah `type/h3` rata kanan; tanpa lingkaran ikon |
| Progres Verifikasi Dokumen | angka hijau dan kuning, batang kuning, dua kotak berlatar warna tipis | Angka `text/primary` 700; batang "Sudah Disetujui" `status/success`, "Belum Disetujui" `border/strong`; dua kotak menjadi panel `bg/subtle` dengan ikon + angka + label |
| Log Aktivitas | baris berbingkai, titik berkedip, lencana pil | Daftar bergaris pemisah; cap status dengan ikon (§3 butir 6); waktu `type/body-sm` `text/secondary` |
| Gagal memuat | teks merah di tengah, "Error: …" | Banner galat `role="alert"`; kalimat tidak diubah |
| Tidak ada data | "No dashboard data available" | Panel kosong dengan kalimat yang sama (§9 butir 4) |

### 6.3 PMD-02 Pengusulan Prioritas Awal

```
Pengusulan Prioritas Awal
Kelola sasaran revitalisasi sekolah • Terakhir diperbarui: 09.14.22

 PAUD 4/4    ▌SD 9/12    SMP 6/6
─────────────────────────────────────────────────────────────────────────────
┌ Total Sekolah yang Membutuhkan ┐ ┌ Sekolah Dipilih SD ┐ ┌ Total Dipilih Semua ┐
│ Revit SD                       │ │ 9 / 12             │ │ 19                  │
│ 38                             │ │ Sisa 3 kuota       │ │ PAUD: 4 | SD: 9 |   │
│ Tersedia untuk jenjang ini     │ │                    │ │ SMP: 6              │
└────────────────────────────────┘ └────────────────────┘ └─────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ Pilih sekolah yang akan diajukan Revitalisasi        [⟳] [⭳ Export Data]    │
│                                                                             │
│ Kecamatan            Status Pilihan       Nama Sekolah/NPSN                 │
│ [Semua Kecamatan ▾]  [Semua Status ▾]     [⌕ Cari berdasarkan nama …     ]  │
│                                                                             │
│ Menampilkan 1-10 dari 38 data  [10 / hal ▾]          ‹ Previous 1 2 3 4 Next ›│
│ ┌───┬────┬──────────────┬────────┬────────┬─────────┬────────┬─────┬─────┬──────────┬────────┐
│ │   │ No │ Nama Sekolah │ NPSN   │ Alamat │Kecamatan│Kab/Kota│ Jml.│ Jml.│Persentase│ Aksi   │
│ │   │    │              │        │        │         │        │ Pemb│Rehab│Ruang Rusak│       │
│ ├───┼────┼──────────────┼────────┼────────┼─────────┼────────┼─────┼─────┼──────────┼────────┤
│ │🔒 │ 1  │ SDN 2 Wonosari│20312345│ Jl. …  │Wonosari │Gunung… │  2  │  3  │▓▓▓▓░ 67% │◉ Detail│
│ │   │ 2  │ SDN Karang…  │ …      │        │         │        │  1  │  4  │▓▓▓░░ 58% │◉ Detail│
│ └───┴────┴──────────────┴────────┴────────┴─────────┴────────┴─────┴─────┴──────────┴────────┘
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Tab jenjang | kotak berlatar, lencana abu | Garis bawah (§3 butir 4); `role="tablist"`, panah kiri/kanan berpindah tab |
| Tiga kartu angka | kartu berbayang, angka berwarna tema | Panel; judul `type/body-sm` `text/secondary`; angka `type/display`; keterangan `type/body-sm` |
| Tombol muat ulang | ikon saja, `title="Refresh data"` | Tombol ikon 44 px dengan `aria-label`; ikon berputar saat memuat, diam bila `prefers-reduced-motion` |
| Export Data | tombol garis tepi | `auro-button` secondary + ikon unduh |
| Filter | tiga isian berlabel sejajar | Tetap sejajar; `auro-select` dan `auro-input` 48 px; label `type/body` 700 |
| Paginasi | "Previous/Next" + nomor, di atas tabel | Tempat tetap. Nomor aktif: garis tepi `action/primary`, teks 700, `aria-current="page"`; nonaktif: `texticon-disabled`, `aria-disabled` |
| Kepala kolom pertama | kosong | Tetap kosong di layar; diberi teks tersembunyi "Kunci" untuk pembaca layar |
| Baris terpilih | latar biru tipis | Latar `status/info` + garis kiri 4 px `action/primary` |
| Baris terkunci | latar abu, tombol gembok tanpa label | Latar `bg/subtle`; tombol ikon 44 px, `aria-label="Batalkan pengajuan {nama sekolah}"`, tooltip tertulis yang sama |
| Jml. Pembangunan, Jml. Rehab | angka di tengah | Angka rata kanan, `tabular-nums` |
| Persentase Ruang Rusak | batang dan angka empat warna | §3 butir 2: batang 8 px lebar 96 px, angka `text/primary` 700 |
| Detail | tombol teks + ikon mata | `auro-button` ghost; `aria-label="Detail {nama sekolah}"` |
| Filter tanpa hasil | tabel kosong tanpa pesan | Baris tunggal "Tidak ada sekolah yang cocok dengan filter." (≈, teks baru; §7.2) |
| Memuat | skeleton tab, kartu, filter, lima baris | `auro-skeleton` dengan susunan yang sama |

### 6.4 PMD-03 Detail Sekolah Usulan

Urutan bagian, dari atas:

```
[←]  Detail Sekolah Usulan                    [SUDAH TERPILIH] [⭳ Export PDF] [SD]
     Informasi lengkap sekolah yang diusulkan

┌ Riwayat Pengajuan Usulan ───────────────────────────────── (bila ada) ──────┐
│ Informasi pengajuan dan pembatalan usulan sekolah ini                       │
│ ✓ [DIAJUKAN]   3 Maret 2027 09.14                                           │
│ ✕ [DIBATALKAN] 1 Maret 2027 14.02 · Dibatalkan pada: 2 Maret 2027 08.40     │
└─────────────────────────────────────────────────────────────────────────────┘
┌ SDN 2 Wonosari ───────────────────────────────────────── [AKREDITASI B] ────┐
│ NPSN: 20312345                                                              │
│ ⌖ Alamat            ▥ Kepala Sekolah     ☏ Telepon      ✉ Email             │
│ ─────────────────────────────────────────────────────────────────────────── │
│ Sinkronisasi 4 Semester   Penerima BOSP   Titik Koordinat Sekolah [Lihat Peta]│
│ ─────────────────────────────────────────────────────────────────────────── │
│ 186 Siswa      12 Guru      1978 Tahun Berdiri      2.000 m² Total Luas Tanah│
└─────────────────────────────────────────────────────────────────────────────┘
┌ Informasi Tanah/Lahan Berdasarkan Dapodik ──────────────────────────────────┐
│ Data tanah/lahan yang terdaftar di Dapodik (Read-only)                      │
│ Daftar Tanah/Lahan      │ Tanah/Lahan 1                            [MILIK]  │
│ ▌1. Pemkab Gunungkidul  │ Status Tanah · Luas Tanah · Luas Lahan Siap Bangun│
│   Status: Milik       › │ Koordinat Lokasi · Nomor Sertifikat · Atas Nama   │
│  2. Pemdes Kepek        │ Tanggal Terbit · Sertifikat Tanah [Lihat Dokumen] │
│   Status: Hak Guna… ›   │ Foto Lahan  [foto][foto][foto]                    │
│                         │ * Data ini diambil dari sistem Dapodik dan dapat  │
│                         │   berbeda dengan kondisi aktual                   │
└─────────────────────────────────────────────────────────────────────────────┘
┌ Data Ruang ─────────────────────────────────────────────────────────────────┐
│ Detail kondisi ruangan berdasarkan tingkat kerusakan (klik untuk melihat …) │
│ [BAIK] [RUSAK RINGAN] [RUSAK SEDANG] [RUSAK BERAT]                          │
│ ›  Jenis Ruang      Baik  Rusak Ringan  Rusak Sedang  Rusak Berat  Total    │
│ ⌄  Ruang Kelas        3        1             1             1         6      │
│      No  Nama Ruang   Kondisi   Luas   Keterangan                           │
└─────────────────────────────────────────────────────────────────────────────┘
┌ Persentase Ruang Rusak ┐ ┌ Jumlah Kebutuhan Pembangunan ┐ ┌ Jumlah Kebutuhan ┐
│ 67%                    │ │ 2/2                          │ │ Rehabilitasi 3/4 │
│ Total Ruang: 12        │ │ Proyek pembangunan           │ │ Proyek rehabilit…│
│ Ruang Rusak: 8         │ │ Klik untuk lihat detail ⌄    │ │ Klik untuk …  ⌄  │
└────────────────────────┘ └──────────────────────────────┘ └──────────────────┘
┌ Daftar Kebutuhan Pembangunan ───────────────────── (bila kartunya dibuka) ──┐
│ No   Nama Ruang                              Volume                         │
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Kepala halaman | tombol kembali ikon saja; lencana status dan jenjang | Tombol ikon 44 px `aria-label="Kembali"`; status sekolah sebagai cap (`SudahTerpilih` → `status/info`, lainnya `status/neutral`); jenjang cap netral |
| Export PDF | tombol garis tepi; saat proses "Mengekspor..." | `auro-button` secondary; saat proses label + `auro-loader`, `aria-busy`, lebar tetap |
| Riwayat Pengajuan Usulan | kartu berwarna, baris berlatar hijau/merah | Panel; tiap baris ikon + cap ("Diajukan" `status/info`, "Dibatalkan" `status/danger`) + tanggal; tanpa latar berwarna |
| Kartu sekolah | judul besar, lencana akreditasi, ikon berwarna tema | Nama `type/h2`; NPSN mono; ikon 20 px `text/secondary`; label `type/body-sm` `text/secondary`, nilai `type/body` |
| Lihat Peta | tombol garis tepi kecil | `auro-button` ghost + ikon tautan-luar (membuka tab baru) |
| Empat angka statistik | ikon di kotak berlatar | Angka `type/h2`, label `type/body-sm`; tanpa kotak berlatar |
| Tanah/Lahan | daftar di kiri (ponsel: select), butir aktif berlatar `primary` penuh | Susunan tetap. Butir aktif: garis kiri 4 px `action/primary`, latar `status/info`, teks `text/primary` 700, `aria-current`. Rincian sebagai kisi label–nilai; cap status tanah netral |
| Lihat Dokumen | tombol tautan | Tautan `text/link` + ikon dokumen; membuka penampil PDF (PMD-09c) |
| Foto lahan | kartu dengan efek gelembung dan sudut beranimasi | Kartu foto fitur 02 §8.5, tanpa animasi; "Tidak ada data GPS" sebagai cap `status/warning` |
| Data Ruang | legenda titik warna; sel berlatar warna tipis; baris bisa dibuka | Legenda memakai empat cap kondisi fitur 02; sel angka tanpa latar, angka > 0 di kolom rusak berat diberi 700; chevron sebagai tombol dengan `aria-expanded` |
| Tiga kartu angka | kartu kedua dan ketiga bisa diklik seluruhnya; aktif berlatar biru tipis + bayangan | Tetap bisa diklik seluruhnya, dibungkus `<button>`; aktif: garis tepi 2 px `action/primary`, `aria-expanded="true"`; "Klik untuk lihat detail" + chevron tetap |
| Persentase Ruang Rusak | angka besar berwarna | Angka `type/display` `text/primary` + batang (§3 butir 2) |
| Tabel kebutuhan | kartu baru di bawah; rehabilitasi punya kolom Kondisi berlencana | Panel + tabel Revit; kondisi memakai cap kondisi ruang |
| Memuat | pemutar di tengah + "Memuat data sekolah..." | `auro-loader` + kalimat yang sama, `role="status"` |
| Galat | kartu "Error" merah + Kembali | Banner galat + tombol secondary Kembali |

### 6.5 PMD-04 Pemeringkatan Sekolah dan PMD-05 Daftar Sekolah

Satu komponen, dua varian. Susunannya sama dengan PMD-02: judul → tab jenjang → kartu angka → panel berisi filter, paginasi, tabel.

```
Pemeringkatan Sekolah
Tentukan urutan prioritas sekolah untuk revitalisasi • Terakhir diperbarui: 09.14.22

 PAUD 4/4    ▌SD 9/12    SMP 6/6
┌ Total Sekolah SD ───────────┐ ┌ Diprioritaskan SD ──────────┐
│ 12                          │ │ 9 / 12                      │
│ Tersedia untuk jenjang ini  │ │ Sisa 3 kuota                │
└─────────────────────────────┘ └─────────────────────────────┘
┌─────────────────────────────────────────────────────────────────────────────┐
│ Pilih sekolah dan tentukan pemeringkatan             [⟳] [⭳ Export Data]    │
│ Kabupaten/Kota [Semua ▾]   Kecamatan [Semua ▾]                              │
│ [⌕ Cari berdasarkan nama sekolah atau NPSN...                            ]  │
│ Menampilkan 1-10 dari 12 data [10 / hal ▾]              ‹ Previous 1 2 Next ›│
│ No│Nama Sekolah                    │NPSN│Alamat│Kec.│Kab/Kota│Pemb│Rehab│Ruang │Info       │Progres  │Aksi
│   │                                │    │      │    │        │    │     │Rusak │Verifikasi ⓘ│Berkas   │
│ 1 │SDN 2 Wonosari [SUDAH VERIFIKASI]│ …  │      │    │        │ 2  │ 3   │ 67%  │[60%]      │▓▓▓ 80,00%│◉ Detail
│ 2 │SDN Karangrejek 1 [REVISI]      │ …  │      │    │        │ 1  │ 4   │ 58%  │[1 REVISI] │▓▓░ 60,00%│◉ Detail
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Judul, tab, kartu, filter, paginasi, tombol | sama pola dengan Pengusulan | Sama dengan §6.3 |
| Kartu kedua (Daftar Sekolah) | "Persentase Unggah Berkas (rata-rata)" + "Rata-rata dari N sekolah" | Sama; angka `type/display` |
| Cap di samping nama | "Sudah Submit" garis tepi, "Sudah Verifikasi" hijau penuh, "Revisi" merah penuh | Cap: "Sudah Submit" `status/info`, "Sudah Verifikasi" `status/success` + ikon cek, "Revisi" `status/warning` + ikon peringatan |
| Persentase Ruang Rusak | angka saja, berwarna | Angka `text/primary`, rata kanan |
| Info Verifikasi | kepala kolom dengan ikon tanya + tooltip "Persentase Verifikasi & Jumlah Revisi"; isi lencana | Tooltip menjadi `auro-popover` yang juga terbuka dengan fokus; isi: persen sebagai cap `status/success`, "N Revisi" cap `status/warning`, kosong "-" |
| Progres Berkas | batang + persen dua desimal | Batang 8 px `brand-primary-subtle` + angka mono |
| Dialog peringatan (PMD-09b) | AlertDialog dengan ikon segitiga kuning, tombol "Mengerti" | `auro-dialog`; ikon peringatan `text/primary` di kotak `status/warning`; isi tidak diubah; fokus awal di "Mengerti" |

### 6.6 PMD-06 Detail sekolah (kebutuhan revitalisasi)

```
[← Kembali]                                  [SEKOLAH PERLU REVISI] [TERPILIH]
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
┌ Informasi Tanah/Lahan Berdasarkan Dapodik ───────────── (sama dengan §6.4) ─┐
┌ Daftar Kebutuhan Revitalisasi ──────────────────────────────────────────────┐
│ [⌕ Cari berdasarkan nama atau satuan...        ] [Semua Status ▾] [✕]       │
│ No │ Nama Menu Revitalisasi ⇅ │ Jenis Revitalisasi ⇅ │ Satuan │ Kelengkapan │ Status ⇅ │ Aksi
│ ▓▓ Ruang kelas, Jumlah: 2                              Kelengkapan Berkas: 50%            │
│ 1  │ Rehabilitasi ruang kelas │ [REHABILITASI]       │ ruang  │ ✓ Sudah     │ [SIAP]   │◉ Detail
│ 2 ▌│ Rehabilitasi ruang kelas │ [REHABILITASI]       │ ruang  │ ✕ Belum     │[MENUNGGU]│◉ Detail
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Kepala halaman | tombol Kembali, lencana "Sekolah Perlu Revisi" dan status | Tombol secondary; cap "Sekolah Perlu Revisi" `status/warning` + ikon; status: "Terpilih" `status/info`, lainnya `status/neutral` (sekarang hijau/merah) |
| Keterangan Wilayah 3T | "Ya" berwarna merah tebal | "Ya" 700 `text/primary` + cap "3T" `status/info`; bukan merah, karena 3T adalah prioritas dan bukan galat |
| Informasi Revisi Dokumen | kartu oranye | Banner peringatan `role="status"`. Kalimat "ditandai dengan latar belakang oranye" tetap benar bila latar baris tetap (lihat bawah) |
| Tabel menu | sama pola dengan fitur 02 USL-02 bagian C, tanpa kolom verifikasi | Tabel Revit fitur 02 §8.5: baris kelompok `bg/subtle` dengan batang 4 px `brand-primary-subtle` (sekarang `#22c55e`) |
| Baris galat (`hasError`) | latar merah tipis | Latar `status/danger` subtle + garis kiri 4 px `action/danger` + cap "Galat" (≈ teks baru, §7.2) |
| Baris bisa direvisi | latar oranye tipis | Latar `status/warning` subtle + garis kiri 4 px `border/strong` + cap "Perlu revisi" |
| Kelengkapan Berkas | ikon centang/silang saja | Ikon + teks "Sudah"/"Belum" (teks terlihat di ponsel, `aria-label` di desktop), sama dengan fitur 02 |
| Status | "Siap" / "Menunggu" lencana | Cap: "Siap" `status/info`, "Menunggu" `status/neutral` |
| Hapus semua filter | tombol ikon ✕ dengan `title` | Tombol ikon 44 px dengan `aria-label` yang sama |
| Memuat | skeleton kartu dan tabel | `auro-skeleton` |

### 6.7 PMD-07 Detail Rehabilitasi dan PMD-08 Detail Pembangunan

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
| Penampil foto (PMD-09d) | dialog dengan gambar + Nama File, Ukuran, Tanggal Upload, Waktu Upload, Koordinat GPS, Buka di Google Maps | `auro-dialog`; isi dan urutan tetap |
| Pratinjau (PMD-09e) | dialog dengan "Buka di Tab Baru" | `auro-dialog`; tombol ghost + ikon tautan-luar |
| Data tidak ada | pesan di tengah + Kembali | Panel kosong dengan kalimat yang sama + tombol secondary |

## 7. Aturan & teks khusus fitur

### 7.1 Cap status yang dipakai

| Teks (tidak diubah) | Sekarang | Cap |
|---|---|---|
| Sudah Terpilih / Terpilih | lencana tema / hijau | `status/info` |
| Belum Dipilih, status lain | lencana tema / merah | `status/neutral` |
| Sudah Submit | lencana garis tepi | `status/info` |
| Sudah Verifikasi, persen verifikasi | hijau penuh | `status/success` + ikon cek |
| Revisi, N Revisi, Sekolah Perlu Revisi | merah penuh / oranye | `status/warning` + ikon peringatan |
| Diajukan / Dibatalkan | lencana tema / merah | `status/info` / `status/danger` + ikon |
| Berhasil / Pending / Perlu Perhatian | lencana tema / abu / merah | `status/success` / `status/neutral` + ikon jam / `status/danger` + ikon peringatan |
| Siap / Menunggu | lencana tema / abu | `status/info` / `status/neutral` |
| Read Only | lencana abu | `status/neutral` + ikon gembok |
| Baik, Rusak Ringan, Rusak Sedang, Rusak Berat | titik dan latar warna | cap kondisi ruang fitur 02 |

"Revisi" memakai `status/warning`, bukan `status/danger`: revisi adalah pekerjaan yang menunggu sekolah, bukan penolakan. Merah disimpan untuk galat dan pembatalan.

### 7.2 Teks yang berubah

Tidak ada teks yang ditulis ulang. Yang ditambah hanya teks untuk hal yang sekarang tidak bersuara:

| Tempat | Sekarang | Menjadi | Alasan |
|---|---|---|---|
| Tabel PMD-02, PMD-04, PMD-05 tanpa hasil | tabel kosong | "Tidak ada sekolah yang cocok dengan filter." (≈) | State kosong tidak punya tampilan |
| Kepala kolom gembok | kosong | teks tersembunyi "Kunci" | Pembaca layar |
| Tombol ikon (kembali, muat ulang, gembok, hapus filter, layar penuh) | `title` atau tanpa label | `aria-label` berisi kata yang sama dengan `title`; gembok: "Batalkan pengajuan {nama sekolah}" | Nama tombol |
| Cap baris `hasError` di PMD-06 | hanya latar merah | cap "Galat" (≈) | Status tidak hanya lewat warna |
| Cap baris bisa direvisi di PMD-06 | hanya latar oranye | cap "Perlu revisi" (sama dengan fitur 02) | Status tidak hanya lewat warna |

### 7.3 Keadaan nonaktif

| Elemen | Kapan nonaktif | Tampilan |
|---|---|---|
| Muat ulang | saat memuat | ikon berputar, `aria-busy`, tidak bisa ditekan |
| Export Data, Export PDF | saat mengekspor atau mengirim | label + `auro-loader`, lebar tetap |
| Previous / Next | di halaman pertama / terakhir | `texticon-disabled` untuk label, `aria-disabled="true"`; tidak perlu alasan tertulis |
| Ya, Batalkan (PMD-09a) | saat mengirim | label + `auro-loader` (≈: sekarang tombol tidak berubah saat mengirim) |

### 7.4 Pesan galat

Semua pesan sudah ada di kode dan tidak diubah: toast "Sekolah Terkunci", "Pengajuan Dibatalkan", "Pembatalan Gagal", "Memproses" / "Berhasil" / "Error" (ekspor PDF), "Belum mengunggah dokumen sertifikat tanah/lahan", dan "Popup blocked". Toast galat memakai `auro-toast` varian galat dengan `role="alert"`; yang lain `role="status"`.

## 8. Design system yang dipakai

Token, tipografi, spasi, radius, gerak, dan pemetaan komponen sama dengan `fitur-02-pengusulan.md` §8, yang nilainya dari `00-fondasi.md` §9. **Bila berbeda, fondasi yang berlaku.** Di bawah hanya yang khas fitur ini.

### 8.1 Warna

| Token Revit | Nilai | Dipakai di fitur ini |
|---|---|---|
| `bg/surface` | `#ffffff` | Halaman, panel, sel tabel, dialog |
| `bg/subtle` | `#f7f7f7` | Kepala tabel, baris kelompok, baris terkunci, kotak Disetujui/Menunggu, panel berkas |
| `bg/hover` | `#f2f2f2` | Hover baris, tab, butir menu; lintasan batang |
| `text/primary` | `#2a2a2a` | Semua angka, termasuk persentase |
| `text/secondary` | `#676767` | Subjudul, label kecil, keterangan kartu, waktu log |
| `action/primary` | `#01426a` | Garis tab aktif, butir menu aktif, garis kiri baris terpilih, tombol |
| `brand-primary-subtle` | `#2875b5` | Isi batang persen (ruang rusak, progres berkas, kelengkapan) |
| `status/success` / subtle | `#447a1f` / `#d6eac7` | Sudah Verifikasi, Sudah Disetujui, Berhasil |
| `status/warning` subtle | `#fff0b2` | Revisi, baris bisa direvisi, dialog peringatan |
| `status/danger` / subtle | `#e31f26` / `#fbc6c6` | Dibatalkan, baris galat, Perlu Perhatian, toast galat |
| `status/info` subtle | `#ebf3f9` | Terpilih, Sudah Submit, baris terpilih, butir tanah aktif |
| `border/subtle` / `border/strong` | `#dddddd` / `#585e67` | Garis panel dan baris / garis cap, input, garis kiri "belum" |

Kontras (dihitung dengan rumus WCAG 2.x):

| Pasangan | Rasio | Ambang | Hasil |
|---|---|---|---|
| `text/primary` di `bg/surface` / `bg/subtle` | 14,35 / 13,40 | 4,5 | Lolos |
| `text/primary` di `status/info` subtle (baris terpilih) | 12,80 | 4,5 | Lolos |
| `text/primary` di `status/warning` subtle (baris revisi) | 12,55 | 4,5 | Lolos |
| `text/primary` di `status/danger` subtle (baris galat) | 9,57 | 4,5 | Lolos |
| `text/secondary` di `bg/surface` / `bg/subtle` | 5,66 / 5,28 | 4,5 | Lolos |
| `brand-primary-subtle` (isi batang) di `bg/hover` (lintasan) | 4,36 | 3,0 | Lolos |
| `action/primary` (garis tab aktif) di `bg/surface` | 10,56 | 3,0 | Lolos |
| `status/success` (isi batang) di `bg/hover` | 4,63 | 3,0 | Lolos |
| `border/strong` (isi batang "belum") di `bg/hover` | 5,84 | 3,0 | Lolos |
| Sekarang: `#cddc39` (angka persen) di putih | 1,51 | 4,5 | **Gagal**; alasan §3 butir 2 |

### 8.2 Elemen khas fitur ini, per state

**Tab jenjang**

| State | Tampilan |
|---|---|
| Default | tinggi 48 px, teks `type/body` `text/secondary`, lencana mono, garis bawah 1 px `border/subtle` sepanjang deret |
| Hover | latar `bg/hover`, teks `text/primary` |
| Aktif | garis bawah 4 px `action/primary`, teks 700 `text/primary`, `aria-selected="true"` |
| Fokus | `focus/ring`; panah kiri/kanan memindah fokus dan memilih |
| Memuat | tiga `auro-skeleton` setinggi tab |

**Butir menu bertingkat**

| State | Tampilan |
|---|---|
| Induk tertutup / terbuka | chevron kanan / bawah, `aria-expanded` |
| Anak default / hover | menjorok 24 px / latar `bg/hover` |
| Anak aktif | garis kiri 4 px `action/primary`, teks 700, `aria-current="page"` |

**Paginasi**

| State | Tampilan |
|---|---|
| Nomor default | 44 × 44 px, teks `action/primary` |
| Nomor aktif | garis tepi 1 px `action/primary`, teks 700, `aria-current="page"` |
| Previous / Next nonaktif | `texticon-disabled`, `aria-disabled` |
| Elipsis | "…" `text/secondary`, bukan tombol |

**Baris tabel sekolah**

| State | Tampilan |
|---|---|
| Default / hover | `bg/surface` / `bg/hover` |
| Terpilih | latar `status/info` subtle, garis kiri 4 px `action/primary` |
| Terkunci | latar `bg/subtle`, tombol gembok di kolom pertama |
| Memuat | lima baris `auro-skeleton` |
| Kosong | satu baris berisi kalimat §7.2 |

**Kartu angka yang bisa dibuka** (PMD-03)

| State | Tampilan |
|---|---|
| Default | panel, "Klik untuk lihat detail" `text/link` + chevron bawah |
| Hover | garis tepi `action/primary` |
| Terbuka | garis tepi 2 px `action/primary`, chevron atas, `aria-expanded="true"` |
| Fokus | `focus/ring` |

Tombol, isian, cap, banner, toast, dialog, kartu foto, dan baris kelompok tabel: fitur 02 §8.5.

### 8.3 Ikon

Ikon lucide diganti padanannya di `auro-icon`, tempat dan artinya tetap. Yang baru dibanding fitur 02: sekolah, cek-lingkar, silang-lingkar, tren-naik, topi-wisuda, berkas-cek, orang, kalender, persen, perkakas, unduh, muat-ulang, chevron (kanan, bawah, atas), tanya-lingkar, layar-penuh. Ukuran 16/20/24 px.

### 8.4 Yang sengaja tidak dipakai

Sama dengan fitur 02 §8.8, ditambah: titik berkedip, lingkaran berlatar di belakang ikon, animasi masuk bertahap pada kartu foto, angka berwarna status, dan lencana "terisi penuh" merah atau hijau.

## 9. Pertanyaan terbuka

1. **Nama "Pemeringkatan Sekolah" sesudah K1.** Dinas tidak lagi memeringkat, tetapi menu, judul, subjudul, judul tabel, dan dialog peringatan masih menyebutnya; judul tabel Pengusulan juga masih "Pilih sekolah yang akan diajukan Revitalisasi" padahal tidak ada yang bisa dipilih. File ini membiarkannya. Bila ingin diganti (mis. "Pemantauan Berkas Sekolah") dan dialog peringatan dihapus, itu perubahan teks dan perilaku yang butuh keputusan.
2. **Apakah Pengguna dan Pengaturan masuk fitur ini?** Keduanya ada di menu dinas tetapi bukan pengusulan, jadi tidak digambar. Bisa menjadi fitur tersendiri atau ditambahkan ke sini.
3. **Empat warna tingkat kerusakan** (≤ 30, ≤ 60, ≤ 85, > 85) dihapus dan diganti satu warna batang (§3 butir 2). Bila tingkatnya penting untuk memilah, usul pengganti: cap tertulis di samping angka, bukan warna angka.
4. **Teks berbahasa Inggris:** "Read Only", "Export Data", "Export PDF", "Previous", "Next", "Pending", "Refresh data", "Error", "No dashboard data available", "Popup blocked", "Sign Out". Dibiarkan; sama dengan fitur 02 §9 butir 5.
5. **Status sekolah** ditampilkan dari nama kode (`SudahTerpilih` → "Sudah Terpilih"). Dibiarkan. Daftar status yang mungkin untuk dinas perlu dikonfirmasi agar tiap status punya cap.
6. **Dinas provinsi.** Aturan peran di kode tidak membedakan provinsi dan kabupaten/kota; filter Kabupaten/Kota ada di Pemeringkatan tetapi dimatikan di Pengusulan. Apakah provinsi memakai halaman yang sama?
7. **Nama jenjang di tab.** Contoh memakai PAUD, SD, SMP; nilai sebenarnya berasal dari data sub-bidang.
8. **Mode gelap** dan **komponen Auro atau token saja:** sama dengan fitur 02 §9 butir 4 dan 9.

Temuan di kode yang bukan urusan tampilan dicatat di catatan perubahan. Tidak dirancang dan tidak diubah di sini.

## 10. Tugas uji pengguna

Alur tidak berubah, jadi yang diuji keterbacaan. 5 pegawai dinas pendidikan kabupaten/kota yang sudah memakai halaman sekarang, di laptop kantor; bandingkan dengan tampilan lama.

| # | Tugas | Yang diamati | Metrik |
|---|---|---|---|
| 1 | "Berapa sekolah SD yang sudah terpilih, dan berapa sisa kuotanya?" | Tab jenjang dan kartu angka tanpa warna | Jawaban benar; waktu |
| 2 | "Sebutkan tiga sekolah SD dengan ruang rusak terbanyak." | Batang satu warna + angka hitam | Jawaban benar; apakah peserta mencari warna merah |
| 3 | "Sekolah mana yang diminta merevisi berkas? Berapa menunya?" | Cap "Revisi", kolom Info Verifikasi | Menemukan tanpa bantuan |
| 4 | "Buka SDN 2 Wonosari. Menu mana yang belum diunggah berkasnya?" | Kolom Kelengkapan Berkas ikon + teks, baris bertanda | Menyebut menu yang benar |
| 5 | "Apakah Anda bisa mengubah foto ruang sekolah ini?" | Cap "Read Only" | Menjawab tidak, dan menyebut alasannya |
| 6 | "Di halaman Pemeringkatan, apa yang bisa Anda lakukan?" | Nama halaman terhadap isi (§9 butir 1) | Catat kebingungan; bahan keputusan |

## 11. Checklist

| Item | Status |
|---|---|
| Semua butir menu pengusulan peran dinas terpetakan ke rute yang ada (§1) | ✔ |
| Tata letak, urutan bagian, fitur, dan alur sama dengan `revit-fe-react` (§2.2, §6) | ✔ dari pembacaan kode; belum dibandingkan dengan aplikasi yang berjalan |
| Tidak ada halaman dipecah, digabung, atau dipindah; tidak ada perubahan perilaku | ✔ |
| Tiap bagian punya tabel "sekarang → tampilan baru" (§6) | ✔ |
| State yang sudah ada diberi tampilan (§5, §8.2) | ✔ |
| Teks tidak ditulis ulang; teks tambahan terdaftar (§7.2) | ✔ |
| Kontras dihitung (§8.1) | ✔ |
| Status tidak hanya lewat warna | ✔ |
| Target sentuh ≥ 44 px untuk tombol ikon | ✔ |
| Token dan komponen dari fondasi | ✔ |
| Tanpa gradien, bayangan kartu, lencana pil, emoji ikon | ✔ |
| Pengguna dan Pengaturan | Belum: di luar cakupan (§9 butir 2) |
| Tampilan ponsel | Belum digambar; tabel digulir mendatar seperti sekarang |
| Mode gelap | Belum: menunggu fondasi |
| Mockup high-fi | ✔ sembilan layar di `mockup/src/fitur-03-pengusulan-pemda/` |
