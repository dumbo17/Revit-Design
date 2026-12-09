# Revit-Design

Dokumen desain UX/UI **Revit** (Revitalisasi Satuan Pendidikan, Kemendikdasmen). Diturunkan dari `PRD-revit-ID.md` v0.3.

## Isi

| File | Isi | Status |
|---|---|---|
| [`design/00-fondasi.md`](design/00-fondasi.md) | Asumsi, design brief, referensi, prinsip, arsitektur informasi, alur besar, pola UX, design system berbasis Auro tema Alaska (warna, tipografi, spasi, komponen), aksesibilitas | Draf v0.2 |
| [`design/fitur-01-login.md`](design/fitur-01-login.md) | Masuk, SSO Dapodik kepala sekolah, registrasi dinas, lupa password | Draf v0.2 |
| [`design/fitur-02-pengusulan.md`](design/fitur-02-pengusulan.md) | Pengusulan oleh sekolah: tampilan baru untuk halaman peran `sekolahpilih` di `revit-fe-react` (Beranda, Kelengkapan Dokumen, Detail Pembangunan, Detail Rehab), tanpa mengubah tata letak dan alur; ditambah halaman penolakan saat login | Draf v0.4 |
| [`design/fitur-03-pemantauan-pemda.md`](design/fitur-03-pemantauan-pemda.md) | Pemantauan berkas oleh pemda: tampilan baru untuk Beranda, Monitoring Berkas, dan halaman detail (hanya baca) peran `dinas` di `revit-fe-react`. Dinas tidak mengusulkan, tidak memeringkat, dan tidak memverifikasi (keputusan K4–K10) | Draf v0.4 |
| [`design/fitur-04-pengusulan-direktorat.md`](design/fitur-04-pengusulan-direktorat.md) | Verifikasi dan rekap oleh direktorat pada tahap pengusulan: Beranda, Verifikasi (Setujui, Tolak, catatan, revisi bertenggat; lewat tenggat otomatis Ditolak), tiga halaman Monitoring, halaman Rekap Data baru, dan ekspor PDF/Excel untuk peran `admin` di `revit-fe-react` (keputusan K11–K14) | Draf v0.1 |
| [`design/referensi/auro-alaska.md`](design/referensi/auro-alaska.md) | Rujukan Auro Design System tema Alaska: token, aturan tema, tipografi, contoh kode. Bahan sumber untuk §9 fondasi, tidak ikut digabung oleh `gabung.sh` | Rujukan |

Rencana file fitur berikutnya (mengikuti fase PRD):

| No. | Fitur | PRD |
|---|---|---|
| 05 | Persiapan & tolak bantuan | B1–B3 |
| 06 | RAB & Berita Acara kesepakatan | C1–C4 |
| 07 | PKS, SK & tanda tangan | C5–C7 |
| 08 | Penyaluran & e-Meterai | D1, D5 |
| 09 | Laporan berkala & laporan kemajuan | D2–D4 |
| 10 | LPJ, LHR, BAST & sisa dana | E1–E4 |
| 11 | Adendum | F |
| 12 | Monitoring & dashboard (fase sesudah pengusulan) | §13 |
| 13 | Admin: penugasan, konfigurasi jenjang | B0b, §4 |

Nomor 02 sampai 04 semula direncanakan untuk fase berikutnya. Pengusulan oleh sekolah, pemantauannya oleh pemda, dan verifikasinya oleh direktorat (fase A) terjadi lebih dulu, jadi rencana di atas bergeser tiga nomor.

## Aturan

1. **Fondasi adalah sumber utama.** Token, komponen, dan pola ditetapkan di `00-fondasi.md`. File fitur menulis ulang nilai yang dipakainya supaya bisa dibaca sendiri, tetapi bila berbeda, fondasi yang berlaku.
2. **Dasar design system adalah Auro tema Alaska** (`aag-theme-as`). File fitur memakai token semantik Revit (`action/primary`, `text/secondary`, …) yang menunjuk ke token `--ds-*` Auro, dan menyebut komponen Auro yang dipakai. Aturannya di fondasi §9.0.
3. **Token atau komponen baru** di file fitur ditandai *usulan*, lalu dipindah ke fondasi setelah disepakati.
4. **ID layar unik** dengan prefiks per fitur, mis. `AUTH-01`, `RAB-03`. Nama frame Figma: `Modul / ID Layar / State`.
5. **Tanda:** `(≈)` asumsi desain yang perlu konfirmasi; `[PRD §x]` rujukan ke PRD.

## Template file fitur

```
# Fitur NN: Nama
Status · Fondasi · Rujukan PRD
1. Ruang lingkup & peran
2. Referensi & versi (khusus fitur)
3. Keputusan desain
4. User flow (Mermaid, termasuk jalur gagal)
5. Daftar layar (ID, state, PRD)
6. Wireframe
7. Aturan & teks khusus fitur
8. Design system yang dipakai (warna + kontras, tipografi, spasi, radius, state per elemen, ikon, gerak)
9. Pertanyaan terbuka
10. Tugas uji pengguna
11. Checklist
```

## Menggabungkan menjadi satu `design.md`

```bash
./scripts/gabung.sh            # hasil: build/design.md
```

Skrip menyambung `00-fondasi.md` lalu semua `fitur-*.md` sesuai urutan nomor, dan menurunkan tingkat judul file fitur satu level. Fitur baru ikut dengan sendirinya selama namanya `design/fitur-NN-nama.md` (nomor dua digit).

`build/` tidak di-commit, jadi setiap clone membangunnya sendiri. Supaya selalu mutakhir, aktifkan hook git di [`.githooks/`](.githooks/) sekali per clone:

```bash
git config core.hooksPath .githooks
```

Setelah itu `build/design.md` dibangun ulang setiap kali commit, merge/pull, checkout, dan rebase. Hook tidak pernah menggagalkan perintah git; bila penggabungan gagal, ia hanya mencetak peringatan.

## Mockup

Mockup semua fitur ada di satu kanvas, satu baris per fitur. Sumbernya di [`mockup/src/`](mockup/src/); menambah fitur cukup menambah folder `fitur-NN-nama/` lalu menjalankan skrip.

```bash
python3 scripts/mockup.py      # hasil: mockup/project/ dan build/mockup.html
```

Cara menulis layar dan mengunggah ke kanvas ada di [`mockup/README.md`](mockup/README.md).

## Catatan perubahan

Lihat [`docs/changes/`](docs/changes/README.md).
