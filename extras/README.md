# Integrasi Aurelorn

Pilih bagian yang ingin dipakai setelah tema dasar terpasang dengan nama `aurelorn`. Jalankan perintah dari akar repo lengkap di sesi Omarchy. Semua integrasi di bawah bersifat opsional. Petunjuk ini mengacu pada Omarchy 4.6.3-1.

| Integrasi | Isi dan pemulihan |
| --- | --- |
| [Desktop Identity](identity/README.md) | Kursor, screensaver, pencarian aplikasi dan workspace Romawi |
| [Terminal & Developer Experience](terminal/README.md) | Starship, Neovim, LazyGit, btop, tmux, FZF dan Herdr |
| [Cinematic Motion](motion/README.md) | Gerak jendela, transparansi, blur dan kunang-kunang di screensaver |
| [Application Ecosystem](applications/README.md) | Spotify, Discord, Zen, Chromium, Obsidian, GTK dan Qt |
| [Aset](../assets/README.md) | Logo, kursor, wallpaper dan pembuatan ulang intro The Dusk Gate |

## Fastfetch

Pasang [profil](fastfetch/config.jsonc), [pembaca data](fastfetch/render.py) dan [hook](55-aurelorn-fastfetch). Gunakan Fastfetch dan Python 3.11 atau lebih baru.

```bash
profile="$HOME/.config/omarchy/aurelorn/fastfetch"
install -d "$profile"
install -m644 colors.toml about.txt extras/fastfetch/config.jsonc extras/fastfetch/render.py "$profile/"
omarchy hook install theme-set extras/55-aurelorn-fastfetch
bash "$HOME/.config/omarchy/hooks/theme-set.d/55-aurelorn-fastfetch" aurelorn
fastfetch
```

Coba `AURELORN_ASCII=1 fastfetch` bila glif khusus tidak terbaca. Hook menyimpan profil sebelumnya di `~/.config/fastfetch/.pre-aurelorn.jsonc`. Untuk melepasnya, pilih tema lain agar profil pulih, lalu hapus hanya hook `55-aurelorn-fastfetch` yang dipasang di atas.

## Layar kunci

[Warna](../shell.lock.toml) berlaku di layar kunci bawaan. Untuk menambahkan [simbol emas](../assets/brand/aurelorn-symbol-gold.svg), jalankan langkah berikut saat desktop terbuka.

```sh
extras/lock/install
omarchy-shell lock status
```

[Pemasang](lock/install) membuat plugin lokal dari versi Omarchy terpasang. Ia memeriksa bahwa layanan autentikasi tetap identik. Pastikan `passwordPam` bernilai `true`. Untuk kembali ke layanan bawaan, jalankan `omarchy plugin disable aurelorn.lock` saat desktop terbuka dan periksa status lagi. Setelah pembaruan Omarchy, periksa kompatibilitas dengan `extras/lock/install --build "$(mktemp -d)/aurelorn.lock"`.

## Shibumi V1

Untuk bar Shibumi V1 yang sudah terpasang, [hook](50-aurelorn-shibumi) mengatur aksen ke emas terang dan mengubah latar kaca menjadi opak selama Aurelorn aktif.

```sh
omarchy hook install theme-set extras/50-aurelorn-shibumi
bash "$HOME/.config/omarchy/hooks/theme-set.d/50-aurelorn-shibumi" aurelorn
```

Pilih tema lain untuk memulihkan pengaturan sebelumnya sebelum menghapus hook `50-aurelorn-shibumi`.

## VS Code

Gunakan [tema standar](../vscode-theme.json) secara default. Bila aturan pribadi One Dark menimpa token tebal, [skrip kompatibilitas](vscode-one-dark.py) dapat membuat varian dengan selector yang lebih spesifik. Buat dari salinan sumber terpisah agar tema asli tetap tersedia.

```sh
output=$(mktemp -d)
python3 -B extras/vscode-one-dark.py > "$output/vscode-theme.json"
```

Untuk mencoba varian ini, ganti `vscode-theme.json` hanya di salinan tema lokal yang terpisah dan pilih ulang Aurelorn. Untuk memulihkan tema standar, kembalikan berkas asli dan pilih ulang tema.

## Ikon notifikasi

[Centang](../notifications/success.svg), [peringatan](../notifications/warning.svg) dan [koneksi terputus](../notifications/disconnected.svg) bisa dipakai oleh pengirim melalui opsi `--image`.

```sh
icons="$HOME/.local/state/omarchy/current/theme/notifications"
omarchy notification send -u normal --image "$icons/success.svg" "Unduhan selesai" "The Dusk Gate tersimpan di Unduhan."
```
