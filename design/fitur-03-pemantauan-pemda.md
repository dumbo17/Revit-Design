# Fitur 03: Pemantauan Berkas oleh Pemda (tampilan baru untuk halaman yang sudah ada)

> **Status:** draf desain v0.2 (2026-12-08; lingkup diubah oleh keputusan K4: dinas hanya memantau) · **Fondasi:** `00-fondasi.md` v0.2 · **Rujukan PRD:** §8.1 fase A, §9 baris Dinas · **Dasar:** `revit-fe-react` commit `96cf4a7`, peran `dinas`
>
> **Aturan file ini:** sama dengan fitur 02. Tata letak dan isi halaman mengikuti halaman yang sudah ada di `revit-fe-react`. Yang diubah hanya desain dan tampilan. Satu-satunya perubahan perilaku adalah keputusan K4 (§2.3).
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. ID layar memakai prefiks `PMD-`.

## 1. Ruang lingkup & peran

Peran: pegawai dinas pendidikan kabupaten/kota (pemda) yang masuk dengan email dan password. Di kode perannya `dinas` (PeranId `93001101`, atau diawali `930011` dan diakhiri `1`).

**Dinas tidak lagi mengusulkan dan tidak memeringkat sekolah. Dinas hanya memantau proses unggah berkas sekolah** (keputusan K4, 8 Des 2026).

| Yang dikerjakan pemda | Tempatnya di aplikasi sekarang | Layar |
|---|---|---|
| Masuk dengan akun dinas | `/login`, tab Dinas & Pusat → `/dinas/beranda` | fitur 01 (AUTH-01) |
| Melihat ringkasan wilayahnya | `/dinas/beranda` ("Dashboard Revitalisasi") | PMD-01 |
| Memantau unggah berkas tiap sekolah, sampai tingkat menu | `/dinas/monitoring-berkas` ("Monitoring Berkas") | PMD-02 |

**Dihapus dari desain** (ada di v0.1): Pengusulan Prioritas Awal, Detail Sekolah Usulan, Pemeringkatan Sekolah, Daftar Sekolah, Detail sekolah, Detail Rehabilitasi, Detail Pembangunan, dan semua dialognya. Halaman Monitoring Berkas tidak punya tautan ke halaman detail mana pun, jadi halaman detail ikut keluar.

**Di luar cakupan.** Halaman masuk dan registrasi dinas (fitur 01); menu **Pengguna** dan **Pengaturan**, yang mengurus akun; dan dinas provinsi bila halamannya berbeda.

**Catatan nama.** Berkas ini semula bernama `fitur-03-pengusulan-pemda.md`. Diganti karena pemda tidak lagi mengusulkan.

**Catatan terhadap fondasi.** Sama dengan fitur 02: kerangka halaman yang sudah ada dipertahankan. Yang diambil dari fondasi hanya §9 (token, tipografi, komponen), §8.6 (cap status), §11 (ejaan), dan §12 (aksesibilitas).

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-08. Referensi umum ada di `00-fondasi.md` §3.

### 2.1 Sumber

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| `revit-fe-react`, commit `96cf4a7` | dibaca 8 Des 2026 | **Sumber tata letak dan isi halaman.** Berkas: `App.tsx` (rute `/dinas/*`), `utils/roleRouting.ts`, `hooks/use-role-navigation.ts`, `components/templates/Layout.tsx`, `components/organisms/Sidebar.tsx`, `services/dinasApi.ts`, `pages/dinas/Dashboard.tsx`, `pages/dinas/MonitoringBerkas.tsx`. |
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

### 2.3 Keputusan pemilik produk

| # | Keputusan | Akibat di layar | Akibat di kode |
|---|---|---|---|
| K4 (8 Des 2026) | Tidak ada lagi pengusulan dan pemeringkatan oleh dinas pendidikan. Dinas hanya memantau proses unggah berkas sekolah. Halaman yang dipakai: **Monitoring Berkas**. | Menu dinas menjadi Beranda, Monitoring Berkas, Pengguna, Pengaturan, FAQ, Sign Out. Kelompok "Perencanaan Thp 1" dan "Perencanaan Thp 2" hilang. | Butir menu diganti di `use-role-navigation.ts`. Rute `/dinas/pengusulan`, `/dinas/perencanaan`, `/dinas/daftar-sekolah`, dan turunannya tidak lagi punya jalan masuk; dihapus atau dialihkan ke Monitoring Berkas (keputusan tim FE). `MonitoringBerkas.tsx` perlu disambung ke server (§9 butir 1). |

K4 menegaskan K1 fitur 02 (sekolah tidak diperingkat dinas) dan melangkah lebih jauh: dinas juga tidak memilih sekolah.

## 3. Keputusan desain (dan alasannya)

Keputusan 1–4 dan 6–8 fitur 02 §3 berlaku sama (satu layar untuk satu rute, hanya lapisan tampilan yang diganti, kartu bergaris tepi tanpa bayangan, status selalu ikon + teks, warna di kode diganti token, hiasan gerak dihapus, teks tidak ditulis ulang). Tambahan untuk fitur ini:

1. **Susunan Monitoring Berkas dipakai apa adanya.** Kartu angka, panel, filter sebaris, dan tabel yang bisa dibuka tetap di tempatnya. Tidak ditambah paginasi, tautan detail, atau kolom.
2. **Baris sekolah dibuka dengan tombol, bukan hanya dengan klik baris.** Sekarang seluruh baris bisa diklik tetapi tidak bisa dicapai dengan keyboard. Chevron menjadi `<button>` dengan `aria-expanded` dan nama "Rincian {nama sekolah}"; klik di mana pun pada baris tetap berfungsi.
3. **Kartu angka tidak lagi diwarnai.** Sekarang tiap kartu punya ikon di kotak berlatar warna. Diganti garis kiri 4 px dan ikon 20 px `text/secondary`: `action/primary` untuk Total, `status/info` untuk Dokumen Lengkap, `border/strong` untuk Belum Lengkap, garis `border/strong` dengan ikon peringatan untuk Perlu Revisi. "Dokumen Lengkap" tidak hijau, karena lengkap diunggah belum berarti disetujui (fitur 02 §3 butir 5).
4. **Hijau hanya untuk Verval Pusat.** Kolom "Kelengkapan Berkas" memakai ikon netral dan biru info; kolom "Verval Pusat" yang memakai hijau.
5. **Empat status menu menjadi empat cap yang berbeda bentuk isinya, bukan hanya warnanya:** Siap (`status/info` + cek), Proses (`status/neutral` + jam), Belum (`status/neutral`, tanpa ikon), Tolak (`status/danger` + silang).
6. **Batang Progress Berkas satu warna.** Isi `brand-primary-subtle`, angka `text/primary` di sampingnya. Angka 100% diberi bobot 700.
7. **Menu samping kembali satu tingkat.** Dengan K4 tidak ada lagi kelompok bertingkat; semua butir sejajar.
8. **Di beranda, titik berkedip di Log Aktivitas dihapus.** Cap status di kanan baris (yang sudah ada) diberi ikon; artinya sama dengan titik itu.

## 4. User flow

```mermaid
flowchart TD
  L[⬚ AUTH-01 Masuk, tab Dinas & Pusat] -->|kredensial salah| LE[⚠ pesan galat di halaman masuk]
  L --> B[⬚ PMD-01 Beranda]
  B -->|gagal memuat| BE[⚠ banner galat di tempat isi]
  B --> M[⬚ PMD-02 Monitoring Berkas]
  M --> F[Cari / filter Jenjang / filter Kabupaten-Kota]
  F -->|tidak ada yang cocok| K[⚠ baris: Tidak ada data yang ditemukan]
  M --> R[Buka baris sekolah → Daftar Kebutuhan Revitalisasi]
  R -->|sekolah tanpa menu| RK[⚠ baris: Tidak ada data revitalisasi]
  M --> E[Export]
  M -->|gagal memuat ≈| ME[⚠ banner galat + Coba lagi]
```

State "gagal memuat" dan "memuat" untuk Monitoring Berkas belum ada di kode karena halamannya belum memanggil server; digambar di sini supaya siap saat disambung (≈).

## 5. Daftar layar

| ID | Layar | Rute | State |
|---|---|---|---|
| PMD-01 | Beranda | `/dinas/beranda` | memuat (skeleton), gagal memuat, tidak ada data, isi; kuota kosong; log aktivitas kosong |
| PMD-02 | Monitoring Berkas | `/dinas/monitoring-berkas` | isi dengan semua baris tertutup, satu atau lebih baris terbuka, sekolah tanpa menu, filter tanpa hasil; (≈) memuat, gagal memuat |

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

```
Dashboard Revitalisasi
Ringkasan progres dan kuota revitalisasi satuan pendidikan

┌ Total Sekolah ──┐ ┌ Sudah Upload ───┐ ┌ Belum Upload ───┐ ┌ Progress Berkas ┐
│ 64              │ │ 41              │ │ 23              │ │ 58%             │
│ Sekolah         │ │ 64.1% dari      │ │ 35.9% dari      │ │ ▓▓▓▓▓▓░░░░      │
│ diusulkan       │ │ total           │ │ total           │ │                 │
└─────────────────┘ └─────────────────┘ └─────────────────┘ └─────────────────┘

┌ Kuota per Bentuk Pendidikan ──────────┐ ┌ Progres Verifikasi Dokumen ─────────┐
│ Distribusi kuota berdasarkan jenjang  │ │ Status persetujuan direktorat       │
│ PAUD  Kode: PAUD           4 Sekolah  │ │ Sudah Disetujui                 38% │
│ SD    Kode: SD            12 Sekolah  │ │ Belum Disetujui                 62% │
│ SMP   Kode: SMP            6 Sekolah  │ │ [✓ 16 Disetujui] [◷ 25 Menunggu]    │
└───────────────────────────────────────┘ └─────────────────────────────────────┘

┌ Log Aktivitas Sekolah ──────────────────────────────────────────────────────┐
│ Update terkini dari sekolah-sekolah                                         │
│ SDN 2 Wonosari mengunggah Form Evaluasi Tingkat Kerusakan      [✓ BERHASIL] │
│ SMPN 1 Playen belum melengkapi foto ruang                        [◷ PENDING]│
│ SDN Karangrejek 1 diminta merevisi foto ruang kelas     [! PERLU PERHATIAN] │
└─────────────────────────────────────────────────────────────────────────────┘
```

| Bagian | Sekarang | Tampilan baru |
|---|---|---|
| Judul halaman dan subjudul | 30 px tebal | `type/h1` + `type/body` `text/secondary` |
| Empat kartu angka | kartu berbayang, garis kiri berwarna, angka hijau/merah, ikon berwarna | Panel bergaris tepi; garis kiri 4 px (`action/primary` total dan progres, `status/info` sudah, `border/strong` belum); angka `type/display` `text/primary`; ikon 20 px `text/secondary` |
| Batang Progress Berkas | batang shadcn | Batang persen Revit 8 px, isi `brand-primary-subtle` |
| Kuota per Bentuk Pendidikan | baris berbingkai bulat, lingkaran ikon, lencana besar | Daftar bergaris pemisah; nama `type/h3`, "Kode: …" mono, jumlah `type/h3` rata kanan |
| Progres Verifikasi Dokumen | angka hijau dan kuning, batang kuning, kotak berlatar warna | Angka `text/primary` 700; batang "Sudah Disetujui" `status/success`, "Belum Disetujui" `border/strong`; dua kotak `bg/subtle` dengan ikon + angka + label |
| Log Aktivitas | baris berbingkai, titik berkedip, lencana pil | Daftar bergaris pemisah; cap status dengan ikon; waktu `type/body-sm` |
| Gagal memuat | teks merah di tengah | Banner galat `role="alert"`; kalimat tidak diubah |

Kartu "Total Sekolah · Sekolah diusulkan" dan "Kuota per Bentuk Pendidikan" berasal dari masa dinas mengusulkan. Keduanya **dibiarkan** karena datanya masih dikirim server; lihat §9 butir 3.

### 6.3 PMD-02 Monitoring Berkas

```
Monitoring Berkas
Pantau progres kelengkapan dokumen sekolah

┌ ▤ 8            ┐ ┌ ✓ 2             ┐ ┌ ◷ 6            ┐ ┌ ! 0            ┐
│ Total Sekolah  │ │ Dokumen Lengkap │ │ Belum Lengkap  │ │ Perlu Revisi   │
└────────────────┘ └─────────────────┘ └────────────────┘ └────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ Daftar Sekolah                                                              │
│ Status kelengkapan dokumen per sekolah                                      │
│ [⌕ Cari sekolah atau NPSN...        ] [Semua Jenjang ▾] [Semua Kabupaten ▾] [⭳ Export]
│ ┌───┬──────────┬──────────────────┬─────────┬───────────────┬────────┬────────┬───────────────┐
│ │   │ NPSN     │ Nama Sekolah     │ Jenjang │ Kabupaten/Kota│ Jml Vol│ Jml Vol│ Progress      │
│ │   │          │                  │         │               │ Pemb.  │ Rehab  │ Berkas        │
│ ├───┼──────────┼──────────────────┼─────────┼───────────────┼────────┼────────┼───────────────┤
│ │ ⌄ │ 20312345 │ SDN 2 Wonosari   │ [SD]    │ Kab. Gunungk… │   2    │   3    │ ▓▓▓▓░  80%    │
│ │   │  ▤ Daftar Kebutuhan Revitalisasi                                                        │
│ │   │  No │ Nama Menu Revitalisasi      │ Jenis          │ Satuan │ Kelengkapan│ Verval │ Status   │
│ │   │     │                             │                │        │ Berkas     │ Pusat  │          │
│ │   │  1  │ Rehabilitasi ruang kelas 1  │ [REHABILITASI] │ Ruang  │ ✓ Sudah    │ ✓ Sudah│ [✓ SIAP] │
│ │   │  2  │ Rehabilitasi ruang perpus…  │ [REHABILITASI] │ Ruang  │ ✓ Sudah    │ ○ Belum│ [◷ PROSES]│
│ │   │  3  │ Pembangunan toilet 1        │ [PEMBANGUNAN]  │ Unit   │ ✕ Belum    │ ○ Belum│ [BELUM]  │
│ │ › │ 20312377 │ SDN Karangrejek 1│ [SD]    │ Kab. Gunungk… │   1    │   4    │ ▓▓▓░░  60%    │
│ │ › │ 20312512 │ SDN Playen 3     │ [SD]    │ Kab. Gunungk… │   0    │   5    │ ▓▓▓▓▓ 100%    │
│ └───┴──────────┴──────────────────┴─────────┴───────────────┴────────┴────────┴───────────────┘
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
| Progress Berkas | batang + persen | Batang 8 px lebar 96 px + angka (§3 butir 6) |
| Baris rincian | sel gabungan berlatar abu, judul kecil + ikon, tabel dalam berbingkai | Sel gabungan `bg/subtle`; judul `type/h3` + ikon dokumen; tabel dalam berlatar `bg/surface`, garis tepi `border/subtle` |
| Jenis | lencana dua warna | Cap netral; keduanya sama, teksnya yang membedakan |
| Kelengkapan Berkas, Verval Pusat | ikon centang hijau / silang merah saja | Ikon + teks "Sudah" / "Belum" (§3 butir 4) |
| Status | empat lencana berwarna | Empat cap (§3 butir 5) |
| Sekolah tanpa menu | "Tidak ada data revitalisasi" di tengah | Kalimat sama, `text/secondary` |
| Filter tanpa hasil | "Tidak ada data yang ditemukan" di tengah | Kalimat sama, `text/secondary`, tinggi baris 96 px |
| Memuat (≈) | belum ada | `auro-skeleton`: empat kartu, baris filter, lima baris tabel |
| Gagal memuat (≈) | belum ada | Banner galat + tombol secondary "Coba lagi" di tempat tabel |
| Ponsel | filter turun bertumpuk; tabel digulir mendatar | Tetap; kartu angka dua kolom; filter satu per baris; petunjuk "Geser tabel ke samping" di atas tabel (≈ teks baru) |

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
| Di atas tabel, ponsel | — | "Geser tabel ke samping untuk melihat kolom lain." (≈) | Kolom di kanan tidak terlihat |

Teks lain, termasuk "Export", "Progress Berkas", "Verval Pusat", "Tolak", tidak diubah.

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
| `status/success` / subtle | `#447a1f` / `#d6eac7` | Verval Pusat "Sudah", Sudah Disetujui, Berhasil |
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

**Kartu angka**

| State | Tampilan |
|---|---|
| Default | panel, garis kiri 4 px, ikon 20 px, angka `type/display`, label `type/body-sm` |
| Memuat (≈) | `auro-skeleton` untuk angka dan label |

Kartu angka bukan tombol dan tidak menyaring tabel (sama dengan sekarang).

Tombol, isian, cap, banner, toast: fitur 02 §8.5.

### 8.3 Ikon

Ikon lucide diganti padanannya di `auro-icon`, tempat dan artinya tetap: dokumen, cek-lingkar, silang-lingkar, jam, peringatan-lingkar, cari, unduh, chevron (kanan, bawah), sekolah, orang, tren-naik, topi-wisuda, berkas-cek. Ukuran 16/20/24 px.

### 8.4 Yang sengaja tidak dipakai

Sama dengan fitur 02 §8.8, ditambah: titik berkedip, kotak berlatar warna di belakang ikon kartu, lencana berwarna penuh untuk status, dan hijau untuk "lengkap diunggah".

## 9. Pertanyaan terbuka

1. **Monitoring Berkas belum tersambung ke server.** Halamannya menampilkan empat sekolah contoh, "Perlu Revisi" selalu 0, dan Export belum punya aksi. Desain ini mengasumsikan datanya sama bentuknya dengan data contoh. Endpoint, paginasi untuk kabupaten dengan ratusan sekolah, dan arti "Perlu Revisi" perlu ditetapkan tim BE dan FE.
2. **Halaman lama dinas** (Pengusulan Prioritas, Pemeringkatan Sekolah, Daftar Sekolah, dan halaman detailnya): dihapus dari kode, atau dibiarkan tanpa jalan masuk? Daftar Sekolah punya hal yang tidak ada di Monitoring Berkas: jumlah revisi per sekolah, persen verifikasi, dan halaman detail dengan foto dan data tanah.
3. **Sisa pengusulan di beranda:** "Total Sekolah · Sekolah diusulkan" dan kartu "Kuota per Bentuk Pendidikan". Dibiarkan. Bila kuota tidak lagi relevan bagi dinas, kartu itu perlu keputusan.
4. **Kolom verifikasi dinas.** Monitoring Berkas hanya menampilkan Verval Pusat. Fitur 02 (USL-02) masih menampilkan data verifikasi dinas kepada sekolah (fitur 02 §9 butir 7). Dengan K4, apakah verifikasi dinas juga hilang?
5. **Pengguna dan Pengaturan** untuk dinas: masuk fitur ini atau fitur tersendiri?
6. **Dinas provinsi.** Filter Kabupaten/Kota hanya berguna bagi provinsi; untuk dinas kabupaten isinya satu. Apakah provinsi memakai halaman yang sama?
7. **Teks berbahasa Inggris** ("Export", "Progress Berkas", "Pending", "Sign Out"): dibiarkan; sama dengan fitur 02 §9 butir 5.
8. **Mode gelap** dan **komponen Auro atau token saja:** sama dengan fitur 02 §9 butir 4 dan 9.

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

## 11. Checklist

| Item | Status |
|---|---|
| Keputusan K4 diterapkan: tanpa pengusulan dan pemeringkatan, hanya pemantauan | ✔ |
| Susunan Beranda dan Monitoring Berkas sama dengan `revit-fe-react` (§2.2, §6) | ✔ dari pembacaan kode; aplikasi tidak dijalankan |
| Perubahan perilaku hanya K4 (menu) | ✔ |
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
