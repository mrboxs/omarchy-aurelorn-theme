# Aurelorn · Terminal & Developer Experience

[Integrasi](../README.md) · [Palet](../../colors.toml) · [Acuan sintaks](../../vscode-theme.json)

## Mencoba di terminal

Buka jendela Zsh baru dan mulai ulang Neovim setelah pemasangan pertama. Sesudah itu, Zsh membaca perubahan tema saat menampilkan prompt berikutnya. Tekan Enter pada baris kosong untuk menyegarkan prompt. Buka ulang Lazygit dan FZF yang sudah berjalan untuk memuat palet baru.

| Aplikasi | Cara memeriksa |
| --- | --- |
| Starship | Jalankan `true`, lalu `false`. Centang hijau berubah menjadi `× 1` dan pedang merah. Di bawah 90 kolom prompt memakai jalur dan cabang yang lebih pendek. Untuk mengganti pedang dengan `>`, gunakan `export AURELORN_ASCII=1`. Kembalikan dengan `unset AURELORN_ASCII`. |
| Neovim | Buka kode TypeScript atau Lua. Periksa nama fungsi biru tebal, kata kunci ungu tegak, properti merah, serta komentar miring. Gunakan `:Inspect` pada token untuk melihat sumber sorotan. |
| btop | Pilih sebuah proses. Teks gading terang di atas hijau tetap terbaca saat grafik CPU bergerak dari teal ke sage dan emas. Suhu memakai skala terpisah. |
| Lazygit | Bandingkan `lazygit` dengan `<leader>gg` dan `<leader>gG` di LazyVim. Panel fokus bertepi emas. Simbol Git membedakan perubahan yang sudah masuk staging dari yang masih di direktori kerja. |
| tmux | Alt + 8 memilih VIII jika jendela 8 tersedia. I hingga X hanya mengubah label. Indeks berikutnya tetap desimal. Di bawah 90 kolom nama mesin disembunyikan untuk memberi ruang pada COPY, PREFIX, dan ZOOM. |
| FZF | Gunakan pintasan pencarian berkas FZF yang sudah terpasang. Di Zsh tanpa widget FZF, tekan **Ctrl + X** lalu **Ctrl + T** jika kombinasi itu kosong. Tab menandai berkas, Enter menyisipkan jalur, Esc membatalkan. Panel pratinjau muncul mulai 90 kolom. |
| Herdr TUI | Bandingkan tab aktif, ruang kerja, dan baris agen. Status agen memakai simbol dan teks bawaan Herdr. Di profil Omarchy, bagi panel lalu tekan Ctrl + Space disusul Z untuk melihat ZOOM. |

## Pemasangan

Pasang tema dasar dengan nama `aurelorn`. Jalankan dari akar repo lengkap menggunakan Python 3.11 atau lebih baru di Omarchy. Installer mengikuti struktur konfigurasi Omarchy 4.6.3-1. Pertahankan inisialisasi Starship yang sudah ada di Zsh serta Aether v3 dan Snacks di LazyVim.

```sh
python3 -B extras/terminal/install.py
```

Jalankan kembali setelah memperbarui integrasi atau mengubah konfigurasi Starship. Saat tema lain aktif, pilih Aurelorn dari menu tema untuk mengaktifkannya. Tidak perlu menjalankan ulang perintah ganti tema saat Aurelorn sudah aktif.

- **Pemasangan lokal.** Aset tambahan disalin ke `$XDG_DATA_HOME/aurelorn/terminal` atau `~/.local/share/aurelorn/terminal`. Hook `65-aurelorn-terminal` berjalan pada `theme-set` dan `post-boot`. Installer menghindari penimpaan aset yang telah disunting. Blok startup ditambahkan ke profil Zsh dan tmux yang sudah ada. Neovim dan Fish memakai tautan tersendiri.
- **Prompt dan pencarian.** Tiga profil Starship dibuat dari konfigurasi pengguna. Simbol bahasa dan modul khusus tetap tersedia. Jalur tunggal atau modul pribadi yang sangat panjang masih bisa membuat baris terlipat. FZF memakai opsi warna tambahan di Zsh dan Fish. Pratinjau memakai `bat` bila tersedia, dengan pembaca teks sederhana sebagai cadangan. Pratinjau milik pengguna tetap didahulukan. Riwayat shell tidak diberi pembaca berkas.
- **Editor dan Git.** Aturan Aether mencakup grup dasar, Tree-sitter, dan LSP. Zsh dan Snacks memuat `lazygit.yml` di akhir daftar konfigurasi. Awalan cabang kerja seperti `feat/` dan `fix/` berwarna hijau. Tanda `*` mengikuti cabang aktif. Git dan pager tetap mengendalikan isi diff dan sebagian warna commit.
- **Sesi.** tmux menyimpan nilai global sebelum menerapkan gaya dan mempertahankan penggantian lokal tiap sesi. Untuk Herdr TUI 0.9.5, installer menggabungkan [pengaturan visual](herdr.toml) ke `~/.config/herdr/config.toml` bila aplikasi dan profilnya tersedia. Kandidat diperiksa dengan `herdr config check` sebelum ditulis. [Konfigurasi Herdr](https://herdr.dev/tui/docs/configuration/#theme) dimuat ulang bila server berjalan. Pintasan dan tata letak mengikuti profil pengguna.
- **btop.** [btop.theme](../../btop.theme) merupakan bagian tema dasar. Gunakan `color_theme = "current"` dan tautan tema bawaan Omarchy. Installer menyelaraskan salinan lokal dan tema aktif tanpa mengganti wallpaper.

## Pemulihan dan pemeriksaan

Saat keluar dari Aurelorn, hook memulihkan pengaturan tmux dan nilai Herdr yang masih sama dengan hasil pemasangan. Catatan pemulihan Herdr tersimpan di `~/.local/state/omarchy/aurelorn-terminal-herdr.json` selama aktif. Untuk melepas integrasi tambahan, jalankan perintah berikut, lalu buka terminal dan Neovim baru. Tema dasar beserta warna btop tetap tersedia.

```sh
python3 -B extras/terminal/install.py --remove
```

Tes otomatis menggunakan direktori sementara dan soket tmux terpisah. Tes editor memerlukan Aether, Snacks, Lazygit, dan parser Tree-sitter untuk Lua serta TypeScript. Tes Python untuk aplikasi yang tidak tersedia dilewati.

```sh
python3 -B -m unittest discover -s extras/terminal -v
nvim --headless -u NONE -i NONE -n -l extras/terminal/test_editor.lua
```
