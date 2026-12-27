# Aurelorn · Desktop Identity

[Integrasi](../README.md) · [28 desain kursor](../../assets/cursors/Aurelorn-Cursors.svg) · [Titik klik](../../assets/cursors/hotspots.json) · [Palet](../../colors.toml)

## Mencoba di desktop

| Komponen | Cara memeriksa |
| --- | --- |
| Apps | Buka dengan **Super + Alt + Space**. Ketik `ter`, pindahkan pilihan dengan tombol panah, lalu tekan **Esc** untuk menghapus kueri dan **Esc** lagi untuk menutup. **Super + Space** tetap membuka menu utama. |
| Gerbang Tinggi | Jalankan `~/.local/bin/omarchy-launch-screensaver force`. Sorot bergerak dari kiri bawah ke kanan atas selama 3 detik, lalu diam 9 detik. Gerakkan mouse untuk keluar. |
| Kursor | Arahkan ke tautan untuk melihat Pointer. Seret objek yang memakai Grabbing untuk melihat kepalan. Saat aplikasi meminta `progress`, panah tetap terlihat dengan jam pasir kecil. Untuk `wait`, jam pasir besar berputar setengah lingkaran selama 520 ms setelah diam 2.080 ms. |
| Zoom | Saat aplikasi meminta `zoom-in` atau `zoom-out`, kaca pembesar emas menampilkan tanda **+** atau **−**. Titik klik ada di pusat tanda. Alias `zoom_in` dan `zoom_out` memakai bentuk yang sama dengan padanannya. |
| Papercraft | Buka Apps dan lihat tab Files, layar Calculator, serta garis kertas Write. Tiga warna ikon berasal dari `colors.toml`. Bentuk SVG, ikon pihak ketiga tanpa padanan Papercraft, dan pengaturan folder pribadi tetap mengikuti sistem. |
| Shibumi V1 | Pada mode angka, **Super + 8** memilih VIII dan **Super + 0** memilih X. Garis emas menandai ruang aktif, tiga titik merah menandai permintaan perhatian. Ruang di atas 10 tetap desimal. Seluruh deret kembali ke desimal jika ruang bar sempit. |

## Pemasangan

Tema dasar perlu terpasang dengan nama `aurelorn` dan berisi [colors.toml](../../colors.toml) serta [screensaver.txt](../../screensaver.txt) dari versi ini. Pilih Papercraft di Omarchy untuk memakai palet ikon. Integrasi THPM Branding juga dapat membaca gambar ASCII dari berkas teks tersebut.

Jalankan dari akar repo lengkap pada sesi Omarchy yang sedang berjalan. Versi acuan memakai Omarchy 4.6.3-1, Hyprland, Quickshell, Python 3.11 atau lebih baru, Pillow (`python-pillow`), GSettings, dan jq. Untuk angka Romawi gunakan Shibumi V1 dengan widget workspace numerik aktif. Installer melewati widget bila Shibumi tidak terpasang.

```sh
python3 -B extras/identity/install.py
```

Saat Aurelorn sudah aktif, perubahan langsung diterapkan. Jika sedang memakai tema lain, pilih Aurelorn dari menu tema. Hook `60-aurelorn-identity` mengikuti pergantian tema dan sesi baru. Installer tidak mengganti wallpaper, pengaturan idle, atau status **Stay Awake**.

- **Apps dan bar** memakai plugin lokal `aurelorn.dock` serta `aurelorn.workspaces` di `~/.config/omarchy/plugins/`. Installer menyusun keduanya dari versi Omarchy dan Shibumi yang terpasang. Apps menggunakan pembaca aplikasi dan pencarian Omarchy. Pin dan visibilitas dock tetap mengikuti `shell.json`. Layanan workspace asli tetap menangani klik, gulir, dan nomor tiap monitor.
- **XCursor dan Hyprcursor** dipasang di `$XDG_DATA_HOME/icons/Aurelorn` atau `~/.local/share/icons/Aurelorn`. Semua 28 desain memakai raster 24, 32, dan 48 px beserta titik klik dari [aset kursor](../../assets/cursors/). Kursor transparan `blank` disediakan terpisah. Installer mempertahankan ukuran kursor sesi. Aplikasi yang menyimpan cache kursor mungkin perlu dibuka ulang.
- **Screensaver** memakai `~/.local/bin/omarchy-launch-screensaver`. Pastikan `bash -lc 'command -v omarchy-launch-screensaver'` menemukan berkas itu lebih dulu. Perintah terpisah `omarchy launch screensaver` memakai efek bawaan Omarchy. Pengunci layar tetap dikelola Omarchy. Pada sesi acuan, timer screensaver dan kunci masing-masing 150 dan 300 detik sejak input terakhir. Saat **Stay Awake** aktif, kedua timer ditangguhkan.
- **Gerak dikurangi** mengikuti GSettings dan Hyprland. Screensaver membaca preferensi saat dibuka. Kursor membaca preferensi saat dibangun. Gunakan `python3 -B extras/identity/install.py --static` untuk memaksa jam pasir diam.
- **Kunang-kunang** tersedia melalui [Cinematic Motion](../motion/README.md). Installer profil itu memperbarui screensaver yang sudah terpasang tanpa membangun ulang kursor dan plugin. Untuk menyegarkan screensaver saja, jalankan `python3 -B extras/identity/install.py --screensaver-only`.

## Pemetaan kursor

Kedua format memakai [daftar nama yang sama](cursors/build.py). Beberapa aplikasi memakai nama Qt, sementara aplikasi lain meminta bentuk langsung melalui Wayland.

| Fungsi | Nama yang dikenali | Tampilan |
| --- | --- | --- |
| Ubah ukuran diagonal ↗↙ | `nesw-resize`, `size_bdiag`, `fd_double_arrow` | Resize NE |
| Ubah ukuran diagonal ↖↘ | `nwse-resize`, `size_fdiag`, `bd_double_arrow` | Resize NW |
| Ubah ukuran horizontal atau vertikal | `h_double_arrow`, `v_double_arrow` | Resize H atau Resize V |
| Pisahkan kolom atau baris | `col-resize` dan `split_h`, `row-resize` dan `split_v` | Col Split atau Row Split |
| Panah ke atas | `up_arrow`, `n-resize`, `top_side` | Up Arrow dengan titik klik di ujung |
| Seret objek | `dnd-copy`, `dnd-link`, `dnd-ask`, `dnd-none` | Tanda tambah, pintasan, pilihan, atau larangan |

Qt 6.12 di Wayland menerjemahkan `UpArrowCursor` menjadi `n-resize`. Karena itu, tepi atas jendela yang meminta bentuk ini juga menampilkan panah tunggal. `ns-resize` tetap menampilkan panah dua arah.

## Memperbarui atau melepas

Jalankan kembali installer setelah pembaruan Omarchy, Shibumi, atau aset desain. Jika Shell masih menampilkan versi QML lama, gunakan `omarchy restart shell` saat layar tidak terkunci. Installer berhenti jika menemukan struktur plugin yang tidak dikenali, berkas pribadi di lokasi pemasangan, atau isi hasil pemasangan yang telah disunting.

Saat keluar dari Aurelorn, hook memulihkan pengaturan dock, widget, dan kursor yang disimpan di `~/.local/state/omarchy/aurelorn-identity.json`. Saat memakai tema lain, pemanggil screensaver meneruskan permintaan ke Omarchy. Untuk menghapus plugin lokal, hook, pemanggil, dan kursor hasil pemasangan, jalankan perintah ini dari repo.

```sh
python3 -B extras/identity/install.py --remove
```

Tema dasar, termasuk palet Papercraft dan ASCII, tetap tersedia. Pilih tema lain untuk mengganti palet aktif.

## Pemeriksaan tanpa mengubah sesi

```sh
python3 -B extras/identity/test_identity.py -v
python3 -B -m unittest discover -s extras/identity/workspaces -v
```
