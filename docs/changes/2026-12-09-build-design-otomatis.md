# `build/design.md` dibangun ulang otomatis

**Tanggal:** 2026-12-09 · **Cabang:** `chore/build-design-otomatis` (dari `main`)

## Masalah

`build/design.md` terakhir dibangun 7 Des dan baru memuat fitur 01. Fitur 02–04 sudah ada di `design/`, tetapi tidak masuk karena `scripts/gabung.sh` harus dijalankan manual.

## Yang diubah

| Berkas | Perubahan |
|---|---|
| `.githooks/_gabung` | Menjalankan `scripts/gabung.sh`. Selalu keluar dengan kode 0, jadi tidak pernah menggagalkan perintah git |
| `.githooks/post-commit`, `post-merge`, `post-checkout`, `post-rewrite` | Memanggil `_gabung` setelah commit, merge/pull, checkout, dan rebase/amend |
| `scripts/gabung.sh` | Daftar fitur diambil dengan glob bash, bukan `ls`, dan dicetak setelah selesai supaya mudah dicek |
| `README.md` | Cara mengaktifkan hook: `git config core.hooksPath .githooks` |

## Pemeriksaan

- Setelah dibangun ulang, `build/design.md` memuat fitur 01, 02, 03, dan 04.
- Commit uji memicu hook, dan `build/design.md` diperbarui.
- Berkas tiruan `design/fitur-05-uji.md` langsung ikut dengan judul `## Fitur 05`. Setelah berkasnya dihapus, hasilnya kembali ke empat fitur.

## Catatan

- `core.hooksPath` adalah setelan lokal, jadi perlu diaktifkan sekali di setiap clone. Di clone ini sudah aktif.
- `build/` tetap diabaikan git. Yang dibagikan adalah sumbernya (`design/`) dan cara membangunnya.
- `design/referensi/` tetap tidak ikut digabung.
