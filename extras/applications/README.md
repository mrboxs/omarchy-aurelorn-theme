# Aurelorn · Application Ecosystem

[Integrasi](../README.md) · [Palet](../../colors.toml) · [Cinematic Motion](../motion/README.md)

## Mencoba hasilnya

| Aplikasi | Perubahan yang bisa diperiksa |
| --- | --- |
| [Spotify](spotify/user.css) | Buka Queue. Tombol putar, jeda, serta progres memakai emas. Lagu saat ini mendapat latar hijau, teks terang, dan penanda audio bila struktur baris mendukungnya. Pertahankan lebar pilihan pengguna untuk pustaka dan Queue. |
| [Discord melalui Vesktop](discord/quickCss.css) | Periksa navigasi dan kontrol jendela di baris atas setinggi 32 px. Channel dan DM aktif memakai latar hijau polos. Mention dan balasan yang ditandai Discord untukmu mendapat garis emas 2 px di atas latar hijau. Balasanmu sendiri tetap polos. Arahkan kursor ke balasan untuk melihat latar emas dan garis hijau. |
| [Zen Browser](zen/aurelorn.css) | Setelah membuka ulang Zen, periksa sidebar biasa lalu aktifkan Compact Mode dengan tab tersembunyi. Arahkan kursor ke tepi jendela. Satu panel Deep Forest muncul tanpa lapisan hijau di luar sudutnya. Geser kursor ke halaman dan pastikan panel menghilang. Tab aktif dan saran alamat terpilih memakai latar hijau polos. |
| [Chromium](../../chromium.theme) | Warna dasar `16,25,24` berasal dari Deep Forest. Tab aktif menyatu dengan toolbar. Chromium memilih warna turunannya sendiri, termasuk garis fokus alamat berwarna teal pada versi acuan. Mode samaran, ikon keamanan, izin, dan tab baru tetap bawaan. |
| [Obsidian](obsidian/aurelorn.css) | Di vault yang terdaftar, periksa **Settings → Appearance → CSS snippets → aurelorn-manuscript**. Aktifkan mode gelap. Bandingkan judul serif emas, kutipan miring, tautan, hasil pencarian, dan pemisah berbentuk wajik di Reading View dan Live Preview. |
| [GTK 3](native/gtk-3.css), [GTK 4](native/gtk-4.css) dan [Qt](native/qt.py) | Periksa teks gelap pada tombol emas dan merah di GTK. Berkas atau baris terpilih memakai hijau dengan teks gading terang pada kontrol yang mengikuti tema. Tab dan Shift + Tab tetap mengubah fokus. |

## Memasang dan memperbarui

Jalankan dari akar repo lengkap dengan tema dasar terpasang sebagai `aurelorn`. Integrasi memerlukan Python 3.11 atau lebih baru dan mengikuti struktur Omarchy 4.6.3-1. Hanya aplikasi dengan profil yang sesuai yang mendapat tambahan. Installer tidak memasang aplikasi, mengubah akun, menghentikan pemutaran, atau menutup jendela.

```sh
python3 -B extras/applications/install.py
```

Buka ulang Zen untuk membaca `userChrome.css`. Jika aplikasi lain masih menyimpan tampilan lama, buka ulang aplikasi tersebut setelah menyimpan pekerjaan. Spotify diperbarui dengan `spicetify -n refresh` tanpa memulai ulang klien. Pada Vesktop yang sudah memakai QuickCSS, gunakan **Ctrl + R** bila tampilan belum berubah.

- **Aktivasi.** Aset disalin ke `~/.config/omarchy/aurelorn/applications/`. Hook `95-aurelorn-applications` mengikuti `theme-set` dan `post-boot` setelah THPM. Hook membaca nama tema aktif di dalam kunci pergantian tema Omarchy dan mengabaikan permintaan lama. Perintah berikut menyegarkan integrasi secara manual, termasuk setelah membuat vault pertama atau mengaktifkan kontras tinggi.

```sh
bash ~/.config/omarchy/hooks/post-boot.d/95-aurelorn-applications
```

- **Spotify.** Profil Spicetify yang didukung bernama `omarchy` dengan `inject_css = 1`. Blok tambahan berada setelah CSS pribadi dan menyesuaikan variabel lokal Boxsmarchy. THPM tetap mengelola `color.ini`. Lihat [panduan tema Spicetify](https://spicetify.app/docs/customization/themes).
- **Vesktop.** Hook hanya memakai QuickCSS yang sudah aktif bersama `vencord.theme.css`. Sorotan balasan masuk mengikuti penanda mention dari Discord. Jika pengirim mematikan ping, balasan bisa tampil seperti pesan biasa. Pengaturan plugin dan tema Midnight tetap utuh. [FAQ Vencord](https://vencord.dev/support/) menjelaskan risiko terhadap ketentuan Discord. Installer tidak memasang modifikasi klien atau menyalakan QuickCSS. Perubahan struktur elemen klien Spotify atau Discord setelah pembaruan dapat memerlukan penyesuaian selektor.
- **Zen.** Installer mencari satu profil rilis dari `profiles.ini` di direktori konfigurasi Zen atau `~/.zen`. Bila pilihan ambigu, profil dilewati. Import ditempatkan sebelum aturan pribadi. Bila perlu, blok `user.js` mengaktifkan `toolkit.legacyUserProfileCustomizations.stylesheets` sesuai [panduan Zen](https://docs.zen-browser.app/guides/live-editing). Installer tidak menyunting `prefs.js` pada profil browser. Sesudah blok dihapus, Zen bisa tetap mengingat nilai `true` untuk preferensi ini. Jika ingin mengembalikan nilai bawaan dan tidak menggunakan CSS lain, reset preferensi tersebut di `about:config` lalu buka ulang Zen.
- **Chromium.** Omarchy menerapkan `chromium.theme` melalui [BrowserThemeColor](https://chromeenterprise.google/policies/browser-theme-color/). Pada perangkat acuan, nilainya sudah `#101918` dengan `BrowserColorScheme` mengikuti perangkat. Berkas tema eksplisit mempertahankan nilai tersebut. Integrasi membiarkan kebijakan sistem dan browser utama tetap sebagaimana adanya.
- **Obsidian.** [Snippet](https://obsidian.md/help/snippets) mode gelap ditambahkan ke daftar yang ada pada vault terdaftar dengan direktori `.obsidian` standar. Pemilihan tema, plugin, dan isi Markdown tetap milik pengguna. Vault yang belum terdaftar atau memakai lokasi konfigurasi khusus tidak disentuh. Jika belum ada vault, aset tetap tersedia untuk sinkronisasi berikutnya.
- **Native.** GTK mengimpor CSS tambahan setelah THPM. GTK dan Qt dilewati saat kontras tinggi sistem terdeteksi ketika hook berjalan. qtengine membaca kelompok seleksi aktif dan pasif di `qtengine.colors`. Pada Qt 6.12 dengan Fusion, `QPalette::Accent` mengikuti hijau `Highlight` dan `DecorationFocus` tetap emas. [Folio](https://github.com/omacom/folio/blob/main/src/theme.cpp#L234-L236) membaca palet Omarchy sendiri. Versi 0.8.7 menampilkan sorotan bernuansa emas meskipun seleksi Qt sudah hijau. Profil transparansi Folio tidak diubah.

## Pemulihan

Saat tema berubah, blok milik Aurelorn dan snippet tambahannya dilepas dari aplikasi. Omarchy membuat palet baru untuk Qt. Berkas Chromium lokal hanya berada di direktori tema Aurelorn. Ulangi installer untuk memperbarui aset. Untuk melepas integrasi, jalankan perintah berikut.

```sh
python3 -B extras/applications/install.py --remove
```

Cadangan perubahan installer berada di `~/.local/state/omarchy/backups/aurelorn-applications.*`. Catatan pemulihan disimpan di `~/.local/state/omarchy/aurelorn-applications.json`. Jangan hapus catatan ini sebelum melepas integrasi. Jika installer mendeteksi berkas privat di lokasi aset atau perubahan di dalam blok bertanda, ia berhenti agar perubahan itu dapat diperiksa. Tempatkan CSS pribadi di luar penanda. Pertahankan salinan modifikasi pribadi sebelum mengembalikan blok asli.

## Pemeriksaan

```sh
python3 -B -m unittest discover -s extras/applications -v
python3 -B extras/applications/native/check-gtk.py
```

Tes installer memakai direktori sementara, profil buatan, dan pengganti perintah Spicetify. Tes selektor menggunakan Playwright dan Chromium lokal secara luring bila tersedia. Tes tersebut memeriksa warna dan posisi elemen contoh, termasuk tinggi baris atas Discord. Pemeriksaan GTK memerlukan PyGObject, GTK 3 dan 4, libadwaita, serta `xvfb-run`. Uji sesi terpisah menggunakan Zen dan Chromium dengan profil sementara. Tampilan akun Spotify dan Discord serta catatan pribadi tidak diperlukan untuk pengujian ini.

