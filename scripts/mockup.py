#!/usr/bin/env python3
"""Membangun mockup Revit dari mockup/src.

Setiap folder mockup/src/fitur-NN-nama/ menjadi satu baris di kanvas, dan
setiap berkas .html di dalamnya menjadi satu layar. Menambah fitur berarti
menambah folder; skrip ini menyusun sisanya. Lihat mockup/README.md.

Keluaran:
  mockup/project/   berkas kanvas (canvas.json + satu .dc.html per layar)
  build/mockup.html galeri lokal yang bisa dibuka langsung di browser
"""
import datetime
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "mockup" / "src"
OUT = ROOT / "mockup" / "project"
LOKAL = ROOT / "build" / "mockup"

JARAK_X, JARAK_Y, RUANG_JUDUL = 80, 120, 300
FONT = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
        'family=IBM+Plex+Mono:wght@500&family=Plus+Jakarta+Sans:wght@200..800&display=swap">')

DC = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{judul}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{font}
<style>
{css}
</style>
</helmet>
{isi}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""

HALAMAN = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{judul}</title>
{font}
<style>
{css}
</style>
</head>
<body>
{isi}
</body>
</html>
"""


def gagal(pesan):
    sys.exit("mockup.py: " + pesan)


def baca_meta(berkas):
    teks = berkas.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--mockup\s+(\{.*?\})\s*-->\s*", teks, re.S)
    if not m:
        gagal(f"{berkas.relative_to(ROOT)} tidak diawali <!--mockup {{...}} -->")
    try:
        meta = json.loads(m.group(1))
    except json.JSONDecodeError as e:
        gagal(f"{berkas.relative_to(ROOT)}: meta bukan JSON yang sah ({e})")
    for kunci in ("judul", "w", "h"):
        if kunci not in meta:
            gagal(f"{berkas.relative_to(ROOT)}: meta tidak punya \"{kunci}\"")
    return meta, teks[m.end():]


def judul_fitur(folder):
    """Judul baris: baris pertama design/<folder>.md bila ada."""
    md = ROOT / "design" / f"{folder}.md"
    if md.exists():
        baris = md.read_text(encoding="utf-8").splitlines()[0]
        if baris.startswith("# "):
            return baris[2:].strip()
    return folder.replace("-", " ").capitalize()


def kumpulkan():
    fitur = []
    for folder in sorted(p for p in SRC.glob("fitur-*") if p.is_dir()):
        layar = []
        for berkas in sorted(folder.glob("*.html")):
            if berkas.name.startswith("_"):
                continue
            meta, isi = baca_meta(berkas)
            layar.append({"stem": berkas.stem, "nama": f"{folder.name}__{berkas.stem}",
                          "meta": meta, "isi": isi})
        if layar:
            fitur.append({"folder": folder.name, "judul": judul_fitur(folder.name), "layar": layar})
    if not fitur:
        gagal("tidak ada layar di mockup/src/fitur-*/")
    return fitur


def susun(layar, ikon, alamat, akhiran):
    """Fragmen -> markup akar satu layar."""
    meta, isi = layar["meta"], layar["isi"]
    if meta.get("kerangka"):
        kerangka = SRC / "_kerangka" / f"{meta['kerangka']}.html"
        if not kerangka.exists():
            gagal(f"kerangka \"{meta['kerangka']}\" tidak ada di mockup/src/_kerangka/")
        isi = kerangka.read_text(encoding="utf-8").replace("[[isi]]", isi)
    isi = re.sub(r"\[\[aktif:([\w-]+)\]\]",
                 lambda m: ' aria-current="page"' if meta.get("aktif") == m.group(1) else "", isi)

    def nilai(m):
        if m.group(1) not in meta:
            gagal(f"{layar['nama']}: [[{m.group(1)}]] tidak ada di meta")
        return html.escape(str(meta[m.group(1)]))
    isi = re.sub(r"\[\[(\w+)\]\]", nilai, isi)

    def gambar_ikon(m):
        if m.group(1) not in ikon:
            gagal(f"{layar['nama']}: ikon \"{m.group(1)}\" tidak ada di _ikon.json")
        s = m.group(2) or "20"
        return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                f'{ikon[m.group(1)]}</svg>')
    isi = re.sub(r'<i-kon n="([\w-]+)"(?: s="(\d+)")?></i-kon>', gambar_ikon, isi)

    def tautan(m):
        if m.group(1) not in alamat:
            gagal(f"{layar['nama']}: tautan @{m.group(1)} tidak menunjuk layar mana pun")
        return f'href="{alamat[m.group(1)]}{akhiran}"'
    isi = re.sub(r'href="@([\w.-]+)"', tautan, isi)

    if "{{" in isi:
        gagal(f"{layar['nama']}: \"{{{{\" tidak boleh dipakai di fragmen")
    if meta.get("jenis") == "tetap":
        return f'<div class="rv" style="width: {meta["w"]}px; height: {meta["h"]}px; overflow: hidden">\n{isi}</div>'
    return f'<div class="rv">\n{isi}</div>'


def peta(fitur):
    """Artboard pertama: daftar semua layar per fitur."""
    bagian = []
    for f in fitur:
        butir = "".join(
            f'<li class="row between g4 wrap" style="min-height: 44px; border-bottom: 1px solid var(--border-subtle)">'
            f'<a href="@{l["stem"]}">{html.escape(l["meta"]["judul"])}</a>'
            f'<span class="mono mut">{l["meta"]["w"]} × {l["meta"]["h"]}</span></li>'
            for l in f["layar"])
        bagian.append(f'<section class="col g2"><h2 class="h3">{html.escape(f["judul"])}</h2>'
                      f'<ul class="col" style="list-style: none; padding: 0">{butir}</ul></section>')
    jumlah = sum(len(f["layar"]) for f in fitur)
    isi = ('<div class="col g6" style="padding: 48px">'
           '<div class="col g2"><h1 class="h1">Mockup Revit</h1>'
           f'<p class="mut">{len(fitur)} fitur, {jumlah} layar. Data sekolah dan nama orang adalah contoh fiktif. '
           'Logo, foto, dan ikon masih pengganti sementara.</p></div>'
           + "".join(bagian) + "</div>")
    tinggi = 96 + 110 + sum(32 + 32 + 45 * len(f["layar"]) for f in fitur) + 32 * (len(fitur) - 1)
    return {"stem": "Main", "nama": "Main", "isi": isi,
            "meta": {"judul": "Peta mockup", "w": 880, "h": tinggi, "jenis": "tetap"}}


def tata_letak(utama, fitur, lama):
    boards, order, notes = {}, [], {}

    def pasang(l, x, y):
        kunci = f"{l['nama']}.dc.html"
        b = {"x": x, "y": y, "w": l["meta"]["w"], "h": l["meta"]["h"], "title": l["meta"]["judul"]}
        if l["meta"].get("jenis") != "tetap":
            b["expand"] = "fill"
        boards[kunci] = b
        order.append(kunci)

    pasang(utama, 0, 0)
    y = utama["meta"]["h"] + JARAK_Y + RUANG_JUDUL
    for f in fitur:
        x = 0
        for l in f["layar"]:
            pasang(l, x, y)
            x += l["meta"]["w"] + JARAK_X
        notes[f"judul-{f['folder']}"[:40]] = {"x": 0, "y": y - RUANG_JUDUL, "text": f["judul"],
                                              "kind": "title1", "maxW": x - JARAK_X}
        y += max(l["meta"]["h"] for l in f["layar"]) + JARAK_Y + RUANG_JUDUL

    indeks = dict(lama)
    indeks.setdefault("v", 3)
    indeks.setdefault("createdOnFiles", {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc)
                                         .strftime("%Y-%m-%dT%H:%M:%SZ")})
    indeks.setdefault("title", "Mockup Revit")
    indeks.setdefault("launch", {"view": "canvas"})
    indeks.setdefault("pages", [])
    indeks.setdefault("designSystems", [])
    indeks["boards"], indeks["order"] = boards, order
    catatan_lain = {k: v for k, v in lama.get("notes", {}).items() if not k.startswith("judul-")}
    indeks["notes"] = {**catatan_lain, **notes}
    return indeks


def galeri(utama, fitur):
    bagian = []
    for f in fitur:
        kartu = []
        for l in f["layar"]:
            w, h = l["meta"]["w"], l["meta"]["h"]
            s = min(1, 520 / w)
            kartu.append(
                f'<figure><figcaption><a href="mockup/{l["nama"]}.html">{html.escape(l["meta"]["judul"])}</a>'
                f' <span>{w} × {h}</span></figcaption>'
                f'<div class="bingkai" style="width:{round(w * s)}px;height:{round(h * s)}px">'
                f'<iframe src="mockup/{l["nama"]}.html" title="{html.escape(l["meta"]["judul"])}" loading="lazy" '
                f'style="width:{w}px;height:{h}px;transform:scale({s:.4f})"></iframe></div></figure>')
        bagian.append(f'<section><h2>{html.escape(f["judul"])}</h2><div class="baris">{"".join(kartu)}</div></section>')
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mockup Revit</title>
{FONT}
<style>
body{{margin:0;padding:32px;font:450 16px/26px 'Plus Jakarta Sans',system-ui,sans-serif;color:#2a2a2a;background:#f2f2f2}}
h1{{margin:0 0 4px;font-size:24px;line-height:31px;font-weight:300}}
h2{{margin:48px 0 16px;font-size:20px;line-height:26px;font-weight:300}}
p{{margin:0;color:#676767}}
a{{color:#01426a}}
.baris{{display:flex;flex-wrap:wrap;gap:32px;align-items:flex-start}}
figure{{margin:0}}
figcaption{{margin-bottom:8px;font-size:14px;line-height:20px}}
figcaption span{{color:#676767}}
.bingkai{{overflow:hidden;border:1px solid #dddddd;background:#ffffff}}
iframe{{border:0;transform-origin:0 0}}
</style>
</head>
<body>
<h1>Mockup Revit</h1>
<p>Dibangun dari mockup/src oleh scripts/mockup.py. Klik judul layar untuk membukanya dalam ukuran penuh.</p>
{"".join(bagian)}
</body>
</html>
"""


def main():
    css = (SRC / "_gaya.css").read_text(encoding="utf-8").strip()
    ikon = json.loads((SRC / "_ikon.json").read_text(encoding="utf-8"))
    fitur = kumpulkan()
    utama = peta(fitur)
    semua = [utama] + [l for f in fitur for l in f["layar"]]

    alamat = {}
    for l in semua:
        if l["stem"] in alamat:
            gagal(f"nama layar \"{l['stem']}\" dipakai dua kali; nama berkas harus unik lintas fitur")
        alamat[l["stem"]] = l["nama"]

    OUT.mkdir(parents=True, exist_ok=True)
    LOKAL.mkdir(parents=True, exist_ok=True)
    for l in semua:
        judul = html.escape(l["meta"]["judul"])
        (OUT / f"{l['nama']}.dc.html").write_text(
            DC.format(judul=judul, font=FONT, css=css, isi=susun(l, ikon, alamat, ".dc.html"),
                      w=l["meta"]["w"], h=l["meta"]["h"]), encoding="utf-8")
        (LOKAL / f"{l['nama']}.html").write_text(
            HALAMAN.format(judul=judul, font=FONT, css=css, isi=susun(l, ikon, alamat, ".html")),
            encoding="utf-8")

    dibuat = {f"{l['nama']}.dc.html" for l in semua}
    usang = sorted(p.name for p in OUT.glob("*.dc.html") if p.name not in dibuat)
    for nama in usang:
        (OUT / nama).unlink()
        (LOKAL / nama.replace(".dc.html", ".html")).unlink(missing_ok=True)

    berkas_indeks = OUT / "canvas.json"
    lama = json.loads(berkas_indeks.read_text(encoding="utf-8")) if berkas_indeks.exists() else {}
    berkas_indeks.write_text(json.dumps(tata_letak(utama, fitur, lama), ensure_ascii=False, indent=1) + "\n",
                             encoding="utf-8")
    (ROOT / "build" / "mockup.html").write_text(galeri(utama, fitur), encoding="utf-8")

    print(f"{len(fitur)} fitur, {len(semua) - 1} layar")
    for f in fitur:
        print(f"  {f['folder']}: {len(f['layar'])} layar")
    if usang:
        print("Dihapus dari mockup/project (hapus juga dari kanvas): " + ", ".join(usang))
    print(f"Kanvas : {OUT.relative_to(ROOT)}/")
    print("Lokal  : build/mockup.html")


if __name__ == "__main__":
    main()
