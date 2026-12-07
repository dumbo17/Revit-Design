# DESIGN Revit: UX/UI Pelaksanaan Revitalisasi Satuan Pendidikan

> **Status:** draf desain v0.2 (2026-12-07), turunan dari `PRD-revit-ID.md` v0.3 (2026-12-04). Belum direviu tim. v0.2 menetapkan Auro Design System tema Alaska sebagai dasar design system (§9).
>
> **Cakupan:** desain untuk fase B–F (persiapan → kesepakatan & PKS → penyaluran & pelaksanaan → pertanggungjawaban → adendum) di `revit-fe-react`, untuk semua jenjang, ditambah penyesuaian yang dibutuhkan fase A (filter tahun & jenjang, pengesahan SK Penetapan Sasaran).
>
> **Tanda:** **(≈)** = asumsi desain, perlu konfirmasi; **[PRD §x]** = rujukan ke bagian PRD.

## Daftar isi

1. [Asumsi](#1-asumsi)
2. [Design brief](#2-design-brief)
3. [Referensi & versi](#3-referensi--versi)
4. [Prinsip desain](#4-prinsip-desain)
5. [Arsitektur informasi](#5-arsitektur-informasi)
6. [User flow](#6-user-flow)
7. [Screen inventory](#7-screen-inventory)
8. [Pola UX inti](#8-pola-ux-inti)
9. [Design system](#9-design-system)
10. [Spesifikasi layar kunci (wireframe)](#10-spesifikasi-layar-kunci-wireframe)
11. [Konten & microcopy](#11-konten--microcopy)
12. [Aksesibilitas](#12-aksesibilitas)
13. [Responsif, lapangan, dan offline](#13-responsif-lapangan-dan-offline)
14. [Rencana prototipe & uji pengguna](#14-rencana-prototipe--uji-pengguna)
15. [Handoff ke revit-fe-react](#15-handoff-ke-revit-fe-react)
16. [Pertanyaan terbuka desain](#16-pertanyaan-terbuka-desain)
17. [Checklist pemeriksaan akhir](#17-checklist-pemeriksaan-akhir)

---

## 1. Asumsi

Diambil karena PRD tidak menyebutnya. Ganti bila tim punya keputusan lain.

| # | Asumsi | Dampak bila salah |
|---|---|---|
| A1 | Platform: **web responsif** (satu aplikasi `revit-fe-react`). Tidak ada aplikasi native. Pengisian lapangan lewat browser ponsel [PRD §15 Lapangan]. | Bila perlu app native, bagian §13 dan target sentuh perlu ditinjau ulang. |
| A2 | Logo dan aturan penempatannya mengikuti **Kepmendikdasmen No. 225/M/2025 tentang Identitas Visual**. Warna di §9.1 memakai nilai **tema Alaska dari Auro** apa adanya. Bila pedoman resmi mewajibkan warna tertentu, nilai `--ds-*` diganti di `revit-theme.css` (§9.0 butir 3). | Nilai token berubah; nama token dan komponen tetap. Kontras §9.1 dihitung ulang. |
| A3 | Pengguna kantor (pusat, keuangan, PPK/KPA, dinas) memakai laptop 1366–1920 px. Kepala sekolah dan fasilitator memakai ponsel Android kelas menengah dengan jaringan tidak stabil. | Prioritas breakpoint berubah. |
| A4 | Bahasa UI hanya Bahasa Indonesia. | Perlu i18n. |
| A5 | Design system Revit dibangun di atas **Auro Design System, tema Alaska** (§9). `revit-fe-react` dianggap belum memakai pustaka UI lain dan bisa memuat web component Auro. | Bila sudah ada pustaka lain, perlu keputusan: pindah ke Auro atau memetakan token Auro ke pustaka itu. |
| A6 | Tanda tangan kepala sekolah = OTP + gambar tanda tangan (≈ PRD §20 butir 5). PPK/KPA/Bendahara = BSrE (passphrase). | Alur tanda tangan kepsek berubah ke BSrE. |

## 2. Design brief

- **Pengguna & konteks.** Tiga kelompok besar: (1) **kepala sekolah/lembaga** yang mengisi dan menandatangani di sela tugas mengajar, sering dari ponsel di lokasi proyek; (2) **fasilitator & koordinator** yang memeriksa puluhan sekolah binaan sekaligus, butuh antrean kerja dan perbandingan dokumen; (3) **pejabat & staf pusat/keuangan** (PPK, KPA, Bendahara, Staf Keuangan, Admin Direktorat) yang menandatangani dan menyalurkan dana secara massal, di laptop, dengan konsekuensi hukum.
- **Kepribadian:** *tertib, tepercaya, membumi.* Tertib karena setiap langkah punya syarat; tepercaya karena menyangkut uang negara dan dokumen sah; membumi karena penggunanya kepala sekolah di seluruh Indonesia, bukan pengguna teknologi mahir.
- **Aset brand:** logo Tut Wuri Handayani dan identitas visual Kemendikdasmen (Kepmen 225/M/2025). Logo tidak dimodifikasi.
- **Pembeda dari revitsd-pro:** satu beranda yang menjawab "apa yang harus saya kerjakan sekarang", bukan menu panjang; status terlihat sama di semua peran; tindakan terkunci selalu menjelaskan alasannya.
- **Metafora material:** map berkas dan stempel. Dokumen tampil seperti kertas (latar putih, garis tegas), status seperti cap/stempel, bukan kartu mengambang.

## 3. Referensi & versi

Diverifikasi 2026-12-07.

| Sumber | Versi / tanggal | Yang dipakai |
|---|---|---|
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | W3C Recommendation, revisi 12 Des 2024 | Standar aksesibilitas level AA. W3C menganjurkan WCAG 2.2 dan kini juga tersedia sebagai ISO/IEC 40500:2025. WCAG 3 masih Working Draft (Mar 2026), tidak dipakai. |
| [WCAG 2 Overview](https://www.w3.org/WAI/standards-guidelines/wcag/) | changelog 16 Mei 2026 | Konfirmasi status versi. |
| Kepmendikdasmen No. 225/M/2025 tentang Identitas Visual Kemendikdasmen | 2025 | Sumber warna, logo, dan aturan penempatan logo (A2). Perlu diunduh dari JDIH Kemendikdasmen untuk mengambil kode warna resmi. |
| [Auro Design System](https://auro.alaskaair.com/), tema Alaska ([berkas tema](https://raw.githubusercontent.com/AlaskaAirlines/AuroDesignTokens/master/dist/themes/alaska/CSSCustomProperties--alaska.css)) | `design-tokens` 9.4.3, `webcorestylesheets` 13.0.0, `auro-formkit` 6.2.3; lisensi Apache-2.0; dicek 7 Des 2026 | **Dasar design system** (§9): token warna dan tipe, kelas tipografi, komponen. Nilai token dicocokkan langsung dengan berkas tema. Ringkasan dan contoh pemakaian ada di [`referensi/auro-alaska.md`](referensi/auro-alaska.md). |
| [GOV.UK Design System: Task list](https://design-system.service.gov.uk/components/task-list) & pola *Complete multiple tasks* | GOV.UK Frontend v5+ | **Pola:** daftar tugas berstatus untuk transaksi panjang yang diselesaikan dalam banyak sesi. Dipakai di beranda sekolah (§8.1). |
| [HMRC: Status tags in task list](https://design.tax.service.gov.uk/hmrc-design-patterns/status-tags-in-task-list-pages) | diarsipkan, tetap relevan | **Pola:** status lebih dari dua (belum mulai, sedang, ditolak, selesai) dengan teks, bukan hanya warna. |
| INA Digital (GovTech Indonesia, Perpres 82/2023) | diresmikan 27 Mei 2024 | Konteks: layanan pemerintah diarahkan terpadu. Desain Revit tidak meniru tampilan INA Digital, tetapi menjaga kesederhanaan bahasa dan alur agar mudah diintegrasikan kelak. |
| Pola produk nyata (dari pengetahuan internal, **perlu diverifikasi tim**) | — | Lihat di bawah. |

Pola dari produk nyata (satu pola per produk; tidak meniru tampilan):

| Produk | Pola yang diambil | Alasan |
|---|---|---|
| DocuSign / Privy (tanda tangan elektronik) | Penanda "isian berikutnya yang harus Anda tanda tangani" dan ringkasan dokumen sebelum tanda tangan | Kepsek dan PPK harus tahu persis apa yang ditandatangani |
| Linear / Jira (antrean kerja) | Antrean dengan filter tersimpan dan pintasan keyboard untuk aksi berulang | Fasilitator memverifikasi puluhan berkas per hari |
| Aplikasi perbankan Indonesia (internet banking korporat) | Pola *maker–checker* dan persetujuan massal dengan ringkasan total sebelum otorisasi | Mirip alur Staf Keuangan → PPK → KPA |
| Google Drive (versi berkas) | Riwayat versi per dokumen dengan siapa dan kapan | Dokumen persiapan berversi [PRD §14] |
| GitHub (pull request review) | Tampilan berdampingan versi lama vs baru dengan komentar per baris | Negosiasi RAB versi sekolah vs fasilitator |
| Aplikasi survei lapangan (KoboToolbox/ODK) | Formulir yang tetap tersimpan saat offline dan mengunggah ulang otomatis | Laporan berkala dengan foto GPS dari lokasi sinyal lemah |

## 4. Prinsip desain

1. **Satu pertanyaan per beranda: "Apa yang menunggu saya?"** Setiap peran membuka aplikasi dan langsung melihat pekerjaan yang menunggu tindakannya, diurutkan menurut umur [PRD §9, §13 Tunggakan].
2. **Status adalah bahasa bersama.** Tahap sekolah (`persiapan` … `selesai`) [PRD §8.3] tampil dengan label, ikon, dan warna yang sama di semua layar dan semua peran.
3. **Terkunci selalu menjelaskan.** Tombol yang tidak bisa dipakai tidak disembunyikan diam-diam; ia menampilkan alasan dan jalan keluarnya (mis. "Laporan kemajuan terkunci karena adendum sedang berjalan. Lihat adendum →") [PRD §8.1 Fase F, §12 pengaman penyaluran].
4. **Angka yang mengikat datang dari server.** UI menampilkan hasil hitungan BE (RAB, termin, saldo) dan tidak menghitung ulang nilai yang mengikat [PRD §12].
5. **Sebelum tanda tangan, tunjukkan apa yang ditandatangani.** Ringkasan nilai, pihak, dan nomor dokumen selalu tampil sebelum OTP/passphrase.
6. **Jenjang adalah data, desain juga.** Tidak ada layar khusus SD. Label, daftar dokumen wajib, dan termin dibaca dari konfigurasi; layar harus tahan terhadap jumlah item yang berbeda per jenjang [PRD §4].
7. **Jejak selalu tersedia.** Setiap objek (dokumen, RAB, laporan, PKS) punya tab Riwayat: siapa, peran, kapan, apa yang berubah [PRD §10.1 butir 7].

## 5. Arsitektur informasi

### 5.1 Kerangka global

```
┌─────────────────────────────────────────────────────────────────────┐
│ Top bar: Logo · Revit · [Tahun program ▾] [Jenjang ▾] · 🔔 · Akun ▾ │
├──────────────┬──────────────────────────────────────────────────────┤
│ Sidebar      │ Breadcrumb                                           │
│ (per peran)  │ Judul halaman                    Aksi utama halaman  │
│              │ ──────────────────────────────────────────────────── │
│              │ Konten                                               │
└──────────────┴──────────────────────────────────────────────────────┘
Mobile (< 768 px): sidebar → bottom navigation maks. 5 item; tahun & jenjang di menu Akun.
```

- **Pemilih Tahun program dan Jenjang** ada di top bar dan berlaku global [PRD §13: semua dashboard menerima filter tahun & jenjang]. Peran yang hanya punya satu jenjang/tahun melihatnya sebagai teks, bukan dropdown.
- Ikon 🔔 di atas hanya ilustrasi posisi; di UI memakai ikon dari set ikon (§9.7), bukan emoji.

### 5.2 Navigasi per peran

| Peran | Item navigasi (urutan) |
|---|---|
| Sekolah | Beranda (kartu tahap + daftar tugas) · Dokumen · RAB & Kesepakatan · Laporan · Keuangan sekolah · Adendum · Bantuan |
| Fasilitator | Antrean saya · Sekolah binaan · Laporan · Riwayat |
| Koordinator | Antrean saya · Sekolah binaan · Fasilitator · Monitoring |
| Staf Keuangan | Antrean · SK Penerima Bantuan · Penyaluran · e-Meterai |
| PPK / KPA / Bendahara | Menunggu tanda tangan · Riwayat tanda tangan · (PPK: SK Penetapan Sasaran) |
| Admin / Teknis Direktorat | Monitoring · Penugasan · Verifikasi pengajuan (tolak bantuan, adendum) · Buka kunci · Konfigurasi jenjang · Fase seleksi (menu lama) |
| Dinas / BPMP | Monitoring wilayah · Daftar sekolah (baca saja) · Fase seleksi (menu lama) |
| PTN (Ketua Tim, Pengawas) | Kinerja fasilitator · Sekolah PTN |

### 5.3 Halaman detail sekolah pelaksana (dipakai semua peran non-sekolah)

Satu halaman per `(sekolah, tahun)` dengan header tetap dan tab:

```
Header: Nama sekolah · NPSN · Jenjang · Kab/Kota · [Cap tahap] · Nilai bantuan · Fasil/Koor
Tab: Ringkasan | Persiapan | RAB & BA | PKS & SK | Penyaluran | Laporan | Pertanggungjawaban | Adendum | Riwayat
```

Tab yang belum relevan menurut tahap tetap tampil tetapi berlabel "Belum dimulai", supaya struktur sama untuk semua sekolah.

## 6. User flow

Notasi: ⬚ layar, ◇ keputusan, ⚠ jalur non-ideal. Kode langkah mengikuti PRD §8.2.

### 6.1 Sekolah: dari notifikasi sampai PKS (B0–C7)

```mermaid
flowchart TD
  N[Notifikasi/email: Sekolah Anda ditetapkan sebagai sasaran] --> L[Login SSO Datadik]
  L -->|gagal SSO| E1[⚠ Halaman bantuan login + kontak helpdesk]
  L --> H[⬚ Beranda: kartu tahap Persiapan + daftar tugas]
  H --> TB{Tolak bantuan?}
  TB -->|ya| TB1[⬚ Form alasan + berkas] --> TB2[⬚ Konfirmasi dampak: akses dikunci] --> X[⬚ Beranda status Menolak]
  TB -->|tidak| B2[⬚ Biodata + rekening]
  B2 --> B3[⬚ Unggah dokumen per jenis]
  B3 -->|unggah gagal / jaringan putus| E2[⚠ Antre unggah ulang otomatis]
  B3 --> W1[Menunggu verval fasil]
  W1 -->|ditolak| B3R[⬚ Dokumen ditolak + catatan → unggah versi baru] --> W1
  W1 -->|diterima| C1[⬚ Susun RAB]
  C1 --> C2[Negosiasi dengan fasil]
  C2 -->|fasil usul perubahan| C2a[⬚ Bandingkan versi → setuju / tanggapi] --> C2
  C2 -->|sepakat| C3[Verifikasi koordinator]
  C3 -->|ditolak| C1
  C3 --> C4[⬚ Tanda tangan BA: ringkasan nilai → OTP]
  C4 -->|OTP salah 3x / habis| E3[⚠ Kirim ulang OTP, jeda 60 dtk]
  C4 --> C5[⬚ Tanda tangan PKS: nilai = snapshot BA → OTP]
  C5 --> C7[Menunggu SK, nomor, TTE PPK, e-Meterai]
  C7 --> P[⬚ Beranda tahap Pelaksanaan + unduh PKS final]
```

### 6.2 Sekolah: laporan berkala dari lokasi proyek (D2–D4)

```mermaid
flowchart TD
  R0[Pengingat: laporan minggu ke-6 jatuh tempo besok] --> R1[⬚ Laporan: pilih periode]
  R1 --> R2[⬚ Progres per menu: persen + foto kamera]
  R2 -->|izin kamera/lokasi ditolak| E1[⚠ Petunjuk aktifkan izin; foto tanpa GPS tidak diterima]
  R2 -->|GPS di luar radius sekolah| E2[⚠ Peringatan + wajib isi keterangan]
  R2 --> R3[⬚ Keuangan periode: pengeluaran + bukti]
  R3 --> R4[⬚ Ringkasan + kirim]
  R4 -->|offline| E3[⚠ Tersimpan di perangkat, dikirim saat online]
  R4 --> R5[Verval fasil]
  R5 -->|minta perbaikan| R2
  R5 --> R6{Progres ≥ ambang laporan kemajuan & jalur dua termin?}
  R6 -->|ya| K[⬚ Laporan kemajuan → reviu fasil → TTD koordinator]
  R6 -->|tidak| R0
```

### 6.3 Fasilitator: antrean verval

```mermaid
flowchart LR
  Q[⬚ Antrean saya: urut umur, filter jenis] --> D[⬚ Panel verval: dokumen kiri, isian + checklist kanan]
  D -->|Terima| N1[Item berikut otomatis terbuka]
  D -->|Tolak| T[Catatan wajib, pilih alasan baku] --> N1
  D -->|berkas rusak / tidak terbaca| E[⚠ Tolak dengan alasan 'berkas tidak terbaca']
  N1 --> Q
  Q -->|antrean kosong| Z[⬚ Empty state: semua beres + ringkasan hari ini]
```

### 6.4 PPK / KPA / Bendahara: tanda tangan massal BSrE

```mermaid
flowchart TD
  A[⬚ Menunggu tanda tangan: 42 dokumen] --> F[Filter jenis: PKS / SK / Kuitansi]
  F --> S[Pilih beberapa / semua]
  S --> P[⬚ Pratinjau ringkasan: jumlah dokumen, total nilai, daftar sekolah]
  P --> O[⬚ Masukkan passphrase BSrE]
  O -->|passphrase salah| E1[⚠ Pesan dari BSrE, sisa percobaan]
  O -->|BSrE tidak tersedia| E2[⚠ Banner status integrasi; dokumen tetap di antrean]
  O --> R[⬚ Hasil: 40 berhasil, 2 gagal + alasan per dokumen + Coba lagi]
  R --> M[e-Meterai otomatis di latar → status per dokumen]
```

### 6.5 Staf Keuangan: penyaluran termin

```mermaid
flowchart TD
  S0[⬚ Penyaluran: tab Siap salur termin 1 / termin 2] --> S1[Pilih sekolah]
  S1 --> G{Syarat terpenuhi? PKS final, laporan kemajuan disetujui, rekening tidak diblokir}
  G -->|tidak| L[⚠ Baris terkunci + daftar syarat yang belum terpenuhi]
  G -->|ya| S2[⬚ Catat SPP → SPM → SP2D → Salur, per batch]
  S2 --> W[Peringatan: setelah SPP terbit, PKS/SK tidak bisa dibatalkan]
  W --> S3[Kuitansi dibuat → antre tanda tangan kepsek → bendahara → PPK]
```

### 6.6 Adendum (fase F, paralel)

Sekolah mengajukan → fasil → koordinator → Tim Substansi → BA → PKS adendum → TTE → e-Meterai. Selama status `adendum_berjalan`:
- Beranda sekolah menampilkan **pita adendum** di atas kartu tahap.
- Tombol *Kirim laporan kemajuan* dan *Kirim LPJ* terkunci dengan penjelasan (§8.4).

### 6.7 Admin Direktorat: verifikasi pengajuan tolak bantuan dari fasilitator

Antrean → detail (alasan, berkas, riwayat sekolah) → Setujui (status sekolah `menolak`) / Tolak (catatan wajib). Tombol tidak tersedia bila SPP termin 1 sudah terbit [PRD §8.5].

## 7. Screen inventory

ID memakai pola `Modul / Layar / State` agar sama dengan nama frame Figma dan nama komponen halaman.

| ID | Layar | Peran | State wajib | PRD |
|---|---|---|---|---|
| G-01 | Top bar + pemilih tahun & jenjang | Semua | satu opsi (teks), banyak opsi | §13 |
| G-02 | Notifikasi | Semua | kosong, belum dibaca, sudah dibaca | §14 |
| G-03 | Halaman terkunci / tidak berwenang | Semua | 403, sesi habis | §10 |
| S-01 | Beranda sekolah | Sekolah | tiap tahap §8.3, `menolak`, `adendum_berjalan`, `selesai` | §9 |
| S-02 | Tolak bantuan | Sekolah | form, konfirmasi, terkunci (SPP terbit) | §8.5 |
| S-03 | Biodata & rekening | Sekolah | draf, dikirim, ditolak, diterima, rekening diblokir | B2 |
| S-04 | Dokumen persiapan | Sekolah | belum unggah, mengunggah, gagal, menunggu, ditolak (catatan), diterima, versi | B3 |
| S-05 | RAB: susun | Sekolah | kosong, draf, melebihi pagu (galat), dikirim | C1, §12 |
| S-06 | RAB: bandingkan versi / negosiasi | Sekolah, Fasil | ada usulan, sepakat, ditolak koordinator | C2–C3 |
| S-07 | Tanda tangan dokumen (BA, PKS, kuitansi, LPJ) | Sekolah | ringkasan, OTP, OTP salah, berhasil, menunggu pihak lain | C4, C5, D1, E |
| S-08 | Laporan: daftar periode | Sekolah | belum jatuh tempo, jatuh tempo, terlambat, dikirim, perlu perbaikan, diterima | D2–D3 |
| S-09 | Laporan: isi progres + foto GPS | Sekolah | izin ditolak, di luar radius, offline tersimpan, mengunggah | D3, §15 |
| S-10 | Laporan kemajuan | Sekolah | terkunci (adendum), draf, reviu, disetujui | D4 |
| S-11 | LPJ + saldo akhir | Sekolah | saldo tidak seimbang (galat), dikirim, reviu, ditandatangani | E1–E3, §12 |
| S-12 | Adendum: ajukan & lacak | Sekolah | draf, tiap tahap pemeriksaan, selesai | F |
| F-01 | Antrean saya | Fasil, Koor | kosong, banyak, filter tanpa hasil | §9 |
| F-02 | Panel verval dokumen/laporan | Fasil | berkas tak terbaca, terima, tolak | B3, D3 |
| F-03 | Sekolah binaan | Fasil, Koor | kosong (belum ditugaskan), daftar | B0b |
| F-04 | Detail sekolah pelaksana (tab) | Non-sekolah | per tab: belum dimulai / berjalan / selesai | §5.3 |
| K-01 | SK Penerima Bantuan: buat & lacak | Staf Keu | draf, menunggu PPK, menunggu KPA, selesai | C6 |
| K-02 | Penyaluran per termin | Staf Keu | siap salur, terkunci (syarat), SPP…Salur, rekening diblokir | D1, D5 |
| K-03 | Monitor e-Meterai | Staf Keu, Admin | antre, proses, selesai, gagal-ulang, gagal-permanen, tinjau-manual, kuota menipis | §11 |
| T-01 | Menunggu tanda tangan (massal) | PPK, KPA, Bendahara | kosong, pilih, pratinjau, passphrase, hasil sebagian gagal, BSrE tidak tersedia | §11 |
| A-01 | Penugasan fasil/koordinator | Admin Dir | impor CSV (validasi baris), UI per sekolah | B0b |
| A-02 | Verifikasi pengajuan (tolak bantuan, adendum substansi) | Admin/Teknis Dir | antrean, detail, keputusan | §8.5, F |
| A-03 | Buka kunci / reset BA | Admin Dir | alasan wajib, konfirmasi | §10.2 |
| A-04 | Konfigurasi pelaksanaan per jenjang | Admin Dir | belum lengkap, lengkap, aktif (saklar) | §4 butir 7, §19 |
| A-05 | Laporan perbedaan revisi SK | Admin Dir | tidak ada perbedaan, ada perbedaan | §8.6 |
| A-06 | Pengesahan SK Penetapan Sasaran | PPK | draf, sah, revisi | §8.4, §17 |
| M-01 | Corong pelaksanaan | Pusat, Dinas, BPMP | per wilayah, drill-down | §13 |
| M-02 | Tunggakan per peran (umur 0–7, 8–30, >30 hari) | Pusat, Koor | — | §13 |
| M-03 | Konstruksi (kurva S) | Pusat, PTN, Koor | — | §13 |
| M-04 | Penyaluran | Keuangan, PPK | — | §13 |
| M-05 | Kinerja fasilitator | PTN, Koor | — | §13 |

## 8. Pola UX inti

### 8.1 Kartu tahap + daftar tugas (beranda sekolah)

Diadaptasi dari pola task list GOV.UK, diperluas untuk status lebih dari dua (pola HMRC).

```
┌ Tahap 2 dari 6 · KESEPAKATAN ─────────────────────────────── [cap: Berjalan] ┐
│ Nilai pagu penetapan  Rp 412.500.000      Fasilitator: Rina Marlina (UNS)    │
│ ───────────────────────────────────────────────────────────────────────────  │
│ Persiapan            ✓ Selesai 14 Feb 2027                                   │
│ Kesepakatan                                                                  │
│   Susun RAB                                   Dikirim                         │
│   Tanggapi usulan fasilitator                 Perlu tindakan Anda  →         │
│   Tanda tangan Berita Acara                   Belum bisa dimulai             │
│ PKS                                           Belum dimulai                  │
└──────────────────────────────────────────────────────────────────────────────┘
```

- Status teks baku: **Belum dimulai · Belum bisa dimulai · Perlu tindakan Anda · Sedang diperiksa · Perlu perbaikan · Selesai**. Setiap status punya ikon + teks; warna hanya penguat.
- "Belum bisa dimulai" selalu bisa dibuka (tooltip/expand) untuk melihat syarat yang belum terpenuhi.
- Hanya satu baris "Perlu tindakan Anda" yang ditonjolkan sebagai aksi utama.

### 8.2 Antrean kerja

- Kolom: sekolah, jenis pekerjaan, tahap, **umur** (hari sejak masuk antrean, dengan pita 0–7 / 8–30 / >30 sesuai PRD §13), tenggat.
- Urutan bawaan: umur terlama dulu. Filter tersimpan per pengguna (localStorage, dibungkus try/catch).
- Pilihan baris disimpan aplikasi, bukan komponen tabel. Mengganti filter mengosongkan pilihan, supaya tidak ada item tersembunyi yang ikut diproses (§9.0 butir 8).
- Keyboard (desktop): `J/K` pindah item, `Enter` buka, `A` terima, `R` tolak (buka catatan). Pintasan dapat dimatikan dan selalu ada padanan tombol (WCAG 2.1.4).

### 8.3 Panel verval berdampingan

Dua kolom: kiri pratinjau dokumen/foto (zoom, putar, peta lokasi foto), kanan isian sekolah + checklist syarat dari konfigurasi jenjang + catatan. Tombol **Terima** dan **Minta perbaikan** di bawah kanan; *Minta perbaikan* mewajibkan alasan baku + catatan bebas. Di < 1024 px panel menjadi tab "Dokumen | Periksa".

### 8.4 Aksi terkunci

Komponen `LockedAction`: tombol nonaktif + ikon gembok + satu kalimat alasan + tautan ke penyebab. Alasan yang dikenali (dari BE):

| Kode kunci | Kalimat |
|---|---|
| `SPP_TERBIT` | PKS dan SK tidak bisa dibatalkan karena SPP termin 1 sudah terbit pada {tanggal}. |
| `ADENDUM_BERJALAN` | Terkunci selama adendum {nomor} diperiksa. |
| `SYARAT_BELUM` | Lengkapi dulu: {daftar syarat}. |
| `REKENING_DIBLOKIR` | Rekening sekolah sedang diblokir. Hubungi Staf Keuangan. |
| `BUKAN_CAKUPAN` | Sekolah ini tidak termasuk penugasan Anda. |
| `JENJANG_BELUM_AKTIF` | Pelaksanaan {jenjang} {tahun} belum dibuka. |

UI tidak menebak alasan; BE mengembalikan kode + parameter.

### 8.5 Tanda tangan dan OTP

1. Ringkasan: jenis dokumen, nomor (bila ada), pihak, nilai, tautan "Lihat dokumen lengkap" (PDF).
2. Kotak centang pernyataan ("Saya telah membaca dan menyetujui isi dokumen ini").
3. OTP 6 digit (input terpisah dengan `autocomplete="one-time-code"`), hitung mundur kirim ulang 60 detik. Atau passphrase BSrE untuk pejabat.
4. Hasil: sukses + siapa yang menandatangani berikutnya.

Tidak ada pengisian otomatis OTP oleh aplikasi; tidak menampilkan OTP di layar mana pun.

### 8.6 Cap status (stempel)

Status tahap dan dokumen ditampilkan sebagai **cap**: teks kapital kecil (`type/caption`), border 1.5 px, sudut 2 px, ikon di kiri. Bukan pil bulat bergradien. Teks cap selalu `text/primary`; warna status ada di latar, garis, dan ikon (§9.1). Pemetaan:

| Tahap / status | Ikon | Token warna |
|---|---|---|
| Persiapan | map-terbuka | `status/neutral` |
| Kesepakatan | jabat-dokumen | `status/info` |
| PKS | pena | `status/info` |
| Pelaksanaan | helm-proyek | `status/progress` |
| Pertanggungjawaban | buku-kas | `status/progress` |
| Selesai | cek-lingkar | `status/success` |
| Menolak | lingkar-silang | `status/danger` |
| Adendum berjalan (bendera) | dokumen-ubah | `status/warning` |

| Token | Latar | Garis dan ikon | Teks |
|---|---|---|---|
| `status/neutral` | `#f7f7f7` | `#585e67` | `#2a2a2a` |
| `status/info` | `#ebf3f9` | `#01426a` | `#2a2a2a` |
| `status/progress` | `#00274a` | `#ffffff` | `#ffffff` |
| `status/success` | `#d6eac7` | `#447a1f` | `#2a2a2a` |
| `status/danger` | `#fbc6c6` | `#e31f26` | `#2a2a2a` |
| `status/warning` | `#fff0b2` | garis `#585e67`, ikon `#2a2a2a` | `#2a2a2a` |

### 8.7 Uang

- Format: `Rp 412.500.000` (spasi tipis setelah Rp, titik ribuan, tanpa desimal kecuali ada sen). Angka memakai **tabular figures** dan rata kanan di tabel.
- Input Rupiah: menerima angka saja, memformat saat blur, tidak saat mengetik.
- Selisih dan sisa dana negatif ditampilkan dengan tanda minus dan label teks ("Kurang Rp 1.200.000"), bukan hanya merah.

### 8.8 Riwayat (audit)

Daftar waktu terbalik: `{tanggal jam WIB/WITA/WIT} · {nama} ({peran}) · {aksi}` + "Lihat perubahan" untuk perbandingan sebelum/sesudah. Zona waktu mengikuti lokasi pengguna, ditulis eksplisit. BE mengirim waktu sebagai ISO 8601 lengkap dengan offset (mis. `2027-05-12T14:30:00+07:00`); UI tidak menebak zona dari nama wilayah.

## 9. Design system

**Dasar: Auro Design System, tema Alaska (`aag-theme-as`).** Token warna dan tipe, kelas tipografi, dan komponen dasar diambil dari Auro. Revit menambahkan lapisan sendiri di atasnya: token semantik pendek (§9.1), ukuran huruf, spasi, radius, gerak, dan komponen domain (cap status, antrean, panel tanda tangan). Rujukan lengkap ada di [`referensi/auro-alaska.md`](referensi/auro-alaska.md).

Token disimpan sebagai CSS variables. **Tidak ada nilai mentah di komponen**: komponen memakai token semantik Revit, dan token semantik menunjuk ke token `--ds-*` milik Auro.

### 9.0 Aturan memakai Auro

1. **Satu tema.** `<html data-aag-theme="aag-theme-as">`. Tidak ada tema bersarang. Alaska Classic (`aag-theme-asc`), Hawaiian (`aag-theme-ha`), Atmos (`aag-theme-atm`), dan Auro Classic tidak dipakai, dan nilainya tidak dicampur ke layar Revit.
2. **Tiga lapis dimuat bersama.** Token memberi nilai, Web Core Style Sheets (WCSS) memberi gaya dasar dan kelas tipografi, paket komponen mendaftarkan custom element. Memasang salah satunya saja belum menghasilkan halaman yang utuh.

   | Lapis | Paket | Versi di npm (7 Des 2026) |
   |---|---|---|
   | Token | `@aurodesignsystem/design-tokens` → `dist/themes/alaska/CSSCustomProperties--alaska.css` | 9.4.3 |
   | Gaya dasar | `@aurodesignsystem/webcorestylesheets` → `dist/bundled/themes/alaska.global.min.css` | 13.0.0 |
   | Komponen form | `@aurodesignsystem/auro-formkit` (input, select, combobox, checkbox, radio, datepicker, dropdown, menu, counter, form) | 6.2.3 |
   | Komponen lain | satu paket per komponen, lihat §9.6 | lihat §9.6 |

   Versi dikunci lewat lockfile. Ganti versi mayor hanya setelah catatan migrasinya dibaca.
3. **Token Revit menunjuk ke token Auro.** Contoh: `--revit-action-primary: var(--ds-advanced-color-button-primary-background)`. Bila kode warna resmi Kemendikdasmen sudah ada (A2), yang diganti adalah nilai `--ds-*` di satu berkas `revit-theme.css` yang dimuat setelah berkas tema Alaska. Komponen dan dokumen fitur tidak ikut berubah.
4. **Warna brand bukan warna teks.** Teks bacaan memakai `texticon-default` (`#2a2a2a`) dan `texticon-muted` (`#676767`). Biru `brand-primary` hanya untuk hal yang bisa ditekan dan penekanan interaktif.
5. **Warna aksen bukan status.** `brand-secondary` (cyan `#5de3f7`) dan `brand-tertiary` (hijau `#a3cd6a`) tidak membawa arti status dan tidak dipakai untuk teks. Di Revit keduanya hanya boleh muncul sebagai seri kedua/ketiga di grafik monitoring (≈). Token `fare-*` dan `tier-*` adalah milik domain penerbangan dan tidak dipakai.
6. **Tipografi lewat kelas WCSS.** Pakai kelas yang tersedia (mis. `body-default`, `body-lg`, serta kelompok heading, display, dan accent). Jangan menulis ulang aturan font per elemen.
7. **Komponen menampilkan, aplikasi menyimpan keadaan.** Pilihan baris, filter, dan hasil tindakan disimpan oleh aplikasi dan dicerminkan lewat atribut ARIA (`aria-pressed`, `aria-selected`, `aria-current`). Jangan mengarang event atau properti yang tidak ada di dokumentasi komponen.
8. **Ganti filter, kosongkan pilihan.** Bila filter berubah sehingga item terpilih bisa tersembunyi, pilihan dan ringkasannya dikosongkan. Berlaku di antrean (§8.2) dan tanda tangan massal (T-01): total nilai tidak boleh menghitung dokumen yang tidak terlihat.
9. **Nama elemen bawaan.** `register(name)` dengan nama lain hanya dipakai bila dua versi komponen yang sama memang harus hidup di satu halaman.
10. **Spasi, radius, ukuran huruf, dan gerak adalah keputusan Revit.** Berkas tema Alaska tidak memuat token ukuran, spasi, radius, atau gerak. Nilai di §9.2–§9.5 tidak boleh disebut token Auro.
11. **Tanpa spinner untuk perubahan seketika.** Loader hanya untuk pekerjaan yang menunggu server.
12. **Yang tidak dipakai:** `auro-flight`, `auro-flightline`, `auro-carousel`, `auro-slideshow`, `auro-lockup`, logo dan nama Alaska Airlines, serta huruf AS Circular dan Good OT (§9.2).

### 9.1 Warna

Nilai di bawah dicocokkan dengan berkas tema Alaska pada 7 Des 2026 (222 token `--ds-*`). Awalan `--ds-basic-color-` dan `--ds-advanced-color-` disingkat menjadi `basic/` dan `advanced/`.

Token Auro yang dipakai Revit:

| Token Auro | Nilai | Peran di Revit |
|---|---|---|
| `basic/brand-primary` | `#01426a` | Biru utama: tombol, tautan di latar berwarna, penanda aktif. Biru tua yang tenang, cocok dengan kepribadian *tepercaya*. |
| `basic/brand-primary-bold` | `#00274a` | Hover tombol utama, permukaan gelap (`surface-inverse`). |
| `basic/brand-primary-subtle` | `#2875b5` | Tautan (`advanced/hyperlink-text`), seri utama grafik. |
| `basic/brand-primary-muted` | `#ebf3f9` | Latar info, baris terpilih. |
| `basic/texticon-default` | `#2a2a2a` | Teks utama dan ikon. |
| `basic/texticon-muted` | `#676767` | Teks pendukung. |
| `basic/texticon-disabled` | `#d0d0d0` | Hanya label kontrol nonaktif. Tidak untuk kalimat alasan (§8.4). |
| `basic/border-bold` | `#585e67` | Garis tepi input dan kontrol buatan Revit. |
| `basic/border-default` | `#959595` | Garis pemisah yang tidak membawa arti. |
| `basic/border-subtle` | `#dddddd` | Garis tepi panel, pemisah baris tabel. |
| `basic/page-background-default`, `basic/surface-default` | `#ffffff` | Latar halaman dan permukaan. |
| `basic/surface-neutral-subtle` / `surface-neutral` | `#f7f7f7` / `#f2f2f2` | Area redup, kepala tabel, hover baris. |
| `basic/status-success` / `-subtle` | `#447a1f` / `#d6eac7` | Selesai, diterima. |
| `basic/status-warning` / `-subtle` | `#fac200` / `#fff0b2` | Peringatan, adendum berjalan. |
| `basic/status-error` / `-subtle` | `#e31f26` / `#fbc6c6` | Ditolak, galat. |
| `basic/status-info` / `-subtle` | `#01426a` / `#ebf3f9` | Informasi, sedang diperiksa. |
| `advanced/button-primary-*` | latar `#01426a`, hover `#00274a`, nonaktif `#acc9e2`, teks `#ffffff` | Tombol utama. |
| `advanced/button-secondary-*` | latar `#ffffff`, hover `#f2f2f2`, border dan teks `#01426a` | Tombol sekunder. |
| `advanced/button-ghost-text` | `#01426a` | Tombol teks. |
| `advanced/state-focused` | `#01426a` | Cincin fokus. |
| `advanced/boolean-error-hover` | `#b1161c` | Hover tombol destruktif. |
| `advanced/skeleton-background` / `-wave` | `#f7f8fa` / `#e4e8ec` | Skeleton. |
| `advanced/shared-scrim` | `rgba(0,0,0,0.5)` | Tirai di belakang modal. |

Token semantik Revit (nama ini yang dipakai di dokumen fitur dan di kode):

| Token Revit | Menunjuk ke | Nilai |
|---|---|---|
| `bg/page`, `bg/surface` | `basic/page-background-default`, `basic/surface-default` | `#ffffff` |
| `bg/subtle` | `basic/surface-neutral-subtle` | `#f7f7f7` |
| `bg/hover` | `basic/surface-neutral` | `#f2f2f2` |
| `bg/inverse` | `basic/surface-inverse` | `#00274a` |
| `text/primary` | `basic/texticon-default` | `#2a2a2a` |
| `text/secondary` | `basic/texticon-muted` | `#676767` |
| `text/on-inverse` | `basic/texticon-inverse` | `#ffffff` |
| `text/link` / hover | `advanced/hyperlink-text` / `-hover` | `#2875b5` / `#01426a` |
| `action/primary` / hover | `advanced/button-primary-background` / `-hover` | `#01426a` / `#00274a` |
| `action/on-primary` | `advanced/button-primary-text` | `#ffffff` |
| `action/danger` / hover *(lapisan Revit, ≈)* | `basic/status-error` / `advanced/boolean-error-hover` | `#e31f26` / `#b1161c` |
| `border/subtle` | `basic/border-subtle` | `#dddddd` |
| `border/strong` | `basic/border-bold` | `#585e67` |
| `focus/ring` | `advanced/state-focused` | `#01426a`, 3 px, jarak 2 px |
| `status/{success,warning,danger,info}` | `basic/status-*` dan `-subtle` | lihat aturan di bawah |
| `status/neutral` | latar `bg/subtle`, garis `border/strong` | `#f7f7f7`, `#585e67` |
| `status/progress` | latar `bg/inverse`, teks `text/on-inverse` | `#00274a`, `#ffffff` |

Berkas tema tidak memuat token tombol destruktif dan token keadaan ditekan. `action/danger` karena itu ditetapkan di lapisan Revit, dan keadaan ditekan memakai nilai hover.

Rasio kontras (rumus luminans relatif WCAG, dihitung 7 Des 2026):

| Pasangan | Rasio | Syarat | Hasil |
|---|---|---|---|
| `text/primary` di putih / `bg/subtle` / `bg/hover` | 14.35 / 13.40 / 12.82 | 4.5 | Lolos |
| `text/secondary` di putih / `bg/subtle` / `bg/hover` / latar info | 5.66 / 5.28 / 5.05 / 5.04 | 4.5 | Lolos |
| Putih di `action/primary` / hover | 10.56 / 15.12 | 4.5 | Lolos |
| `action/primary` di putih / latar info | 10.56 / 9.41 | 4.5 | Lolos |
| `text/link` di putih / `bg/subtle` | 4.88 / 4.56 | 4.5 | Lolos, tipis |
| `text/link` di latar info / `bg/hover` | 4.35 / 4.36 | 4.5 | **Gagal** |
| `border/strong` di putih / `bg/subtle` | 6.54 / 6.10 | 3.0 | Lolos |
| `basic/border-default` di putih | 2.995 | 3.0 | **Gagal** |
| `focus/ring` di putih | 10.56 | 3.0 | Lolos |
| `status-error` di putih (teks galat, garis input) | 4.68 | 4.5 | Lolos, tipis |
| `status-error` di `bg/subtle` / di `status-error-subtle` | 4.37 / 3.12 | 4.5 | **Gagal** untuk teks; cukup untuk ikon dan garis (3.0) |
| Putih di `action/danger` / hover | 4.68 / 7.00 | 4.5 | Lolos |
| `status-success` di putih / di `status-success-subtle` | 5.19 / 4.06 | 4.5 | Lolos di putih; di latar subtle hanya untuk ikon dan garis |
| `status-warning` di putih | 1.64 | 3.0 | **Gagal** |
| `text/primary` di latar subtle sukses / peringatan / galat / info | 11.25 / 12.55 / 9.57 / 12.80 | 4.5 | Lolos |
| `text/primary` di `status-warning` (isi penuh) | 8.74 | 4.5 | Lolos |
| Putih di `bg/inverse` | 15.12 | 4.5 | Lolos |

Aturan yang lahir dari hitungan itu:

- **Teks di dalam banner dan cap selalu `text/primary`.** Warna status dipakai untuk latar subtle, garis, dan ikon, tidak untuk teks.
- **Kuning peringatan hanya sebagai isi.** `status-warning` tidak pernah menjadi teks, ikon, atau garis di latar putih. Banner dan cap peringatan memakai latar `status-warning-subtle`, garis `border/strong`, dan ikon `text/primary`.
- **Garis tepi kontrol memakai `border/strong`**, bukan `basic/border-default` yang jatuh sedikit di bawah 3:1.
- **Tautan di latar info atau di baris yang sedang di-hover** memakai `action/primary` dan bergaris bawah, bukan `text/link`.
- **Teks galat hanya di latar putih.** Di area `bg/subtle`, pesan galat memakai `text/primary` dengan ikon galat.
- **Cincin fokus di atas tombol biru** sewarna dengan tombolnya (1.00), jadi selalu diberi jarak putih 2 px. Jarak putih itu terhadap cincin dan tombol berasio 10.56.
- Label tombol nonaktif (`#ffffff` di `#acc9e2`, 1.72) dikecualikan WCAG, tetapi alasan terkuncinya ditulis dengan `text/secondary` (§8.4).

**Mode gelap ditunda (≈).** Berkas tema Alaska tidak memuat nilai mode gelap, hanya token `-inverse` untuk permukaan gelap di halaman terang. Nilai gelap di draf v0.1 dicabut supaya tidak ada dua sumber warna. Permukaan gelap yang masih perlu (mis. cap Pelaksanaan) memakai `bg/inverse` dan `text/on-inverse`.

### 9.2 Tipografi

- **Peran tipe mengikuti Auro:** body, heading, display, accent. Tinggi baris, bobot, dan jarak huruf diambil dari token `--ds-basic-type-*`.
- **Keluarga huruf: Plus Jakarta Sans**, menggantikan nilai `--ds-basic-type-family-body`, `-heading`, `-display`, dan `-accent` lewat `revit-theme.css`. AS Circular dan Good OT adalah huruf merek Alaska Airlines yang tidak ikut dalam paket dan tidak dipakai. Plus Jakarta Sans dipilih karena berlisensi OFL, dirancang di Indonesia, dan bentuk hurufnya terbuka di layar kecil. Dimuat sebagai satu berkas variabel supaya bobot 300, 450, dan 700 tersedia (≈ cek rentang bobot di versi yang dipakai) dengan `font-display: swap`.
- **Cadangan** memakai tumpukan cadangan Auro: `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`.
- **IBM Plex Mono** hanya untuk NPSN, nomor dokumen, kode SPP/SP2D, dan angka tabel bila fitur `tnum` tidak tersedia di huruf utama.

Token tipe Auro yang dipakai:

| Token Auro (`--ds-basic-type-`) | Nilai |
|---|---|
| `weight-heading`, `weight-display` | 300 |
| `weight-body` / `weight-body2` | 450 / 700 |
| `weight-accent` / `weight-accent2` | 450 / 500 |
| `line-height-heading`, `line-height-display` | 1.3 |
| `line-height-body` / `body2` / `body3` / `body4` / `body5` | 1.625rem (26 px) / 1.5rem (24) / 1.25rem (20) / 1rem (16) / 0.875rem (14) |
| `letter-spacing-accent` / `accent2` | 0.05em / 0.10em |

Skala Revit (ukuran adalah keputusan Revit; tinggi baris dan bobot dari token di atas):

| Token Revit | Ukuran / tinggi baris | Bobot | Peran Auro | Pakai |
|---|---|---|---|---|
| `type/display` | 32 / 42 | 300 | display | Angka besar dashboard (desktop saja). Bukan heading di struktur dokumen. |
| `type/h1` | 24 / 31 | 300 | heading | Judul halaman |
| `type/h2` | 20 / 26 | 300 | heading | Judul bagian, kartu tahap |
| `type/h3` | 16 / 24 | 700 | body2 | Sub-bagian, judul tabel, label kolom |
| `type/body` | 16 / 26 | 450 | body | Isi, input |
| `type/body-sm` | 14 / 20 | 450 | body3 | Tabel padat, meta, teks bantuan |
| `type/caption` | 12 / 16 | 450, kapital, jarak huruf 0.05em | accent | Cap status, label kecil |
| `type/mono` | 14 / 20 | 500 | (Revit) | Nomor dokumen, NPSN |

- `type/h3` sengaja memakai bobot 700. Pada 16 px, bobot heading 300 akan tampak lebih lemah daripada isi (450), sehingga urutan baca terbalik.
- Judul berbobot 300 perlu diuji di ponsel Android kelas menengah di luar ruangan (≈). Bila sulit dibaca, `weight-heading` dinaikkan di `revit-theme.css`, bukan per layar.
- Skala ~1.2. Isi tidak pernah di bawah 16 px di ponsel. Panjang baris teks bebas maks. 72 karakter.

### 9.3 Spacing & grid

Keputusan Revit, bukan token Auro (§9.0 butir 10).

- Basis 4: `space/1`=4, `2`=8, `3`=12, `4`=16, `5`=24, `6`=32, `7`=48, `8`=64.
- Grid: mobile 4 kolom (margin 16, gutter 16), tablet 8 kolom (24/24), desktop 12 kolom (32/24), lebar konten maks. 1440 px; tabel monitoring boleh penuh layar.
- Kepadatan: dua mode, **Nyaman** (bawaan, baris tabel 48 px) dan **Padat** (40 px) untuk fasilitator/keuangan. Target sentuh tetap ≥ 44 px di ponsel.

### 9.4 Radius & elevasi

Keputusan Revit, bukan token Auro.

- Radius komponen buatan Revit: `radius/sm`=2 (cap, tag), `radius/md`=4 (panel, kartu tahap), `radius/lg`=8 (bottom sheet). Sudut kecil dipilih karena kepribadian *tertib*: dokumen dan formulir resmi bersudut tegas.
- Komponen Auro (tombol, input, dialog) memakai radius bawaannya dan tidak ditimpa. Selisih bentuk antara komponen Auro dan panel Revit diperiksa saat mockup high-fi (≈).
- Elevasi: permukaan dibedakan dengan **border**, bukan bayangan. Bayangan hanya untuk lapisan yang melayang: `elevation/overlay` (dropdown, toast) dan `elevation/modal`.

### 9.5 Motion

Keputusan Revit, bukan token Auro.

| Token | Nilai | Pakai |
|---|---|---|
| `motion/fast` | 120 ms, `ease-out` | Hover, tekan |
| `motion/base` | 200 ms, `cubic-bezier(.2,0,0,1)` | Buka panel, dropdown |
| `motion/slow` | 280 ms | Bottom sheet, modal |

Tidak ada animasi dekoratif. `prefers-reduced-motion: reduce` → durasi 0, kecuali indikator progres unggah.

### 9.6 Komponen

Setiap komponen punya state: default, hover, pressed, focus-visible, disabled, loading, error (bila relevan).

Kolom **Dasar** menyebut komponen Auro yang dipakai, atau "Revit" bila komponen dibuat sendiri dari token §9.1–§9.5. Paket bernama `@aurodesignsystem/<nama>`; versi adalah versi terbaru di npm pada 7 Des 2026. **Baru `auro-input` yang kontraknya sudah dibaca** (lewat rujukan). Atribut, slot, dan event komponen lain wajib dibaca di dokumentasinya sebelum mockup high-fi (≈).

| Komponen | Dasar | Varian | Catatan perilaku & aksesibilitas |
|---|---|---|---|
| Button | `auro-button` 13.0.4 | primary, secondary, ghost (teks), danger *(Revit)* | Label kata kerja ("Kirim RAB", bukan "OK"). Loading: label tetap + loader, lebar tidak berubah. Satu primary per layar. |
| LockedAction | Revit, membungkus `auro-button` | — | §8.4. `aria-disabled="true"` (tetap bisa difokus) + `aria-describedby` ke alasan. Alasan ditulis `text/secondary`. |
| TextField | `auro-input` (formkit 6.2.3) | default, Rupiah, NIK/NPSN (mono) | Label dan teks bantuan lewat slot `label` dan `helpText`. Validasi berjalan saat blur; `validateOnInput` dan `noValidate` mengubah waktunya. Tombol hapus mengembalikan nilai `undefined`, jadi FE memperlakukan `undefined` sebagai kosong. |
| OTP, Textarea | Revit | — | Tidak ada di daftar formkit. Dibuat dari elemen HTML asli dengan token yang sama. |
| Select / Combobox | `auro-select`, `auro-combobox` (formkit) | tunggal, cari (sekolah, wilayah) | Combobox ARIA 1.2. |
| Datepicker | `auro-datepicker` (formkit) | tunggal, rentang | Tanggal tampil `12 Mei 2027` (§11). |
| Checkbox, Radio | `auro-checkbox`, `auro-radio` (formkit) | — | — |
| Switch | Revit, memakai token `advanced/boolean-*` | — | Hanya untuk pengaturan yang langsung berlaku (mis. saklar jenjang aktif, dengan konfirmasi). |
| FileUpload | Revit | dokumen, foto kamera | Tampilkan jenis & ukuran maks dari konfigurasi; progres per berkas; antre ulang bila gagal; pratinjau. |
| PhotoCapture | Revit | — | Kamera belakang, stempel waktu + koordinat ditanam di metadata dan ditampilkan sebagai keterangan; peta kecil. |
| TaskList | Revit | — | §8.1. `<ol>` dengan status sebagai teks. |
| StatusStamp (cap) | Revit | tahap, dokumen | §8.6. |
| WorkQueue (tabel) | Revit | nyaman, padat | Header lengket, sort, filter, pilih massal, pita umur. Ganti filter mengosongkan pilihan (§9.0 butir 8). |
| DataTable | `auro-table` 5.1.3 untuk tabel baca saja | — | Angka rata kanan, `tnum`; kosong/memuat/galat. Baris yang bisa diperluas dan pilih massal memakai WorkQueue. |
| DiffView | Revit | RAB, dokumen | Dua kolom, perubahan ditandai garis kiri + label "Diubah fasilitator". |
| SignaturePanel | Revit, di dalam `auro-dialog` | OTP, BSrE | §8.5. |
| MoneySummary | Revit | — | Pagu · disepakati · tersalur · sisa; tiap angka berlabel. |
| Timeline / Riwayat | Revit | — | §8.8. |
| Banner | `auro-alert` 5.0.5 (≈) | info, peringatan, galat, status integrasi | Persisten sampai kondisi hilang; bukan toast. Teks `text/primary` (§9.1). |
| Toast | `auro-toast` 4.1.2 | sukses, galat ringan | 5 detik, `role="status"`; tidak untuk galat yang butuh tindakan. |
| Modal | `auro-dialog` 4.2.4 | konfirmasi, destruktif | Fokus terperangkap, `Esc` menutup, kembali ke pemicu. |
| BottomSheet, panel samping | `auro-drawer` 5.2.3 | — | Bottom sheet di mobile. |
| EmptyState | Revit | antrean kosong, belum ditugaskan, belum ada data | Satu kalimat keadaan + satu aksi bila ada. Tanpa ilustrasi stok. |
| Skeleton, Loader | `auro-skeleton` 5.0.3, `auro-loader` 6.3.2 | baris tabel, kartu tahap | Skeleton berbentuk sama dengan konten akhir. Loader hanya saat menunggu server. |
| Tabs | `auro-tabs` 2.0.0 | halaman detail sekolah | Tab berlabel status kecil di bawah judul. |
| Accordion, Popover | `auro-accordion` 6.4.1, `auro-popover` 6.1.3 | — | Membuka syarat "Belum bisa dimulai" (§8.1); tanggal lengkap di antrean. |
| Tautan | `auro-hyperlink` 8.0.8 | — | Warna mengikuti aturan tautan §9.1. |
| Sidebar, Breadcrumb | `auro-sidenav` 5.1.2, `auro-nav` 4.1.3 (≈) | — | `nav` berlabel; item aktif ditandai bentuk (garis kiri) + `aria-current`. |
| Top bar, BottomNav | Revit | — | Sama seperti di atas. |
| Filter tahun & jenjang | Revit, memakai `auro-select` | — | Perubahan memuat ulang data dan diumumkan lewat `aria-live`. |

### 9.7 Ikon & ilustrasi

- Satu set ikon: **`auro-icon`** 9.2.2 dengan pustaka `@alaskaairux/icons` 5.32.0 (Apache-2.0), ukuran 16/20/24. Tidak dicampur dengan set lain.
- Ikon khusus domain (helm proyek, meterai, kuitansi, stempel) digambar sendiri mengikuti ketebalan garis set itu. Ikon bertema penerbangan dari pustaka tidak dipakai.
- Tidak ada emoji sebagai ikon. Tidak ada ilustrasi stok; empty state cukup ikon besar 48 px + teks.

## 10. Spesifikasi layar kunci (wireframe)

Wireframe low-fi teks; mockup high-fi dibuat di Figma/artifact Design dengan nama frame sesuai §7.

### 10.1 S-01 Beranda sekolah (mobile 360 px)

```
┌──────────────────────────────┐
│ ≡  Revit         2027 · SD   │
├──────────────────────────────┤
│ SDN 2 Wonosari               │
│ NPSN 20312345 · Gunungkidul  │
│ [CAP: PELAKSANAAN]           │
│ Tahap 4 dari 6               │
├──────────────────────────────┤
│ ▌Perlu tindakan Anda         │
│ ▌Laporan minggu ke-6         │
│ ▌Jatuh tempo besok, 12 Mei   │
│ ▌[ Isi laporan ]             │
├──────────────────────────────┤
│ Dana                         │
│ Disepakati   Rp 398.750.000  │
│ Tersalur     Rp 279.125.000  │
│ (Termin 1 dari 2)            │
├──────────────────────────────┤
│ Daftar tugas tahap ini   ▸   │
│ Riwayat                  ▸   │
├──────────────────────────────┤
│ Beranda Dokumen Laporan Lain │
└──────────────────────────────┘
```

State: kosong tidak berlaku (sekolah pelaksana selalu punya tahap); `menolak` → hanya kartu status + FAQ + riwayat; `adendum_berjalan` → pita peringatan di atas kartu tindakan; memuat → skeleton kartu.

### 10.2 F-01 + F-02 Antrean dan panel verval (desktop 1440 px)

```
┌ Antrean saya (37) ─ [Jenis ▾][Tahap ▾][Kab/Kota ▾] ─────── Mode: Padat ┐
│ Umur │ Sekolah              │ Pekerjaan               │ Tenggat        │
│ 12 h │ SDN 1 Playen          │ Dokumen: Gambar teknis  │ lewat 5 hari   │ ← pita >8 hari
│  3 h │ SMPN 3 Wonosari       │ Laporan minggu 4        │ 2 hari lagi    │
│ ...                                                                   │
└───────────────────────────────────────────────────────────────────────┘
Klik baris →
┌ SDN 1 Playen · Gambar teknis · versi 2 ─────────────────── [Riwayat] ┐
│ ┌ Pratinjau PDF ───────────────┐ ┌ Periksa ──────────────────────┐   │
│ │                              │ │ Syarat (konfigurasi SD 2027)   │   │
│ │   (dokumen)                  │ │ ☐ Denah sesuai menu RAB         │   │
│ │                              │ │ ☐ Ditandatangani perencana      │   │
│ │ [−][+][putar][unduh]         │ │ Catatan versi 1: "Skala salah"  │   │
│ └──────────────────────────────┘ │ [Minta perbaikan] [Terima]      │   │
│                                  └─────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────────┘
```

### 10.3 S-06 Negosiasi RAB (desktop)

```
┌ RAB · Versi sekolah 2 vs Usulan fasilitator 1 ─────────────────────────┐
│ Komponen           │ Sekolah        │ Fasilitator     │ Catatan fasil   │
│ Konstruksi R. kelas│ Rp 310.000.000 │▌Rp 296.400.000  │ Harga besi…     │
│ Perabot            │ Rp  42.000.000 │  Rp 42.000.000  │                 │
│ Mobilisasi (3%)    │ dihitung BE    │  dihitung BE    │                 │
│ ...                                                                     │
│ Total              │ Rp 412.300.000 │  Rp 398.750.000 │ Pagu: 412.500.000│
├─────────────────────────────────────────────────────────────────────────┤
│ [Tanggapi]  [Setujui usulan fasilitator]                                │
└─────────────────────────────────────────────────────────────────────────┘
```

Galat: total > pagu penetapan → banner galat + baris total bergaris merah + teks "Melebihi pagu Rp 1.200.000".

### 10.4 T-01 Tanda tangan massal (desktop)

```
┌ Menunggu tanda tangan Anda (42) ── [PKS ▾] ── Terpilih: 40 ───────────────┐
│ ☑ │ No. PKS            │ Sekolah            │ Nilai          │ Masuk       │
│ ☑ │ 0412/PKS/SD/2027   │ SDN 2 Wonosari     │ Rp 398.750.000 │ 3 hari lalu │
│ ...                                                                        │
├────────────────────────────────────────────────────────────────────────────┤
│ 40 dokumen · total Rp 15.212.400.000      [Pratinjau & tanda tangan]       │
└────────────────────────────────────────────────────────────────────────────┘
→ Modal: ringkasan 40 dokumen, pernyataan, passphrase BSrE, [Tanda tangani 40 dokumen]
→ Hasil: "38 berhasil · 2 gagal" + tabel alasan + [Coba lagi yang gagal]
```

### 10.5 K-03 Monitor e-Meterai

Kartu ringkas: sisa kuota (dengan ambang peringatan), antre, proses, gagal-ulang, gagal-permanen, tinjau-manual. Tabel per dokumen dengan status cap + aksi "Proses ulang" (hanya `gagal-ulang` & `tinjau-manual`). Banner status integrasi bila layanan e-Meterai tidak merespons.

### 10.6 M-01 Corong pelaksanaan

Batang horizontal per tahap (persiapan → selesai) dengan jumlah dan persen, klik → daftar sekolah per wilayah. Filter tahun, jenjang, provinsi/kab-kota, PTN. Angka selalu berlabel; warna batang memakai satu hue biru bertingkat dari keluarga `brand-primary` (bukan pelangi). Detail grafik mengikuti skill dataviz saat dibangun.

## 11. Konten & microcopy

- **Sapaan:** "Anda". Kalimat aktif, pendek, tanpa jargon kode (`trx_mou` tidak pernah tampil).
- **Istilah:** ikuti PRD §5. Singkatan ditulis lengkap pada kemunculan pertama per halaman dengan `<abbr>` (mis. "Berita Acara (BA)").
- **Tombol:** kata kerja + objek: "Kirim RAB", "Tanda tangani PKS", "Minta perbaikan", "Catat SP2D".
- **Galat:** apa yang terjadi + apa yang bisa dilakukan. Contoh: "Foto tidak memiliki lokasi GPS. Aktifkan izin lokasi di browser, lalu ambil ulang foto."
- **Tanggal:** `12 Mei 2027`, jam `14.30 WIB`. Tanggal relatif ("3 hari lalu") hanya di antrean, dengan tanggal lengkap di tooltip.
- **Angka:** Rupiah §8.7; persen `47,5%` (koma desimal).
- **Dilarang:** copy promosi ("Wujudkan sekolah impian!"), lorem ipsum, nama dummy. Data contoh memakai nama sekolah dan orang yang wajar namun fiktif, ditandai "contoh" di prototipe.

## 12. Aksesibilitas

Target **WCAG 2.2 AA**. Yang paling berisiko di produk ini:

| Kriteria | Penerapan |
|---|---|
| 1.4.3 / 1.4.11 Kontras | Dihitung di §9.1. |
| 1.4.1 Penggunaan warna | Status selalu teks + ikon. |
| 2.4.7 / 2.4.11 Fokus terlihat & tidak tertutup | Cincin fokus 3 px + jarak putih 2 px (`focus/ring`); header lengket tidak menutupi elemen terfokus (`scroll-padding-top`). |
| 2.5.8 Ukuran target (min.) | ≥ 24×24 CSS px di desktop; ≥ 44×44 di ponsel (target internal). |
| 2.5.7 Gerakan menyeret | Tidak ada aksi yang hanya bisa dengan drag (urutan, unggah punya tombol). |
| 3.3.7 Isian berulang | Data biodata/rekening yang sudah diisi ditampilkan ulang, tidak diminta lagi. |
| 3.3.8 Autentikasi yang aksesibel | OTP boleh ditempel (paste) dan mendukung `autocomplete="one-time-code"`; tidak ada CAPTCHA teka-teki kognitif tanpa alternatif. |
| 4.1.3 Pesan status | Hasil simpan, unggah, dan tanda tangan diumumkan lewat `role="status"` / `aria-live`. |
| 2.2.1 Batas waktu | Sesi hampir habis → peringatan 2 menit sebelumnya dengan tombol "Perpanjang"; isian draf tersimpan otomatis. |

## 13. Responsif, lapangan, dan offline

| Breakpoint | Lebar | Fokus peran |
|---|---|---|
| Mobile | 360–767 | Sekolah, fasilitator di lapangan |
| Tablet | 768–1023 | Fasilitator, koordinator |
| Desktop | ≥ 1024 (desain di 1440) | Pusat, keuangan, pejabat, dinas |

- **Prioritas mobile:** S-01, S-04, S-07, S-08, S-09, F-01, F-02. Layar keuangan dan tanda tangan massal tidak dioptimalkan untuk mobile, tetapi tetap bisa dibaca.
- **Offline (≈ PRD §15):** laporan berkala dan foto disimpan di perangkat (IndexedDB) dengan penanda "Belum terkirim (3)"; kirim ulang otomatis saat online; pengguna bisa melihat dan menghapus antrean lokal. Tanda tangan dan aksi keuangan **tidak** bisa offline.
- **Unggahan besar:** foto dikompresi di klien (sisi panjang maks. ≈ 1920 px) sebelum unggah; unggah dapat dilanjutkan.

## 14. Rencana prototipe & uji pengguna

Prototipe klik di Figma (atau artifact Design) dengan data contoh konsisten: satu sekolah SD fiktif, satu fasilitator, satu PPK.

| # | Tugas uji | Peran | AC/PRD | Metrik |
|---|---|---|---|---|
| 1 | "Fasilitator meminta Anda memperbaiki RAB. Tanggapi lalu setujui usulannya." | Kepala sekolah | C2–C3 | Berhasil/gagal, waktu, salah klik, SEQ 1–7 |
| 2 | "Isi laporan minggu ini dengan dua foto dari ruang kelas yang sedang dibangun." (uji di ponsel, satu kali dengan mode pesawat) | Kepala sekolah | D3, §15 | Berhasil, jumlah foto ditolak, pemahaman status offline |
| 3 | "Selesaikan pemeriksaan dokumen yang paling lama menunggu." | Fasilitator | B3, §13 | Waktu per item, akurasi keputusan |
| 4 | "Tanda tangani semua PKS yang masuk minggu ini." | PPK | C7, §11 | Berhasil, pemahaman hasil sebagian gagal |
| 5 | "Laporan kemajuan tidak bisa dikirim. Cari tahu penyebabnya." | Kepala sekolah | F, §8.4 | Berhasil menemukan alasan tanpa bantuan |

- Peserta: 5 per peran per putaran (kepala sekolah dari minimal dua jenjang, misalnya SD dan PAUD; fasilitator dari dua PTN; satu PPK atau staf yang mewakili).
- Etika: consent tertulis, izin rekam layar, anonimisasi, patuh UU PDP No. 27/2022.
- Temuan dicatat: masalah, keparahan (Kritis/Mayor/Minor/Kosmetik), layar (ID §7), usulan. Iterasi sebelum R1 dibuka ke sekolah nyata [PRD §18].

## 15. Handoff ke revit-fe-react

- Urutan muat gaya di titik masuk aplikasi: berkas tema Alaska dari `@aurodesignsystem/design-tokens` → `alaska.global.min.css` dari `@aurodesignsystem/webcorestylesheets` → `src/styles/revit-theme.css` (pengganti nilai `--ds-*`, mis. keluarga huruf) → `src/styles/tokens.css` (token semantik Revit yang menunjuk ke `--ds-*`, ditambah spasi, radius, gerak). `<html>` diberi `data-aag-theme="aag-theme-as"`.
- Token semantik Revit juga diekspor ke `tokens.json` untuk Figma Variables. Nama token di kode sama dengan dokumen ini.
- Komponen Auro adalah web component. Tim FE memeriksa cara pemakaiannya di versi React yang dipakai `revit-fe-react` (properti non-string, event kustom, slot) sebelum sprint pertama (≈).
- Halaman mock yang ada (`Pelaksanaan.tsx`, `Pelaporan.tsx`, `DokumenPerencanaan.tsx`) diganti dengan layar S-01, S-08/S-09, S-04 sesuai §7.
- Komponen baru diletakkan di satu folder komponen bersama; setiap komponen punya contoh semua state (Storybook atau halaman katalog internal, ≈).
- Kode kunci (§8.4) dan status (§8.6) adalah enum yang dikirim BE; FE hanya memetakan ke teks & ikon.
- Figma: halaman Cover → Research → Flows → Wireframes → UI → Prototype → Components → Archive; frame `Modul / Layar / State` (mis. `Laporan / S-09 Isi progres / Offline tersimpan`).
- Tandai layar siap dengan "Ready for dev" dan sertakan anotasi validasi, batas karakter, sumber data (endpoint), dan aturan responsif.

## 16. Pertanyaan terbuka desain

1. Kode warna resmi dan aturan logo dari Kepmendikdasmen 225/M/2025: siapa yang menyediakan berkas pedomannya? (A2)
2. Apakah `revit-fe-react` sudah memakai pustaka UI (mis. Ant Design, MUI, shadcn/Tailwind)? Bila ya, apakah pindah ke Auro atau token Auro dipetakan ke pustaka itu? (A5)
3. Tanda tangan kepala sekolah: OTP + gambar atau BSrE? Mengubah S-07. [PRD §20 butir 5]
4. Radius GPS yang dianggap "di lokasi sekolah" dan apakah foto di luar radius ditolak atau hanya ditandai.
5. Apakah dinas/BPMP perlu ekspor (Excel/PDF) dari dashboard monitoring?
6. Kepala lembaga PAUD/Kesetaraan: apakah label "sekolah" perlu diganti "lembaga" secara dinamis per jenjang? Usulan: ya, dari konfigurasi jenjang. [PRD §19.2]
7. **Warna tema Alaska adalah warna merek Alaska Airlines.** Paketnya berlisensi Apache-2.0 sehingga boleh dipakai, tetapi apakah aplikasi kementerian boleh tampil dengan palet ini, atau wajib memakai warna Kepmen 225/M/2025? Bila wajib, nilai diganti di `revit-theme.css` dan kontras §9.1 dihitung ulang. (A2)
8. Mode gelap: tetap ditunda, atau Revit menyusun tema gelap sendiri di atas token `-inverse`? (§9.1)
9. Judul berbobot 300 (bawaan Auro): cukup terbaca di ponsel lapangan? (§9.2)

## 17. Checklist pemeriksaan akhir

| Item | Status |
|---|---|
| Setiap fase B–F di PRD punya flow, layar, dan state (§6, §7) | ✔ |
| Semua langkah PRD §8.2 terpetakan ke minimal satu layar (kolom PRD di §7) | ✔ |
| Tidak ada nilai warna/ukuran di luar token (§9) | ✔ untuk dokumen ini; diperiksa ulang saat mockup |
| Nilai token Auro dicocokkan dengan berkas tema Alaska (7 Des 2026), bukan dari ingatan | ✔ |
| Kontrak komponen Auro (atribut, slot, event) dibaca di dokumentasinya | Baru `auro-input`; sisanya sebelum mockup |
| Mode terang dan gelap | Terang saja; gelap ditunda dengan alasan (§9.1) |
| Kontras dihitung, bukan dikira (§9.1); pasangan yang gagal punya aturan pakai | ✔ |
| Target sentuh & fokus keyboard ditetapkan (§9.3, §12) | ✔ |
| Pola anti AI-slop: tanpa gradien, tanpa indigo/violet, tanpa glassmorphism, tanpa emoji ikon, tanpa copy generik; font dan radius beralasan | ✔ |
| Tanpa lorem ipsum; data contoh fiktif dan ditandai | ✔ |
| Referensi & versi diverifikasi dengan tanggal (§3); referensi produk ditandai perlu verifikasi | ✔ sebagian |
| Konsistensi status lintas peran (§8.1, §8.6) | ✔ |
| Mockup high-fi dan prototipe | Belum: langkah berikutnya |
