# Fitur 04: verifikasi dan rekap oleh direktorat (tahap pengusulan)

**Tanggal:** 2026-12-08 · **Cabang:** `docs/fitur-04-pengusulan-direktorat` (dari `docs/fitur-03-istilah-dan-ambang`)

## Permintaan pemilik produk

| # | Permintaan |
|---|---|
| K11 | Dashboard direktorat ditambah rekap yang diperlukan. |
| K12 | Verifikasi dan validasi hasil unggah sekolah: terima, tolak, catatan, beri waktu revisi. |
| K13 | Rekap penting yang menggambarkan kondisi data dengan rinci dan lengkap. |
| K14 | Ekspor rekap ke PDF dan Excel dengan berkas yang rapi. |

Dasarnya halaman peran `admin` di `revit-fe-react` commit `96cf4a7`.

## Yang ditambahkan

| Berkas | Isi |
|---|---|
| `design/fitur-04-pengusulan-direktorat.md` | Dokumen desain v0.1: 13 layar `DIR-01` sampai `DIR-10` |
| `mockup/src/fitur-04-pengusulan-direktorat/` | 16 layar: Beranda; Verifikasi (isi, belum pilih wilayah); Verifikasi sekolah + tiga dialog; tiga Monitoring; tiga tab Rekap; dialog Export; contoh berkas PDF dan Excel |
| `mockup/src/_kerangka/direktorat.html` | Kerangka halaman peran admin direktorat |
| `mockup/src/_gaya.css` | Blok "Fitur 04": tabel pohon, batang bertumpuk, kotak menu, isian panjang, baris lipat, contoh kertas dan lembar kerja |
| `mockup/src/_ikon.json` | Ikon grafik, kalender, tambah, catatan, saring, tabel |

`README.md`: baris fitur 04; rencana fitur berikutnya bergeser satu nomor (05–13).

## Temuan di kode yang memengaruhi desain

1. **Semua tindakan K12 sudah ada** di `VerifikasiSekolah.tsx`: Layak, Tidak Layak dengan alasan wajib, Revisi dengan catatan dan Deadline (paling lama 7 hari, per 30 menit), riwayat revisi, ubah keputusan, simpan hasil. Desain memperjelas, tidak menambah perilaku.
2. Beranda direktorat sekarang tidak punya angka unggah berkas atau verifikasi; isinya pengusulan dan pemeringkatan.
3. Ekspor yang ada hanya Excel polos (satu lembar, tanpa judul, lebar kolom, atau total). `jspdf` dan `jspdf-autotable` terpasang tetapi belum dipakai di halaman ini.
4. Ekspor Monitoring Berkas mengikuti baris yang sedang terbuka di layar, bukan seluruh data.
5. Dialog "Tambah Catatan" tidak menyimpan ke server.
6. Tombol "Memproses..." memakai emoji jam pasir.
7. Hasil Cari Sekolah di beranda `admin` menuju rute `/teknis/...`.

## Keputusan desain yang perlu diketahui

- Sisa pemeringkatan (kartu beranda, menu Monitoring › Pemeringkatan, kolom Urutan Prioritas) **tidak digambar**, sebagai akibat K1 dan K4. Ini tafsir, dicatat sebagai pertanyaan terbuka nomor 1.
- Nama tombol tidak diganti: "Layak", "Tidak Layak", "Revisi", "Deadline" (K8).
- Diagram lingkaran dan diagram batang di beranda diganti batang bertumpuk dan tabel berbatang; isi dan judulnya tetap.
- Halaman baru "Rekap Data" berisi enam rekap; tiga digambar (Belum Unggah, Per Menu Bantuan, Revisi & Tenggat).

## Yang perlu dari tim BE dan FE

Angka "belum unggah sama sekali" terpisah dari "belum lengkap"; jumlah menu dalam revisi dan lewat tenggat; daftar revisi lintas sekolah; rekap per jenis menu; tanggal berkas menjadi lengkap (untuk antrean). Rinciannya di dokumen desain §6.2 dan §6.6. Tempat ekspor dibuat (browser atau server) belum diputuskan.

## Pemeriksaan

- `python3 scripts/mockup.py`: 4 fitur, 41 layar.
- Tinggi 16 bingkai baru diukur di Chrome tanpa kepala.
- Tangkapan layar yang dilihat: DIR-01, DIR-02, DIR-03, DIR-03c, DIR-05, DIR-06, DIR-07, DIR-07b, DIR-08, DIR-09, DIR-10. Yang tidak dilihat: DIR-02b, DIR-03b, DIR-03d, DIR-04, DIR-07c. Sesudah perbaikan kecil terakhir (koma desimal PDF, judul lembar Excel, tombol tenggat terpilih, ikon urut) tangkapan layar tidak diambil ulang.
- Kontras pasangan baru dihitung (dokumen desain §8.1).
- Belum digambar: state memuat dan gagal, tab rekap 4–6, layar ponsel.
- `revit-be` tidak dibaca; aplikasi tidak dijalankan.
