# Aset Aurelorn

Semua jalur di bawah dihitung dari akar repo. Tema memakai [palet](../colors.toml) dan [wallpaper](../backgrounds/) langsung dari lokasi standar Omarchy.

## Gerbang Tinggi

| Penggunaan | Berkas |
| --- | --- |
| Plugin layar kunci | [Simbol Antique Gold](brand/aurelorn-symbol-gold.svg) |
| README | [Logo untuk latar gelap](brand/aurelorn-horizontal-primary.svg) dan [logo untuk latar terang](brand/aurelorn-horizontal-forest.svg) |
| Ikon | [Simbol 16–32 px](brand/aurelorn-symbol-small-gold.svg) dan [ikon aplikasi](brand/aurelorn-app.svg) |
| Profil dan media sosial | [Avatar 1024 px](brand/aurelorn-avatar-1024.png) dan [sampul 1280 × 640](brand/aurelorn-preview.png) |

Sampul sosial digunakan untuk tautan berbagi. Pratinjau pemilih tema sebaiknya memperlihatkan desktop yang sebenarnya.

## Kursor

[Lembar 28 bentuk](cursors/Aurelorn-Cursors.svg) membantu membandingkan siluet. [Pembuat kursor](../extras/identity/cursors/build.py) membaca 84 PNG transparan di [24](cursors/24/), [32](cursors/32/), dan [48](cursors/48/). Nama PNG mengikuti nama utama di `SHAPES`. Setiap pasangan `[x, y]` dalam [hotspots.json](cursors/hotspots.json) menunjukkan piksel klik dari sudut kiri atas untuk satu ukuran.

Untuk memeriksa XCursor, Hyprcursor, alias, titik klik, dan waktu putar jam pasir, jalankan `python3 -B extras/identity/test_identity.py -v` dengan Pillow terpasang. Lihat [Desktop Identity](../extras/identity/README.md) untuk pemasangan.

## Wallpaper

Sembilan wallpaper WebP berukuran 3840 × 2160. Awalan angka menentukan urutannya. **The Dusk Gate** tampil pertama di pratinjau dan saat tema dibuka tanpa wallpaper pribadi atau pilihan tersimpan.

| Urutan | Judul |
| --- | --- |
| 00 | [The Dusk Gate](../backgrounds/00-the-dusk-gate.webp) |
| 01 | [Twin Pines](../backgrounds/01-twin-pines.webp) |
| 02 | [Path of Roots](../backgrounds/02-path-of-roots.webp) |
| 03 | [The Mooring Ring](../backgrounds/03-the-mooring-ring.webp) |
| 04 | [The Broken Crossing](../backgrounds/04-the-broken-crossing.webp) |
| 05 | [Gold Leaf](../backgrounds/05-gold-leaf.webp) |
| 06 | [The Open Hall](../backgrounds/06-the-open-hall.webp) |
| 07 | [The Silent Isle](../backgrounds/07-the-silent-isle.webp) |
| 08 | [The Last Reflection](../backgrounds/08-the-last-reflection.webp) |

## Intro The Dusk Gate

Omarchy memasangkan gambar pertama dengan [video intro](../backgrounds/intros/00-the-dusk-gate.mp4) berdasarkan nama berkas sebelum ekstensi. Saat animasi atau intro wallpaper dimatikan, gambar diam tetap tampil.

[Skrip render](intro/render) dan [sumber C++](intro/fog.cpp) hanya diperlukan saat membuat ulang video. Siapkan kompiler C++17, FFmpeg dengan libx264, dan ffprobe. Perintah ini menulis hasil 4 detik, 3840 × 2160, 24 fps ke direktori sementara.

```sh
output=$(mktemp -d)
assets/intro/render "$output/00-the-dusk-gate.mp4"
```

[Integrasi opsional](../extras/README.md)
