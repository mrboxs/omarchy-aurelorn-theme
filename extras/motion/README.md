# Aurelorn · Cinematic Motion

[Integrasi](../README.md) · [Profil Hyprland](motion.lua) · [Latar Foot](foot.py) · [Kunang-kunang](../identity/screensaver/Fireflies.qml)

## Mencoba di desktop

| Coba | Hasil pada profil Transparent |
| --- | --- |
| Buka dan tutup Foot | Jendela membesar dari 96% selama 240 ms. Teks muncul dalam 140 ms. Saat ditutup, jendela mengecil ke 97% dan memudar selama 160 ms. |
| Bagi layar dan pindahkan fokus | Tata letak bergerak selama 180 ms. Warna bingkai berpindah antara teal dan emas dalam 120 ms. |
| Pindah I → II → I | Jendela bergeser 6% selama 220 ms. Bar dan wallpaper diam. Konsol khusus tetap masuk dari atas dan keluar ke bawah. |
| Buka Neovim atau Herdr di Foot baru | Latar Deep Forest 90% opak. Teks, pilihan, dan kursor tetap tajam. Masuk ke layar penuh untuk melihat latar opak, lalu kembali. |
| Pindahkan fokus dari Folio atau OmaWrite | Opasitas seluruh jendela turun dari 95% ke 93%. Di layar penuh nilainya 100%. |
| Jalankan `~/.local/bin/omarchy-launch-screensaver force` | Di layar 1366 × 768, tujuh kunang-kunang di tiap sisi Gerbang Tinggi bergerak mengikuti siklus 12 detik. Tekan tombol, klik, gulir, atau gerakkan mouse untuk keluar. |

## Pemasangan dan pemulihan

Gunakan tema dasar bernama `aurelorn` dan jalankan dari akar repo lengkap. Versi acuan memakai Omarchy 4.6.3-1, Hyprland 0.57.2 dengan konfigurasi Lua, Foot 1.28, Python 3.11+, GSettings, dan Quickshell. Pasang [Desktop Identity](../identity/README.md) untuk screensaver. Jika sudah terpasang, installer hanya menyegarkan berkas screensaver yang dikelola Identity. Profil jendela dapat digunakan sendiri.

```sh
python3 -B extras/motion/install.py
```

Installer memeriksa konfigurasi baru dengan `Hyprland --verify-config`, membuat salinan di `~/.local/state/omarchy/backups/aurelorn-motion.*` sebelum mengubah berkas, lalu memuat ulang Hyprland dan memeriksa `hyprctl configerrors`. Jika pemuatan gagal, installer memulihkan profil sebelumnya. Jalankan kembali perintah yang sama untuk memperbarui. **Buka Foot baru sekali** agar mode pencocokan warna latar dimuat. Terminal yang sedang terbuka menerima pembaruan warna dan alpha melalui Omarchy.

Untuk melepas profil, jalankan perintah berikut. Blok di `~/.config/hypr/looknfeel.lua` dan pengaturan alpha milik Aurelorn akan dilepas. Desktop Identity tetap terpasang dengan sapuan emas asli tanpa kunang-kunang.

```sh
python3 -B extras/motion/install.py --remove
```

## Preferensi yang dipertahankan

- **Tema.** Saat Hyprland memuat konfigurasi, profil di `~/.config/omarchy/aurelorn/motion/` membaca nama tema aktif. Pada tema lain, Omarchy memakai aturan dan berkas warna tema tersebut. Saat kembali ke Aurelorn atau mengubah mode jendela, Hyprland otomatis menjalankan sinkronisasi setelah memuat konfigurasi. Tidak perlu daemon atau pintasan tambahan.
- **Transparansi.** Pilih mode **Transparent** untuk efek Aurelorn. **Opaque** dan **Glassy** mengikuti Omarchy. Pada Transparent, Foot mengatur alpha sendiri. Sinkronisasi memeriksa konfigurasi dengan `foot -C` sebelum memperbarui satu blok bertanda di `~/.local/state/omarchy/current/theme/foot.ini`. Nilai alpha pribadi di berkas tersebut didahulukan. Konfigurasi utama Foot tetap perlu memuat berkas warna aktif seperti pada Omarchy bawaan.
- **Blur.** Gunakan blur sistem yang sudah aktif. Acuannya adalah dock Glassy dengan radius 4, dua lintasan, dan kecerahan 0,75. Bila blur mati, Foot tidak memintanya, atau kecerahannya lebih tinggi, latar Foot naik menjadi 94% opak demi keterbacaan. Profil ini tidak mengaktifkan blur yang dimatikan pengguna. Pengelola sandi yang dikenali dan layar penuh menggunakan buffer opak.
- **Gerak dikurangi.** Ikuti pilihan Animations di Omarchy. Jika mengubah `org.gnome.desktop.interface enable-animations` langsung lewat GSettings, jalankan `hyprctl reload` agar Hyprland membaca nilai baru. Screensaver memeriksanya setiap diluncurkan. Mode gerak dikurangi dan mode ringkas menampilkan gerbang atau nama statis. Jumlah partikel berkurang bila ruang samping menyempit. Area logo selalu memiliki jarak bebas minimal 24 px.
- **Desktop.** Wallpaper, intro, perpindahan wallpaper, waktu idle, Stay Awake, menu, dock, dan gestur mengikuti konfigurasi yang sudah ada.

## Pemeriksaan

```sh
python3 -B -m unittest discover -s extras/motion -vb
python3 -B -m unittest discover -s extras/identity -v
lua extras/motion/test_profile.lua
QT_QUICK_BACKEND=software /usr/lib/qt6/bin/qmltestrunner -platform offscreen -input extras/motion/test_fireflies.qml
hyprctl configerrors
foot -C
```

Pengujian render memakai sesi Hyprland terpisah di atas Sway headless, skala 1 pada 1366 × 768. Tiap wallpaper ditampilkan memenuhi layar, dipotong dari tengah, lalu ditutupi Foot kosong dengan kursor disembunyikan. Kontras dihitung dari seluruh piksel latar area dalam 1340 × 742 hasil tangkapan kompositor dan warna teks Aurelorn. Dari sembilan wallpaper, nilai terendah ada di *Gerbang Senja*, yaitu 4,92∶1 untuk komentar, 5,07∶1 untuk merah, dan 11,54∶1 untuk gading. Di atas putih, komentar mencapai 4,58∶1 dengan blur pada opasitas 90% dan 4,76∶1 tanpa blur pada 94%. Hasil ini khusus untuk konfigurasi acuan. Waktu frame pada GPU fisik belum diukur.

Acuan teknis Hyprland 0.57 mencakup [animasi](https://wiki.hypr.land/0.57.0/configuring/core/animations/), [aturan jendela](https://wiki.hypr.land/0.57.0/configuring/core/rules/window-rules/), dan [pengaturan blur](https://wiki.hypr.land/0.57.0/configuring/core/config-options/).
