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

## Intro Gerbang Senja

[Wallpaper](../backgrounds/05-gerbang-senja.webp) dan [video siap putar](../backgrounds/intros/05-gerbang-senja.mp4) memakai nama dasar yang sama. Omarchy mencari video di subdirektori `intros/`. Aktifkan animasi dan intro wallpaper untuk melihatnya.

[Skrip render](intro/render) dan [sumber C++](intro/fog.cpp) hanya diperlukan saat membuat ulang video. Siapkan kompiler C++17, FFmpeg dengan libx264, dan ffprobe. Perintah ini menulis hasil 4 detik, 3840 × 2160, 24 fps ke direktori sementara.

```sh
output=$(mktemp -d)
assets/intro/render "$output/05-gerbang-senja.mp4"
```

[Integrasi opsional](../extras/README.md)
