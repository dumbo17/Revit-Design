# Fitur 04: Verifikasi dan Rekap oleh Direktorat (tahap Pengusulan)

> **Status:** draf desain v0.1 (2026-12-08) · **Fondasi:** `00-fondasi.md` v0.2 · **Rujukan PRD:** §8.1 fase A (A3 verifikasi + revisi), §9 baris Direktorat, §13 monitoring · **Dasar:** `revit-fe-react` commit `96cf4a7`, peran `admin` (Admin Direktorat) dan `teknis`
>
> **Aturan file ini:** halaman yang sudah ada di `revit-fe-react` dipertahankan tata letak, isi, dan alurnya; yang diubah tampilannya. **Yang ditambah** hanya yang diminta pemilik produk pada 8 Des 2026 (K11–K14, §2.3) dan ditandai **baru** di tiap tabel.
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi. **baru** = belum ada di aplikasi. ID layar memakai prefiks `DIR-`.

## 1. Ruang lingkup & peran

Peran: pegawai direktorat di Kemendikdasmen yang masuk dengan email dan password lewat tab Dinas & Pusat. Di kode ada dua peran yang memakai halaman yang sama: `admin` (Admin Direktorat, PeranId `93001011`) dan `teknis` (verifikator teknis; `teknis/Verifikasi.tsx` mengekspor ulang halaman `admin`). Dokumen ini menggambar peran `admin`; `teknis` memakai layar yang sama dengan menu yang lebih pendek.

| Yang dikerjakan direktorat | Tempatnya di aplikasi sekarang | Layar |
|---|---|---|
| Melihat keadaan nasional sekilas | `/admin/beranda` ("Dashboard Teknis") | DIR-01 |
| Memilih sekolah yang akan diperiksa | `/admin/verifikasi` ("Verifikasi Teknis") | DIR-02 |
| Memeriksa tiap menu satu sekolah: Layak, Tidak Layak + alasan, Revisi + catatan + tenggat; lalu menyimpan hasil | `/admin/verifikasi/:id` | DIR-03 dan dialognya |
| Memantau pengusulan, kelengkapan berkas, dan verifikasi per wilayah | `/admin/monitoring/pengusulan`, `/berkas`, `/verifikasi` | DIR-04, DIR-05, DIR-06 |
| Membaca rekap yang belum ada: belum unggah, per menu, revisi dan tenggat, dan lainnya | **baru:** `/admin/monitoring/rekap` (≈) | DIR-07 |
| Mengekspor rekap ke PDF dan Excel | sekarang hanya "Export Excel" di tiga halaman monitoring | DIR-08, DIR-09, DIR-10 |

**Di luar cakupan.** Sekolah Terdampak Bencana, Sasaran (Pagu, Finalisasi), Pemetaan Sekolah, Pengguna, Validasi, Pengaturan: semuanya ada di menu tetapi bukan tahap pengusulan. Halaman detail hanya-baca (`/admin/monitoring/berkas/:id` dan turunannya) sama isinya dengan PMD-03 sampai PMD-05 di fitur 03 dan tidak digambar ulang.

**Tidak dipakai lagi.** "Progres Pemeringkatan" di beranda, menu Monitoring › Pemeringkatan, dan kolom "Urutan Prioritas" di daftar verifikasi. Ketiganya bergantung pada pemeringkatan oleh dinas, yang sudah dihapus (K1 fitur 02, K4 fitur 03). Lihat §9 butir 1.

**Catatan penomoran.** `README.md` semula merencanakan nomor 04 untuk "Persiapan & tolak bantuan". Verifikasi direktorat masih fase A dan terjadi lebih dulu, jadi rencana bergeser satu nomor.

## 2. Referensi & versi (khusus fitur ini)

Diverifikasi 2026-12-08. Referensi umum ada di `00-fondasi.md` §3.

### 2.1 Sumber

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| `revit-fe-react`, commit `96cf4a7` | dibaca 8 Des 2026 | **Sumber tata letak, isi, istilah, dan bentuk data.** Berkas: `utils/roleRouting.ts`, `hooks/use-role-navigation.ts`, `App.tsx` (rute `/admin/*`), `pages/admin/Dashboard.tsx`, `Verifikasi.tsx`, `VerifikasiSekolah.tsx`, `MonitoringPengusulan.tsx`, `MonitoringBerkas.tsx`, `MonitoringVerifikasi.tsx`, `services/dashboardApi.ts`, `services/pusatApi.ts`, `package.json`. |
| `00-fondasi.md` §9 (Auro Design System tema Alaska) | v0.2 | Token warna dan tipe, komponen, ikon. |
| `fitur-02-pengusulan.md` v0.4, `fitur-03-pemantauan-pemda.md` v0.4 | — | Kerangka halaman, elemen per state (fitur 02 §8.5), istilah (K8, K10), halaman detail hanya-baca. |
| WCAG 2.2 (fondasi §3, §12) | Rekomendasi W3C | Kontras, status tidak hanya lewat warna, ukuran target, pesan galat pada isian. |

`revit-be` tidak dibaca dan aplikasinya tidak dijalankan. Juknis tahun program 2027 belum ditemukan.

### 2.2 Keadaan di kode sekarang

| Hal | Keadaan | Asal di kode |
|---|---|---|
| Menu `admin` | Beranda; Monitoring (Pengusulan, Berkas, Pemeringkatan, Verifikasi); Verifikasi; Sekolah Terdampak Bencana; Sasaran (Pagu, Finalisasi); Pemetaan Sekolah; Pengguna; Validasi; Pengaturan; FAQ; Sign Out | `use-role-navigation.ts` |
| Beranda | "Informasi Terkini" (dua kartu panduan akun, selalu terbuka) → "Dashboard Teknis" → Cari Sekolah → Progres Pengusulan (4 kartu) → diagram lingkaran Status Usulan Nasional + diagram batang Progres Per Jenjang → Progres Pemeringkatan (4 kartu). **Tidak ada angka unggah berkas atau verifikasi.** | `Dashboard.tsx` |
| Verifikasi (daftar) | Kartu "Capaian Berkas Upload Sekolah" dengan pilihan Tahap → "Filter & Pencarian" (Kabupaten/Kota, Kecamatan, Cari Sekolah, Status Verval, centang "Sudah Unggah Seluruh Menu") → tabel "Data Sekolah" berpaginasi. Tabel kosong sampai Tahap dan Kabupaten/Kota dipilih. Tanpa ekspor. | `Verifikasi.tsx` |
| Verifikasi sekolah | Kepala + Kembali → Informasi Sekolah → kartu ringkasan (Total Bantuan, Disetujui, Ditolak, centang tampilkan semua, Tambah Menu, Simpan Hasil Verifikasi) → dua kartu berdampingan: Bantuan Pembangunan dan Bantuan Rehabilitasi, tiap menu satu kotak | `VerifikasiSekolah.tsx` |
| Tindakan per menu | **Sudah ada semuanya:** "Layak", "Tidak Layak" (alasan wajib), "Revisi" (catatan + Deadline, paling lama 7 hari, jam per 30 menit, dengan Riwayat Revisi), "Layak/Tidak Layak - Klik untuk Ubah" (membatalkan). Layak dan Tidak Layak mati bila menu belum diunggah. | `handleSetujui`, `handleTolak`, `handleRevisi`, `handleUnlock` |
| Simpan Hasil Verifikasi | Aktif bila semua menu yang sudah diunggah sudah dinilai; sesudah disimpan semua tombol terkunci | `handleApproveSchool`, `verifySchool` |
| Monitoring Pengusulan | 4 kartu, 2 diagram, tabel pohon provinsi → kabupaten/kota (Total, Sudah, Belum, Persentase), cari wilayah, "Export Excel" | `MonitoringPengusulan.tsx` |
| Monitoring Berkas | 5 kartu (Total, Berkas Lengkap, Dalam Proses, Belum Lengkap, Persentase), tabel pohon provinsi → kabupaten/kota → sekolah (Total, Lengkap, Dalam Proses, Belum, Persentase), "Export Excel" | `MonitoringBerkas.tsx` |
| Monitoring Verifikasi | Filter Provinsi dan Kabupaten/Kota; 3 kartu + Kemajuan; tabel pohon sampai sekolah (Jumlah Sekolah, Kuota, Belum Verifikasi, Dalam Proses, Sudah Verifikasi, Progres); di tingkat sekolah ada Jumlah Menu, Sudah Upload, Belum Verifikasi, Ditolak, Sudah Disetujui | `MonitoringVerifikasi.tsx` |
| Ekspor | Hanya Excel, lewat `XLSX.utils.json_to_sheet`: satu lembar, tanpa judul, tanpa lebar kolom, tanpa total. `jspdf` dan `jspdf-autotable` sudah terpasang tetapi belum dipakai halaman ini. | tiga halaman monitoring, `package.json` |
| Data rekap yang sudah dikirim server | Per wilayah dan jenjang: pengusulan (`ProgressPengusulanWilayahBentuk`), kelengkapan (`ProgressKelengkapanWilayahBentuk`), verifikasi sampai tingkat menu (`DashboardProgressData`: `jumlahMenu`, `sudahUploadDetail`, `belumVerifikasiDetail`, `setujuiVerifikasiDetail`, `tolakVerifikasiDetail`) | `dashboardApi.ts` |

### 2.3 Keputusan pemilik produk (8 Des 2026)

| # | Keputusan | Akibat di layar | Akibat di kode |
|---|---|---|---|
| K11 | Dashboard direktorat ditambah rekap yang diperlukan. | DIR-01 mendapat empat bagian baru (§6.2). | Sebagian besar angka sudah ada di `dashboardApi`; yang belum ada tercantum di §6.2. |
| K12 | Verifikasi dan validasi hasil unggah sekolah: terima, tolak, catatan, beri waktu revisi. | Keempatnya sudah ada di aplikasi dengan nama "Layak", "Tidak Layak", alasan/catatan, dan "Revisi" + "Deadline". DIR-03 memperjelasnya; nama tombol tidak diganti (K8). | Tidak ada perilaku baru. |
| K13 | Perlu rekap penting yang menggambarkan kondisi data dengan rinci dan lengkap. | Halaman baru DIR-07 "Rekap Data" dengan enam rekap (§6.6); tiga halaman monitoring mendapat kolom tambahan. | Tiga rekap butuh data baru (§6.6). |
| K14 | Ekspor rekap ke PDF dan Excel dengan hasil berkas yang rapi. | Tombol "Export" di tiap tabel rekap membuka DIR-08; tata letak berkas di §7.5, contoh di DIR-09 dan DIR-10. | PDF dengan `jspdf-autotable`; Excel perlu pustaka yang bisa mengatur gaya, atau dibuat di server (§9 butir 4). |

K8 (istilah mengikuti aplikasi) dan K10 ("Verval Pusat") dari fitur 03 berlaku di sini.

## 3. Keputusan desain (dan alasannya)

Keputusan 1–4 dan 6–8 fitur 02 §3 berlaku sama (satu layar untuk satu rute, hanya lapisan tampilan yang diganti, kartu bergaris tepi tanpa bayangan, status selalu ikon + teks, warna di kode diganti token, hiasan gerak dihapus, teks tidak ditulis ulang). Tambahan:

1. **Beranda disusun mengikuti alur kerja, bukan jenis diagram.** Urutan bagiannya: pengusulan → unggah berkas → verifikasi → yang harus ditindak hari ini. Panel pertama, "Alur Pengusulan Nasional", menaruh empat tahap itu dalam satu skala supaya terlihat di tahap mana sekolah paling banyak tertahan.
2. **Diagram lingkaran dua irisan diganti satu batang bertumpuk dengan angka.** Dua nilai yang berjumlah 100% lebih cepat dibaca sebagai satu batang dan dua angka; diagram batang per jenjang diganti tabel berbatang karena enam jenjang dengan tiga angka masing-masing lebih mudah dibandingkan dalam baris. Isi dan judul kartunya tetap.
3. **Empat keadaan menu, empat warna tetap, selalu dengan nama:** Layak `status/success`, Tidak Layak `action/danger`, Dalam Revisi `text/link`, Menunggu `border/strong`. Urutan di batang bertumpuk selalu sama, dan tiap bagian punya angka di bawahnya, jadi warna bukan satu-satunya pembeda.
4. **Satu tombol primer per layar.** Di DIR-03 hanya "Simpan Hasil Verifikasi" yang primer. "Layak" dan "Tidak Layak" setara (secondary) karena verifikator tidak boleh didorong ke salah satunya; "Revisi" ghost.
5. **Tombol yang mati selalu menyebut sebabnya.** "Simpan Hasil Verifikasi" dan "Layak/Tidak Layak" sekarang mati tanpa keterangan. Ditambah satu kalimat di bawahnya yang terhubung lewat `aria-describedby`.
6. **Keadaan menu terlihat dari tepi kotaknya:** garis kiri 4 px hijau (Layak), merah (Tidak Layak), abu tua dengan latar kuning (Dalam Revisi), abu muda (belum dinilai), ditambah cap bernama. Sekarang yang membedakan hanya warna tombol.
7. **Tenggat revisi diberi pilihan cepat** 1, 3, 5, 7 hari di samping isian tanggal, karena batasnya memang 7 hari dan isian tanggal-jam bawaan browser lambat diisi. Batas dan langkah 30 menit ditulis sebagai keterangan isian.
8. **Rekap dikumpulkan di satu halaman bertab, bukan disebar.** Tiga halaman monitoring tetap untuk pertanyaan "bagaimana progresnya"; "Rekap Data" untuk pertanyaan "siapa yang tertinggal dan kenapa". Filter (Tahap, Provinsi, Kabupaten/Kota, Jenjang) satu set untuk semua tab.
9. **Setiap tabel rekap punya baris jumlah** dan keterangan cara menghitung persennya, karena angka ini dikutip ke laporan.
10. **Ekspor selalu lewat satu dialog** yang menanyakan format dan tingkat rincian, menampilkan filter yang ikut, dan nama berkasnya. Berkas berisi seluruh data sesuai filter, bukan hanya baris yang terbuka di layar (sekarang ekspor Monitoring Berkas mengikuti baris yang sedang terbuka).
11. **Dua kartu "Informasi Akun" di beranda menjadi baris yang bisa dibuka** (≈). Isinya tetap, tetapi tertutup saat halaman dibuka, supaya angka tidak terdorong satu layar ke bawah.

## 4. User flow

```mermaid
flowchart TD
  L[⬚ AUTH-01 Masuk, tab Dinas & Pusat] --> B[⬚ DIR-01 Beranda]
  B -->|gagal memuat| BE[⚠ toast: Gagal memuat data dashboard]
  B -->|Cari Sekolah → Detail| DS[halaman detail hanya-baca]
  B -->|Tenggat Revisi Terdekat| S
  B -->|Lihat rekap| R
  B --> V[⬚ DIR-02 Verifikasi]
  V -->|Tahap belum dipilih| VK[⚠ filter mati + petunjuk]
  V -->|Kabupaten/Kota belum dipilih| VW[⚠ Mohon pilih wilayah terlebih dahulu]
  V -->|Detail| S[⬚ DIR-03 Verifikasi sekolah]
  S --> D{Dokumen menu}
  D -->|memenuhi| LY[Dialog Layak → Ya, Layak]
  D -->|tidak memenuhi| TL[⬚ DIR-03b Tidak Layak + alasan wajib]
  TL -->|alasan kosong| TLE[⚠ Alasan penolakan harus diisi]
  D -->|perlu diperbaiki| RV[⬚ DIR-03c Catatan Revisi + Deadline ≤ 7 hari]
  RV --> RVW[menu terkunci: Sedang Dalam Revisi, sampai sekolah mengunggah ulang]
  LY --> U[Layak - Klik untuk Ubah → dialog Ubah Persetujuan]
  S -->|semua menu terunggah sudah dinilai| SH[⬚ DIR-03d Simpan Hasil Verifikasi]
  SH --> K[semua tombol terkunci; sekolah berstatus Sudah Verval]
  B --> M[⬚ DIR-04/05/06 Monitoring]
  M --> R[⬚ DIR-07 Rekap Data]
  M -->|Export| E[⬚ DIR-08 Dialog Export]
  R -->|Export| E
  E -->|PDF| EP[⬚ DIR-09 berkas .pdf]
  E -->|Excel| EX[⬚ DIR-10 berkas .xlsx]
  E -->|gagal| EE[⚠ toast: Gagal export + Coba lagi]
```

## 5. Daftar layar

| ID | Layar | Rute | State |
|---|---|---|---|
| DIR-01 | Beranda | `/admin/beranda` | memuat, gagal memuat, isi; hasil cari sekolah (ada, tidak ditemukan); tidak ada revisi yang jatuh tempo |
| DIR-02 | Verifikasi | `/admin/verifikasi` | tahap belum dipilih; wilayah belum dipilih; memuat; isi; tanpa hasil |
| DIR-03 | Verifikasi sekolah | `/admin/verifikasi/:id` | memuat; isi; menu: belum dinilai, Layak, Tidak Layak + catatan, Dalam Revisi, Belum Upload; sesudah disimpan (terkunci); sekolah Tidak Layak |
| DIR-03b | Dialog Tidak Layak | — | kosong, galat alasan kosong, memproses |
| DIR-03c | Dialog Catatan Revisi | — | isian kosong, terisi, menyimpan; riwayat memuat, kosong, ada |
| DIR-03d | Dialog Simpan Hasil Verifikasi | — | konfirmasi, memproses |
| DIR-04 | Monitoring Pengusulan | `/admin/monitoring/pengusulan` | memuat, isi, provinsi terbuka, cari tanpa hasil |
| DIR-05 | Monitoring Berkas | `/admin/monitoring/berkas` | memuat, isi, provinsi dan kabupaten terbuka, kosong ("Belum ada sekolah diusulkan") |
| DIR-06 | Monitoring Verifikasi | `/admin/monitoring/verifikasi` | memuat, isi, provinsi terbuka, tersaring |
| DIR-07 | Rekap Data (**baru**) | `/admin/monitoring/rekap` (≈) | enam tab; tiap tab: memuat, isi, kosong, gagal |
| DIR-08 | Dialog Export (**baru**) | — | pilihan, menyiapkan berkas, gagal |
| DIR-09 | Berkas PDF | — | contoh halaman 1 |
| DIR-10 | Berkas Excel | — | contoh satu lembar |

## 6. Wireframe

Data contoh fiktif: 12.480 sekolah terdaftar, Tahap 1, per 8 Des 2026. Sekolah contoh SDN 2 Wonosari, NPSN 20312345.

### 6.1 Kerangka halaman

Sama dengan fitur 02 §6.1, dengan menu peran `admin`. Bilah atas tanpa judul (halaman `admin` tidak mengirim judul ke `Layout`).

| Butir menu | Sekarang | Di desain ini |
|---|---|---|
| Monitoring › Pengusulan, Berkas, Verifikasi | ada | tetap |
| Monitoring › Pemeringkatan | ada | tidak digambar (§9 butir 1) |
| Monitoring › Rekap | — | **baru** (K13) |
| Butir lain | ada | tetap, di luar cakupan |

### 6.2 DIR-01 Beranda

```
Informasi Terkini
[ⓘ Informasi Akun Satuan Pendidikan                Panduan login …            ⌄]
[ⓘ Informasi Akun Dinas Pendidikan                 Panduan pengelolaan akun … ⌄]

Dashboard Teknis
Ringkasan progres pengusulan, unggah berkas, dan verifikasi sekolah …

┌ ⌕ Cari Sekolah ──────────────────────────────────────────────── [Cari] ─────┐
┌ Alur Pengusulan Nasional (baru) ─────────────────────────── [Lihat rekap] ──┐
│ 1. Sekolah terdaftar       ████████████████████████████████  12.480         │
│ 2. Sudah diusulkan         █████████████████████████░░░░░░░   9.874  79,1%  │
│ 3. Berkas lengkap          █████████████░░░░░░░░░░░░░░░░░░░   5.312  53,8%  │
│ 4. Selesai diverifikasi    ████████░░░░░░░░░░░░░░░░░░░░░░░░   3.420  64,4%  │
└─────────────────────────────────────────────────────────────────────────────┘
Progres Pengusulan
[Total Sekolah 12.480] [Sudah Diusulkan 9.874] [Belum Diusulkan 2.606] [Persentase 79,1%]
┌ Status Usulan Nasional ───────┐ ┌ Progres Per Jenjang ──────────────────────┐
│ ███████████████████░░░░░      │ │ Jenjang │ Total │ Sudah │ Belum │ ▓▓▓ %   │
└───────────────────────────────┘ └───────────────────────────────────────────┘
Progres Unggah Berkas (baru)
[Sudah Mengusulkan 9.874] [Berkas Lengkap 5.312] [Dalam Proses 3.184] [Belum Unggah 1.378]
Progres Verifikasi Menu (baru)
┌ 28.940 menu sudah diunggah dari 41.260 ─────────────── [Lihat per wilayah →]┐
│ ██████████████████▓▒░░░░░░░░░░                                              │
│ [■ Layak 16.872] [■ Tidak Layak 1.249] [■ Dalam Revisi 1.204] [■ Menunggu 9.615]
└─────────────────────────────────────────────────────────────────────────────┘
┌ Belum Unggah Terbanyak (baru) ┐ ┌ Tenggat Revisi Terdekat (baru) ───────────┐
│ Provinsi │ Mengusulkan │ Belum│ │ SDN Sukamakmur 02 …        [! LEWAT 2 HARI]│
└───────────────────────────────┘ └───────────────────────────────────────────┘
```

| Bagian | Sekarang | Di desain ini |
|---|---|---|
| Informasi Akun (2 kartu) | selalu terbuka, daftar bernomor | Baris yang bisa dibuka, tertutup saat awal (≈, §3 butir 11); isi tidak diubah |
| Subjudul | "Ringkasan progres pengusulan dan pemeringkatan sekolah …" | "… pengusulan, unggah berkas, dan verifikasi sekolah …" |
| Cari Sekolah | kartu + hasil berupa kartu bergradien hijau/merah | Panel; hasil berupa panel bergaris tepi dengan cap status ("Belum Diusulkan" `status/neutral`) dan jumlah menu; tombol "Detail" tetap |
| Progres Pengusulan (4 kartu) | angka berwarna | Tetap; tampilan kartu angka fitur 03 §3 butir 3 |
| Status Usulan Nasional | diagram lingkaran | Batang bertumpuk + dua kotak angka (§3 butir 2) |
| Progres Per Jenjang | diagram batang | Tabel: Jenjang, Total, Sudah Diusulkan, Belum Diusulkan, Persentase |
| **Alur Pengusulan Nasional** | — | **baru.** Empat tahap dalam satu skala; tiap baris menyebut persen terhadap tahap sebelumnya |
| **Progres Unggah Berkas** | — | **baru.** Empat kartu; data sudah dipakai Monitoring Berkas |
| **Progres Verifikasi Menu** | — | **baru.** Batang bertumpuk empat keadaan + angka; menyebut yang lewat tenggat dan umur antrean tertua |
| **Belum Unggah Terbanyak** | — | **baru.** Lima provinsi; tautan ke DIR-07 |
| **Tenggat Revisi Terdekat** | — | **baru.** Lima menu, yang lewat tenggat di atas; nama sekolah membuka DIR-03 |
| Progres Pemeringkatan | 4 kartu | Tidak digambar (§9 butir 1) |
| Memuat | "Memuat data..." | `auro-skeleton` seukuran tiap bagian |
| Gagal memuat | toast merah | Toast tetap; di tempat isi ada banner galat + "Coba lagi" (≈) |

**Data yang dibutuhkan bagian baru**

| Bagian | Sudah dikirim server | Perlu ditambah |
|---|---|---|
| Alur Pengusulan, Progres Unggah Berkas | `getProgressPengusulanAll`, `getProgressKelengkapanAll` | jumlah sekolah "belum unggah sama sekali" terpisah dari "belum lengkap" |
| Progres Verifikasi Menu | `DashboardProgressData` (jumlah, sudah upload, belum, setuju, tolak) | jumlah menu dalam revisi, lewat tenggat, umur antrean tertua |
| Belum Unggah Terbanyak | — | sama dengan baris pertama di atas, per provinsi |
| Tenggat Revisi Terdekat | `deadlineRevisi` per menu (hanya di halaman sekolah) | daftar lintas sekolah, diurutkan tenggat |

### 6.3 DIR-02 Verifikasi (daftar sekolah)

Susunan tidak diubah: kartu Capaian Berkas dengan Tahap → Filter & Pencarian → Data Sekolah.

| Bagian | Sekarang | Di desain ini |
|---|---|---|
| Capaian Berkas Upload Sekolah | angka besar berwarna + batang | Angka `type/display`; batang `brand-primary-subtle`; "-" dan "Pilih tahap terlebih dahulu" bila tahap kosong |
| Petunjuk pilih Tahap | kotak kuning | Banner info di dalam panel filter |
| Kabupaten/Kota, Kecamatan | tombol combobox + popover bercari | `auro-combobox`; label di atas isian; mati sampai prasyaratnya terisi (aturan tetap) |
| Status Verval | Semua Status, Sudah Verval, Belum Verval | Tetap |
| Kolom tabel | No, Sts Verval, Urutan Prioritas, Kecamatan, Nama Sekolah, NPSN, Jumlah Bantuan Pembangunan, Jumlah Bantuan Rehab, Persentase Berkas, Aksi | Sama, **tanpa Urutan Prioritas** (§9 butir 1), **ditambah "Revisi"**: jumlah menu dalam revisi dan keadaan tenggat terdekat ("1 · hari ini", "2 · lewat") |
| Sts Verval | lencana biru/merah | Cap: "Sudah" `status/success` + cek, "Belum" `status/neutral`. "Belum" bukan galat, jadi tidak merah |
| Kepala kolom yang bisa diurutkan | tombol + ikon | Tombol + ikon urut; `aria-sort` di kolom aktif |
| **Export** | — | **baru** (K14): daftar sekolah sesuai filter |
| Paginasi | Baris per halaman (10/20/50/100), "Halaman x dari y", empat tombol ikon ber-`title` | Sama; tombol 44 px ber-`aria-label` |
| Wilayah belum dipilih | ikon + dua kalimat | Sama, `text/secondary` |

### 6.4 DIR-03 Verifikasi sekolah dan dialognya

```
[← Kembali]  SDN 2 Wonosari                                        [5 BANTUAN]
             NPSN: 20312345
┌ Informasi Sekolah ──────────────────────────────────────────────────────────┐
┌ Total Bantuan Sekolah: 5 Item      ✓ 1 Disetujui  ✕ 1 Ditolak  ✎ 1 Dalam Revisi  ◷ 2 Belum diperiksa
│ [☑ Tampilkan semua item …]                 [+ Tambah Menu] [✓ Simpan Hasil Verifikasi]
│                       Simpan aktif sesudah semua item yang sudah diunggah dinilai. …
┌ Bantuan Pembangunan ──────────────┐ ┌ Bantuan Rehabilitasi ──────────────────┐
│▌Pembangunan ruang UKS … ke-1      │ │▌Rehabilitasi ruang kelas ke-1          │
│  [◉ Dokumen Tersedia]             │ │  [✓ LAYAK]      [🔒 Layak - Klik untuk Ubah]
│  Catatan Tidak Layak: …           │ │ Rehabilitasi ruang kelas ke-2          │
│  [✕ TIDAK LAYAK] [🔒 … Ubah]      │ │  [✎ Revisi] [✕ Tidak Layak] [✓ Layak]  │
│ Pembangunan toilet … ke-1         │ │▌Rehab. ruang perpustakaan ke-1 [DALAM REVISI]
│  [BELUM UPLOAD]                   │ │  Deadline Revisi: 8 Des 2026 16.00     │
│  [✎ Revisi] [Tidak Layak] [Layak] │ │  [🔒 Sedang Dalam Revisi]              │
└───────────────────────────────────┘ └────────────────────────────────────────┘
```

**Padanan permintaan K12 dengan yang ada di aplikasi**

| Diminta | Di aplikasi | Catatan desain |
|---|---|---|
| Terima | "Layak" → dialog "Apakah menu … akan layak?" → "Ya, Layak" | Tetap dua langkah |
| Tolak | "Tidak Layak" → dialog dengan "Alasan Tidak Layak *" | Alasan wajib; galat ditampilkan di isian, bukan hanya toast |
| Catatan | Alasan Tidak Layak (tampil di kotak menu sebagai "Catatan Tidak Layak:") dan catatan revisi | Dialog "Tambah Catatan" umum ada di kode tetapi tidak menyimpan ke server; tidak digambar (§9 butir 5) |
| Beri waktu revisi | "Revisi" → "Catatan" + "Deadline" (paling lama 7 hari) + Riwayat Revisi | Ditambah pilihan cepat tenggat (§3 butir 7) |
| Mengubah keputusan | "Layak/Tidak Layak - Klik untuk Ubah" → "Ubah Persetujuan" | Tetap |
| Mengunci hasil | "Simpan Hasil Verifikasi" | Ditambah ringkasan dan peringatan kunci di dialog |

| Bagian | Sekarang | Di desain ini |
|---|---|---|
| Ringkasan | "n Disetujui", "n Ditolak" dengan titik warna | Ditambah "Dalam Revisi" dan "Belum diperiksa", masing-masing dengan ikon |
| Simpan Hasil Verifikasi | tombol tiga baris, mati tanpa keterangan | Satu baris, primer; keterangan sebab mati (§3 butir 5) |
| Kotak menu | bingkai; oranye bila dalam revisi | `.item` dengan garis kiri dan cap keadaan (§3 butir 6) |
| "Dokumen Tersedia" / "Belum Upload" | lencana yang bisa diklik | Tombol ghost + ikon mata / cap netral. Yang bisa diklik berbentuk tombol |
| Layak / Tidak Layak yang sudah dipilih | tombol hijau/merah bergembok | Cap keadaan + tombol ghost "… - Klik untuk Ubah" |
| Catatan Tidak Layak | kotak merah muda | Banner galat dengan ikon catatan |
| Deadline Revisi | teks oranye | Teks `text/primary`; tautan "Lihat catatan revisi (n)" |
| Dialog Tidak Layak (DIR-03b) | label + textarea; galat lewat toast | Galat di bawah isian (`role="alert"`, `aria-invalid`); keterangan bahwa alasan dibaca sekolah dan dinas (≈); tombol danger "Ya, Tidak Layak" |
| Dialog Catatan Revisi (DIR-03c) | kartu isian + Riwayat Revisi | Sama; batas 7 hari dan langkah 30 menit ditulis; pilihan cepat 1/3/5/7 hari |
| Dialog Simpan (DIR-03d) | judul "Layak", "Apakah Anda yakin akan menyatakan sekolah … layak?" | Judul "Simpan Hasil Verifikasi" (≈), ringkasan Layak / Tidak Layak / Belum Upload, peringatan bahwa hasil terkunci |
| "Memproses..." | emoji jam pasir | `auro-loader` di dalam tombol, lebar tombol tetap |
| Menu tambahan ("Baru Ditambahkan", "Dari Teknis") | ada | Tidak digambar di v0.1; polanya sama dengan kotak menu |

### 6.5 DIR-04, DIR-05, DIR-06 Monitoring

Susunan ketiganya tidak diubah. Tabel pohon memakai tombol chevron ber-`aria-expanded` (fitur 03 §3 butir 2) dan baris jumlah "Nasional".

| Halaman | Sekarang | Ditambah |
|---|---|---|
| DIR-04 Monitoring Pengusulan | 4 kartu, 2 diagram, tabel Provinsi → Kabupaten/Kota: Total, Sudah, Belum, Persentase | Filter Jenjang (data per jenjang sudah ada); baris jumlah; diagram seperti di DIR-01 |
| DIR-05 Monitoring Berkas | 5 kartu; tabel sampai sekolah: Total, Lengkap, Dalam Proses, Belum, Persentase | Kartu dan kolom "Belum" dipertegas menjadi **"Belum Unggah"** (belum ada berkas sama sekali), terpisah dari "Dalam Proses" (sudah unggah sebagian); filter Jenjang dan Status berkas; baris jumlah |
| DIR-06 Monitoring Verifikasi | 3 kartu + Kemajuan; tabel: Jumlah Sekolah, Kuota, Belum Verifikasi, Dalam Proses, Sudah Verifikasi, Progres | Kolom tingkat menu yang sekarang hanya muncul di baris sekolah dinaikkan ke semua tingkat: Jumlah Menu, Sudah Upload, Belum Verifikasi, Ditolak, Sudah Disetujui; **kolom "Dalam Revisi"** dengan cap "n lewat"; kartu keempat "Dalam Revisi"; Kemajuan sebagai batang bertumpuk; filter Jenjang |
| Ketiganya | "Export Excel" | "Export" → DIR-08 (PDF dan Excel) |

Di DIR-05, arti "Belum" perlu dipastikan dengan BE: sekarang kartu berbunyi "Belum Lengkap" sedangkan kolomnya "Belum" (§9 butir 3).

### 6.6 DIR-07 Rekap Data (baru)

Satu halaman, satu set filter (Tahap, Provinsi, Kabupaten/Kota, Jenjang), enam tab. Tiap tab: kartu angka kunci → tabel dengan baris jumlah → keterangan cara hitung. "Export" di kepala halaman mengekspor tab yang sedang dibuka.

| # | Tab | Pertanyaan yang dijawab | Kolom | Data |
|---|---|---|---|---|
| 1 | **Belum Unggah** (digambar) | Di provinsi dan kabupaten/kota mana sekolah belum mengunggah apa pun? | Wilayah, Sudah Mengusulkan, Belum Unggah, Bagian, Dalam Proses, Lengkap; pohon provinsi → kabupaten/kota → (di Monitoring Berkas) sekolah | Sebagian ada (`ProgressKelengkapanWilayahBentuk`); perlu angka "belum unggah" terpisah |
| 2 | **Per Menu Bantuan** (digambar) | Menu apa yang paling banyak diusulkan, paling lambat diunggah, paling sering tidak layak? | Menu Bantuan, Jenis, Diusulkan, Sudah Upload, Belum Upload, Belum Verifikasi, Dalam Revisi, Tidak Layak, Layak, Sebaran | **Baru:** rekap per jenis menu |
| 3 | **Revisi & Tenggat** (digambar) | Revisi mana yang lewat atau hampir lewat tenggat? Mana yang sudah diunggah ulang dan menunggu diperiksa? | Sekolah, Wilayah, Menu, Revisi ke-, Deadline, Sisa Waktu, Unggah Ulang, Aksi | **Baru:** daftar revisi lintas sekolah |
| 4 | Alasan Tidak Layak | Kenapa menu ditolak? | Menu, Wilayah, Sekolah, Alasan, Tanggal, Verifikator | Ada per menu (`catatanVervalPusat`); perlu daftar lintas sekolah. Alasan berupa teks bebas, jadi tidak bisa dijumlahkan per sebab (§9 butir 6) |
| 5 | Antrean Verifikasi | Berapa lama berkas lengkap menunggu diperiksa? Wilayah mana yang paling menumpuk? | Wilayah, Sekolah Berkas Lengkap, Belum Diperiksa, Sedang Diperiksa, Sudah Verval, Menunggu > 7 Hari, Tertua (hari) | **Baru:** tanggal berkas menjadi lengkap |
| 6 | Jenjang × Wilayah | Jenjang mana yang tertinggal di tiap provinsi? | Provinsi, lalu per jenjang: Sudah Mengusulkan, Lengkap, Sudah Verval | Sudah ada (`…WilayahBentuk`) |

**Yang dipertimbangkan tetapi tidak dimasukkan:** kinerja per verifikator (menyangkut penilaian orang, perlu keputusan tersendiri); peta sebaran (halaman "Peta Revit" sudah ada di aplikasi); rekap akun sekolah yang belum pernah login (berguna untuk menjelaskan "belum unggah", tetapi datanya di SSO Dapodik; §9 butir 7).

### 6.7 DIR-08 Dialog Export

| Bagian | Isi |
|---|---|
| Judul | "Export Rekap" + nama rekap yang diekspor |
| Format berkas | PDF (.pdf) atau Excel (.xlsx), masing-masing dengan satu kalimat kegunaan |
| Tingkat rincian | Provinsi / Sampai kabupaten/kota / Sampai sekolah (hanya untuk rekap berpohon); di bawahnya perkiraan jumlah baris dan halaman |
| Filter yang ikut diekspor | cap tiap filter + urutan; kalimat bahwa berkas berisi seluruh data sesuai filter |
| Nama berkas | ditampilkan sebelum diunduh |
| Tombol | "Batal", "Export" (primer). Saat menyiapkan: `auro-loader` + "Menyiapkan berkas…", dialog tetap terbuka |

"Sampai sekolah" untuk lingkup nasional bisa puluhan ribu baris: PDF dibatasi (≈ 2.000 baris) dan dialog menyarankan Excel atau mempersempit filter.

## 7. Aturan & teks khusus fitur

### 7.1 Cap status yang dipakai

| Teks | Sekarang | Cap |
|---|---|---|
| Layak / Sudah (Sts Verval) | hijau / biru | `status/success` + ikon cek |
| Tidak Layak | merah | `status/danger` + ikon silang |
| Dalam Revisi | oranye | `status/warning` + ikon pensil |
| Belum (Sts Verval), Belum Upload, Belum Unggah | merah / abu | `status/neutral` |
| Lengkap (berkas) | hijau | `status/info` + ikon cek (lengkap belum berarti layak; fitur 02 §3 butir 5) |
| Dalam Proses | kuning | `status/neutral` + ikon jam |
| Lewat n hari / n lewat | — (**baru**) | `status/danger` + ikon peringatan |
| Hari ini / Besok | — (**baru**) | `status/warning` + ikon jam |
| n hari lagi | — (**baru**) | `status/neutral` + ikon jam |

### 7.2 Teks yang berubah atau baru

| Tempat | Sekarang | Menjadi | Alasan |
|---|---|---|---|
| DIR-01 subjudul | "… pengusulan dan pemeringkatan sekolah …" | "… pengusulan, unggah berkas, dan verifikasi sekolah …" | K1, K4, K11 |
| DIR-01 bagian baru | — | "Alur Pengusulan Nasional", "Progres Unggah Berkas", "Progres Verifikasi Menu", "Belum Unggah Terbanyak", "Tenggat Revisi Terdekat" | K11 |
| DIR-03 ringkasan | "Disetujui", "Ditolak" | ditambah "Dalam Revisi", "Belum diperiksa" | K12 |
| DIR-03 di bawah Simpan | — | "Simpan aktif sesudah semua item yang sudah diunggah dinyatakan Layak atau Tidak Layak. …" | Sebab tombol mati |
| DIR-03 menu belum diunggah | — | "Layak dan Tidak Layak aktif sesudah sekolah mengunggah dokumen." | Sebab tombol mati |
| DIR-03c | "Deadline" | Tetap; keterangan "Paling lama 7 hari dari sekarang (sampai …). Pilihan jam per 30 menit."; tombol "1 hari", "3 hari", "5 hari", "7 hari" | Batas yang sekarang tidak terlihat |
| DIR-03d judul dan kalimat | "Layak" / "Apakah Anda yakin akan menyatakan sekolah … layak?" | "Simpan Hasil Verifikasi" / "Apakah Anda yakin akan menyimpan hasil verifikasi sekolah …?" (≈) | Tombol pembukanya bernama "Simpan Hasil Verifikasi"; sekolah dengan menu Tidak Layak juga disimpan lewat dialog ini |
| DIR-05 | "Belum Lengkap" (kartu), "Belum" (kolom) | "Belum Unggah" | K13; §9 butir 3 |
| Tombol ekspor | "Export Excel" | "Export" | K14: dua format |
| Menu | — | "Rekap" di bawah Monitoring | K13 |

Teks lain tidak diubah, termasuk "Dashboard Teknis", "Verifikasi Teknis", "Sts Verval", "Layak", "Tidak Layak", "Deadline", "Refresh", "Reset Filter". "Disetujui/Ditolak" (ringkasan) dan "Layak/Tidak Layak" (tombol) menunjuk hal yang sama di aplikasi sekarang; penyeragamannya di §9 butir 8.

### 7.3 Keadaan nonaktif

| Elemen | Kapan mati | Keterangan yang tampil |
|---|---|---|
| Kabupaten/Kota, cari, Status Verval (DIR-02) | Tahap belum dipilih | Banner "Pilih Tahap terlebih dahulu …" |
| Kecamatan (DIR-02) | Kabupaten/Kota belum dipilih | — (isiannya berurutan) |
| Layak, Tidak Layak | Menu belum diunggah; atau hasil sekolah sudah disimpan | Kalimat di bawah tombol |
| Revisi | Hasil sekolah sudah disimpan | — |
| Sedang Dalam Revisi | Selalu mati (penanda) | "Deadline Revisi: …" di atasnya |
| Simpan Hasil Verifikasi | Masih ada menu terunggah yang belum dinilai; atau sudah disimpan | Kalimat di bawah tombol, menyebut jumlah yang tersisa |
| Simpan Catatan Revisi | Catatan atau Deadline kosong; sedang menyimpan | — |
| Export | Tabel kosong | "Tidak ada data untuk diekspor" |

### 7.4 Pesan galat dan berhasil

Kalimat dari aplikasi dipakai apa adanya: "Alasan penolakan harus diisi", "Catatan revisi berhasil disimpan", "Menu {nama} ke-{n} …", "Verifikasi untuk {nama} ke-{n} berhasil dibatalkan.", "Gagal memuat data dashboard. Silakan coba lagi.", "Berhasil export ke Excel", "Gagal export ke Excel". Galat isian tampil di isian; hasil tindakan tetap lewat toast.

### 7.5 Tata letak berkas ekspor (K14)

**Nama berkas:** `Revit_{Rekap}_{Tahap}_{Lingkup}_{tanggal}_{jam}.{pdf|xlsx}`, mis. `Revit_Rekap-Belum-Unggah_Tahap-1_Nasional_2026-12-08_1042.pdf`.

**PDF** (contoh: DIR-09)

| Bagian | Aturan |
|---|---|
| Kertas | A4 mendatar, tepi 15 mm; tegak bila kolom ≤ 5 |
| Kop (tiap halaman) | Logo, nama kementerian, nama program; di kanan waktu cetak dan nama pencetak |
| Judul | Nama rekap; di bawahnya satu baris: tahap, lingkup wilayah, jenjang, waktu data, urutan |
| Ringkasan | Satu tabel kecil berisi angka kunci, hanya di halaman pertama |
| Tabel | Kepala kolom berulang di tiap halaman; angka rata kanan dengan pemisah ribuan titik dan desimal koma; baris provinsi tebal berlatar abu, kabupaten/kota menjorok; baris tidak terpotong antarhalaman; baris jumlah di akhir |
| Kaki | Nama berkas, cara hitung persen, "Halaman x dari y" |
| Huruf | 9–10 pt; hitam di atas putih; warna tidak dipakai untuk membawa arti, supaya tetap terbaca bila dicetak hitam-putih |

**Excel** (contoh: DIR-10)

| Bagian | Aturan |
|---|---|
| Lembar | "Ringkasan" (angka kunci + filter), satu lembar per tingkat rincian ("Per Provinsi", "Per Kab-Kota", "Per Sekolah"), dan "Keterangan" (arti tiap kolom, cara hitung, waktu data) |
| Baris 1–3 | Judul rekap; filter dan waktu data; kosong |
| Baris 4 | Kepala kolom tebal berlatar, saringan otomatis; baris 1–4 dan kolom pengenal dibekukan |
| Kolom | Lebar disetel sesuai isi; satu nilai per sel (provinsi dan kabupaten/kota di kolom terpisah, bukan digabung) supaya bisa dipivot |
| Tipe data | Angka sebagai angka; persen sebagai persen satu desimal; tanggal sebagai tanggal; kode wilayah dan NPSN sebagai teks supaya nol di depan tidak hilang |
| Baris jumlah | Subtotal per provinsi ditandai tebal; total nasional di baris terakhir |
| Tanpa | sel gabung di area data, warna sebagai pembawa arti, baris kosong di tengah data |

## 8. Design system yang dipakai

Token, tipografi, spasi, radius, gerak, dan pemetaan komponen sama dengan `fitur-02-pengusulan.md` §8, yang nilainya dari `00-fondasi.md` §9. **Bila berbeda, fondasi yang berlaku.**

### 8.1 Warna khas fitur ini

| Token Revit | Nilai | Dipakai |
|---|---|---|
| `status/success` | `#447a1f` | Bagian Layak di batang bertumpuk; garis kiri menu Layak; batang "Selesai diverifikasi" |
| `action/danger` | `#e31f26` | Bagian Tidak Layak; garis kiri menu Tidak Layak; garis isian galat |
| `text/link` (`brand-primary-subtle`) | `#2875b5` | Bagian Dalam Revisi; batang pengusulan dan berkas |
| `border/strong` | `#585e67` | Bagian Menunggu / Belum; batang "Belum Unggah" |
| `status/warning` subtle | `#fff0b2` | Latar menu Dalam Revisi; cap tenggat hari ini/besok |
| `action/primary` | `#01426a` | Tombol primer; kepala kolom di contoh Excel |

Kontras (dihitung dengan rumus WCAG 2.x):

| Pasangan | Rasio | Ambang | Hasil |
|---|---|---|---|
| `action/danger` (bagian batang) di putih / di `bg/hover` | 4,68 / 4,18 | 3,0 | Lolos |
| `status/success` (bagian batang) di putih | 5,19 | 3,0 | Lolos |
| `text/link` (bagian batang) di `bg/hover` | 4,36 | 3,0 | Lolos |
| `border/strong` (bagian batang) di `bg/hover` | 5,84 | 3,0 | Lolos |
| `text/primary` di `status/danger` subtle (catatan Tidak Layak) | 9,57 | 4,5 | Lolos |
| `text/primary` di `status/warning` subtle (menu Dalam Revisi) | 12,55 | 4,5 | Lolos |
| `text/primary` di `status/success` subtle (cap Layak) | 11,25 | 4,5 | Lolos |
| Putih di `action/primary` (kepala kolom Excel, tombol primer) | 10,56 | 4,5 | Lolos |

Bagian-bagian batang bertumpuk dipisah garis putih 2 px, jadi batasnya tidak bergantung pada beda warna antarbagian.

### 8.2 Elemen khas fitur ini, per state

**Kotak menu (DIR-03)**

| State | Tampilan |
|---|---|
| Belum dinilai | garis kiri `border/subtle`; tombol Revisi, Tidak Layak, Layak |
| Layak | garis kiri `status/success`; cap Layak; tombol ghost "Layak - Klik untuk Ubah" |
| Tidak Layak | garis kiri `action/danger`; banner catatan; cap Tidak Layak; tombol ghost ubah |
| Dalam Revisi | garis kiri `border/strong`, latar `status/warning` subtle; cap; tenggat; tombol mati "Sedang Dalam Revisi" |
| Belum Upload | garis kiri `border/subtle`; cap Belum Upload; Layak dan Tidak Layak mati + keterangan |
| Terkunci (sesudah disimpan) | semua tombol tindakan hilang; cap keadaan tetap |
| Memuat ulang satu menu | `auro-skeleton` seukuran kotak |

**Batang bertumpuk**

| State | Tampilan |
|---|---|
| Isi | tinggi 16 px (8 px di dalam tabel), bagian berurutan Layak → Tidak Layak → Dalam Revisi → Menunggu, garis pisah putih 2 px; `role="img"` dengan `aria-label` yang menyebut semua persen |
| Kosong | lintasan `bg/hover` saja + "Belum ada menu yang diunggah" |

**Baris pohon wilayah**

| State | Tampilan |
|---|---|
| Provinsi tertutup / terbuka | chevron kanan / bawah, `aria-expanded`; terbuka berlatar `bg/subtle` |
| Kabupaten/kota | menjorok 44 px; di DIR-05 punya chevron sendiri |
| Sekolah | menjorok 76 px; nama, NPSN mono, cap jenjang, cap status, tombol Detail |
| Jumlah | latar `bg/subtle`, tebal, garis atas 2 px `border/strong` |

**Pilihan cepat tenggat:** tombol secondary kecil; yang terpilih berlatar `status/info` subtle dengan `aria-pressed="true"`; memilihnya mengisi isian Deadline, mengubah isian melepas pilihan.

Tombol, isian, cap, banner, toast, dialog, tab, paginasi: fitur 02 §8.5 dan fitur 03 §8.2.

### 8.3 Ikon

Padanan `auro-icon` untuk ikon lucide yang ada, tempat dan artinya tetap: beranda, grafik, cek-lingkar, silang-lingkar, jam, pensil, gembok, mata, catatan, tambah, unduh, muat-ulang, cari, sekolah, peta, dokumen, tabel, urut, chevron, panah. Ukuran 16/20/24 px.

### 8.4 Yang sengaja tidak dipakai

Sama dengan fitur 02 §8.8, ditambah: diagram lingkaran, kartu bergradien hijau/merah untuk hasil cari, emoji jam pasir, tombol tiga baris, lencana yang bisa diklik, merah untuk "Belum", dan warna sebagai pembawa arti di berkas cetak.

## 9. Pertanyaan terbuka

1. **Sisa pemeringkatan di peran direktorat:** "Progres Pemeringkatan" di beranda, menu Monitoring › Pemeringkatan, dan kolom "Urutan Prioritas". Desain ini tidak menggambarnya, sebagai akibat K1 dan K4. Benar dihapus, atau masih dipakai direktorat untuk hal lain?
2. **"Sudah Diusulkan / Sudah Mengusulkan":** sesudah K4, yang mengusulkan adalah sekolah. Apakah angka `sudahMengusulkan` dari server sudah berarti begitu?
3. **Arti "Belum" di Monitoring Berkas:** belum ada berkas sama sekali, atau belum lengkap? Desain memisahkan "Belum Unggah" (0 berkas) dari "Dalam Proses" (sebagian). Bila server tidak membedakannya, perlu angka baru.
4. **Ekspor dibuat di mana?** Di browser (`jspdf-autotable` untuk PDF; untuk Excel bergaya perlu pustaka selain `xlsx` edisi komunitas, yang tidak menulis gaya sel) atau di server. Untuk "Sampai sekolah" lingkup nasional, server lebih aman.
5. **Dialog "Tambah Catatan"** ada di kode tetapi tidak menyimpan ke server. Dihapus, atau disambung sebagai catatan bebas per menu?
6. **Alasan Tidak Layak berupa teks bebas.** Rekap "per sebab" baru mungkin bila verifikator memilih dari daftar sebab (lahan, sertifikat, foto, …) lalu menambah keterangan. Itu perubahan alur; tidak dimasukkan.
7. **Rekap sekolah yang belum pernah login** menjelaskan sebagian "belum unggah". Datanya ada di sisi SSO Dapodik; bisa diambil?
8. **"Disetujui/Ditolak" dan "Layak/Tidak Layak"** dipakai bergantian di aplikasi. Diseragamkan seperti K10?
9. **Tenggat revisi paling lama 7 hari** (dari kode). Masih berlaku? Apa yang terjadi saat tenggat lewat: menu terkunci, otomatis Tidak Layak, atau menunggu verifikator?
10. **Peran `teknis` dan `ppk`** memakai halaman yang hampir sama. Dokumen tersendiri, atau cukup catatan beda menu?
11. **Mode gelap**, **komponen Auro atau token saja**, **teks berbahasa Inggris** ("Export", "Refresh", "Deadline", "Reset Filter", "Sign Out"): sama dengan fitur 02 §9.

## 10. Tugas uji pengguna

5 verifikator direktorat, di laptop kantor.

| # | Tugas | Yang diamati | Metrik |
|---|---|---|---|
| 1 | "Di tahap mana sekolah paling banyak tertahan?" | Alur Pengusulan Nasional | Jawaban benar; waktu |
| 2 | "Provinsi mana yang paling banyak sekolahnya belum mengunggah apa pun? Kabupaten mana di dalamnya?" | DIR-07 tab Belum Unggah | Sampai di kabupaten yang benar; jumlah salah klik |
| 3 | "Periksa SDN 2 Wonosari. Nyatakan ruang kelas ke-2 tidak layak." | Dialog Tidak Layak, alasan wajib | Berhasil; memahami galat alasan kosong |
| 4 | "Minta sekolah memperbaiki foto ruang perpustakaan, beri waktu 3 hari." | Revisi, pilihan cepat tenggat | Berhasil; waktu; memakai pilihan cepat atau isian |
| 5 | "Kenapa Simpan Hasil Verifikasi belum bisa ditekan?" | Keterangan sebab mati | Menjelaskan dengan benar |
| 6 | "Anda keliru menyatakan Layak. Batalkan." | "Layak - Klik untuk Ubah" | Menemukan tanpa bantuan |
| 7 | "Revisi mana yang sudah lewat tenggat hari ini?" | Beranda atau tab Revisi & Tenggat | Menyebut sekolah yang benar |
| 8 | "Buat lampiran rapat: rekap belum unggah sampai kabupaten/kota, PDF." | Dialog Export | Berkas yang benar; membaca filter yang ikut |
| 9 | "Di berkas Excel, jumlahkan belum unggah untuk Pulau Jawa." | Berkas hasil ekspor | Bisa menyaring dan menjumlah tanpa membersihkan data |

## 11. Checklist

| Item | Status |
|---|---|
| Halaman yang sudah ada mempertahankan susunan dan istilah `revit-fe-react` (§2.2, §6) | ✔ dari pembacaan kode; aplikasi tidak dijalankan |
| Tambahan hanya K11–K14, ditandai **baru** | ✔ |
| K12: Layak, Tidak Layak + alasan, catatan, Revisi + tenggat, ubah keputusan, simpan hasil | ✔ |
| K13: enam rekap; tiga digambar | ✔ sebagian: tab 4–6 belum digambar |
| K14: dialog ekspor, tata letak PDF dan Excel | ✔ |
| Semua state per layar | Sebagian: memuat dan gagal belum digambar untuk fitur ini |
| Kontras dihitung (§8.1) | ✔ |
| Status tidak hanya lewat warna | ✔ |
| Satu tombol primer per layar | ✔ |
| Tombol mati menyebut sebabnya | ✔ |
| Target sentuh ≥ 44 px untuk tombol ikon | ✔ |
| Tanpa gradien, bayangan kartu, lencana pil, emoji ikon | ✔ |
| Data untuk bagian baru | Belum: lihat §6.2 dan §6.6 |
| Layar ponsel | Belum: peran ini bekerja di laptop; tabel digulir mendatar seperti fitur 03 |
| Mode gelap | Belum: menunggu fondasi |
| Mockup high-fi | ✔ `mockup/src/fitur-04-pengusulan-direktorat/` (16 layar) |
