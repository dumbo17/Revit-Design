# Mockup Revit

Mockup semua fitur dalam satu kanvas: satu baris per fitur, satu bingkai per layar.

- Kanvas: <https://claude.ai/artifact/A8GLrzYntaGkqp24XwitNN> (pribadi sampai dibagikan)
- Galeri lokal: `build/mockup.html`, dibuat oleh skrip di bawah

## Membangun

```bash
python3 scripts/mockup.py
```

Skrip membaca `mockup/src/` lalu menulis:

| Keluaran | Isi |
|---|---|
| `mockup/project/` | Berkas kanvas: `canvas.json` (tata letak) dan satu `.dc.html` per layar. Jangan disunting tangan; akan ditimpa. |
| `build/mockup.html` | Galeri lokal untuk dibuka di browser. Tidak ikut di-commit. |

Kanvas di claude.ai tidak ikut berubah sendiri. Sesudah membangun, minta Claude Code "unggah mockup ke kanvas"; ia mengirim isi `mockup/project/` ke kanvas yang sama.

## Menambah fitur

1. Buat folder `mockup/src/fitur-NN-nama/`. Pakai nama yang sama dengan berkas desainnya (`design/fitur-NN-nama.md`); judul baris di kanvas diambil dari baris pertama berkas itu.
2. Isi satu berkas `.html` per layar (lihat format di bawah).
3. Jalankan skrip. Fitur baru menjadi baris baru di bawah fitur terakhir, dan muncul di bingkai "Peta mockup".

Urutan baris mengikuti nama folder; urutan layar mengikuti nama berkas. Nama berkas harus unik lintas fitur.

## Format satu layar

Baris pertama adalah keterangan layar, sisanya markup isi layar.

```html
<!--mockup {"judul": "USL-03 Detail Pembangunan · isi", "w": 1440, "h": 1300, "kerangka": "aplikasi", "judul_halaman": "Kelengkapan Dokumen", "aktif": "dokumen"} -->
<section class="panel col g5">
  <h2 class="h2">Jenis Pembangunan</h2>
  <a class="btn btn-p" href="@USL-02a-kelengkapan-dokumen"><i-kon n="panah-kiri" s="16"></i-kon>Kembali</a>
</section>
```

| Kunci | Wajib | Arti |
|---|---|---|
| `judul` | ya | Nama bingkai di kanvas: kode layar, nama, lalu state |
| `w`, `h` | ya | Ukuran bingkai dalam px. Halaman desktop 1440; ponsel 390 × 844 |
| `jenis` | tidak | `"tetap"` untuk bingkai berukuran pasti (ponsel). Tanpa kunci ini layar dianggap halaman yang lebarnya mengikuti jendela |
| `kerangka` | tidak | Bungkus dari `src/_kerangka/`: `aplikasi` (sidebar dan bilah atas peran sekolah), `dinas` (sidebar bertingkat peran dinas), atau `masuk` (kepala dan kaki halaman masuk) |
| kunci lain | tidak | Mengisi `[[kunci]]` di kerangka, mis. `judul_halaman`; `aktif` menandai butir menu yang aktif |

Tiga singkatan yang diurai skrip:

- `<i-kon n="nama" s="20"></i-kon>` menjadi ikon dari `src/_ikon.json`.
- `href="@NAMA-BERKAS"` menjadi tautan ke layar lain, sehingga alur bisa diklik saat kanvas diputar.
- `[[kunci]]` diganti nilai dari baris keterangan.

## Mengukur tinggi layar

Nilai `h` sebaiknya diukur, bukan dikira. Buka `build/mockup/<nama>.html` di browser selebar 1440 px dan lihat batas bawah isi; bingkai yang terlalu pendek memotong isi di kanvas. Tinggi layar fitur 03 diukur begini; tinggi layar fitur 01 dan 02 masih perkiraan dan lebih tinggi 80–180 px dari isinya.

## Gaya

Semua layar memakai `src/_gaya.css`. Nilainya mengikuti `design/00-fondasi.md` §9 dan ditulis sebagai variabel (`--action-primary`, `--border-subtle`, …). Ubah warna atau ukuran di berkas itu, bukan per layar.

Yang masih pengganti sementara: logo (kotak "LOGO"), foto, dan ikon. Ikon digambar sendiri sebagai pengganti `auro-icon`; tombol, isian, dan dialog digambar dengan token fondasi, belum memakai komponen Auro yang asli.
