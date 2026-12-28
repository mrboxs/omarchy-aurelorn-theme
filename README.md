<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/aurelorn-horizontal-primary.svg">
    <img src="assets/brand/aurelorn-horizontal-forest.svg" alt="Aurelorn" width="432">
  </picture>
</p>

<p align="center"><em>A Cinematic Dark Fantasy Theme | Forest&nbsp;&amp;&nbsp;Antique&nbsp;Gold</em></p>

Aurelorn is a dark theme for [Omarchy](https://omarchy.org/). Pine-green panels and warm ivory text frame nine scenes from the same lakeshore at dusk. Antique Gold marks the focused window.

![A green Foot terminal sits below a distant castle. A stone gate rises on the right bank of a misty lake.](preview.png)

*The Dusk Gate with the standard Omarchy bar and Foot. A demo command displays swatches from [colors.toml](colors.toml).*

## Install

Choose **one** installation method. If you already have the base theme, you can [add the full integrations](#2-full-install) without downloading it again.

### 1. Omarchy install

Use Omarchy’s built-in command for the base theme, including the palette, desktop styling and nine wallpapers. Back up any local edits first. Omarchy replaces the existing Aurelorn directory.

```sh
omarchy theme install https://github.com/mrboxs/omarchy-aurelorn-theme.git
```

### 2. Full install

For a fresh installation, run this in an unlocked Omarchy session. It installs the base theme plus all compatible integrations, including the lock screen, Fastfetch, cursors, motion, terminal tools and application styles.

```sh
git clone https://github.com/mrboxs/omarchy-aurelorn-theme.git ~/.config/omarchy/themes/aurelorn && ~/.config/omarchy/themes/aurelorn/install
```

**Already used the Omarchy command above?** Run only `~/.config/omarchy/themes/aurelorn/install`. If you have a separate source checkout, run `./install` at its root.

The [installer](install) targets Omarchy 4.6.3-1 with Hyprland Lua, the running Omarchy Shell, Python 3.11+, Pillow (`python-pillow`), Git, jq, GSettings and Foot. It uses existing applications and profiles. It does not install third-party apps, client mods or Shibumi. Reopen your terminal and applications after setup. See the [integration guides](#setup-guides) for app-specific prerequisites.

The first wallpaper is **The Dusk Gate**. Its [four-second mist intro](backgrounds/intros/00-the-dusk-gate.mp4) plays when animations and wallpaper intros are enabled. If you have a personal wallpaper or a saved selection, Omarchy may show that instead.

## Update

**Omarchy install.** Run `omarchy theme update` to update all installed Git themes. If Aurelorn is active, run `omarchy theme refresh` to apply the changes.

**Full install.** Pull the latest changes and rerun setup. This also detects newly configured applications. Reapplying an active Aurelorn theme keeps the current wallpaper.

```sh
git -C ~/.config/omarchy/themes/aurelorn pull --ff-only && ~/.config/omarchy/themes/aurelorn/install
```

If you installed from a separate source checkout, update that checkout and run `./install` there. The installed copy is separate from your source files.

## Uninstall

**Run only the command that matches your installation.** If you added the full integrations later, use [Full uninstall](#2-full-uninstall). Omarchy’s built-in removal command deletes the cleanup script along with the theme directory.

### 1. Omarchy uninstall

Use this only if you installed the base theme alone. Save any local edits before removing the theme.

```sh
omarchy theme remove aurelorn
```

### 2. Full uninstall

Run this in an unlocked Omarchy session. It removes both the integrations and the base theme.

```sh
~/.config/omarchy/themes/aurelorn/uninstall
```

The [uninstaller](uninstall) restores the previous theme if Aurelorn is active. If no previous theme was recorded or it is unavailable, it uses the Omarchy default. A different active theme stays selected. It verifies the original lock service, restores personal settings and removes Aurelorn's hooks, generated files and installed checkout. It preserves a modified checkout under `~/.local/state/omarchy/backups/` and reports the location. Reopen applications and terminals to pick up the restored settings.

If setup detects a conflicting file, save your edits before retrying. See [compatibility and recovery](COMPATIBILITY.md) for the tested versions, display setups and performance measurements.

## What’s included

- **Desktop** — A [Forest & Antique Gold palette](colors.toml) for the shell and terminal, with styling for [menus](shell.menu.toml), [notifications](shell.notifications.toml) and the [lock screen](shell.lock.toml).
- **Apps** — A [VS Code theme](vscode-theme.json) with bold function names, [btop graphs](btop.theme) and a Deep Forest [Chromium base color](chromium.theme).
- **Artwork** — Nine 4K wallpapers, one intro and High Gate ASCII artwork for [About](about.txt) and the [screensaver](screensaver.txt).

## Wallpapers

Run `omarchy theme bg next` to cycle through the collection. Select any scene to open the full 3840 × 2160 WebP.

<table>
  <tr>
    <td align="center" valign="top" width="33%"><a href="backgrounds/00-the-dusk-gate.webp"><img src="assets/previews/wallpapers/00-the-dusk-gate.webp" width="100%" alt="A pointed stone arch above a misty lake"><br>The Dusk Gate</a></td>
    <td align="center" valign="top" width="33%"><a href="backgrounds/01-twin-pines.webp"><img src="assets/previews/wallpapers/01-twin-pines.webp" width="100%" alt="Two pine trunks frame a distant castle"><br>Twin Pines</a></td>
    <td align="center" valign="top" width="33%"><a href="backgrounds/02-path-of-roots.webp"><img src="assets/previews/wallpapers/02-path-of-roots.webp" width="100%" alt="A knight and a princess run hand in hand through the forest"><br>Path of Roots</a></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="backgrounds/03-the-mooring-ring.webp"><img src="assets/previews/wallpapers/03-the-mooring-ring.webp" width="100%" alt="A bronze ring catches the last light at the water’s edge"><br>The Mooring Ring</a></td>
    <td align="center" valign="top"><a href="backgrounds/04-the-broken-crossing.webp"><img src="assets/previews/wallpapers/04-the-broken-crossing.webp" width="100%" alt="A mounted knight stops at a gap in a stone bridge"><br>The Broken Crossing</a></td>
    <td align="center" valign="top"><a href="backgrounds/05-gold-leaf.webp"><img src="assets/previews/wallpapers/05-gold-leaf.webp" width="100%" alt="Traces of gilding on a carved stone leaf"><br>Gold Leaf</a></td>
  </tr>
  <tr>
    <td align="center" valign="top"><a href="backgrounds/06-the-open-hall.webp"><img src="assets/previews/wallpapers/06-the-open-hall.webp" width="100%" alt="A princess walks between the pillars of a roofless hall"><br>The Open Hall</a></td>
    <td align="center" valign="top"><a href="backgrounds/07-the-silent-isle.webp"><img src="assets/previews/wallpapers/07-the-silent-isle.webp" width="100%" alt="A small pine-covered island emerges from the fog"><br>The Silent Isle</a></td>
    <td align="center" valign="top"><a href="backgrounds/08-the-last-reflection.webp"><img src="assets/previews/wallpapers/08-the-last-reflection.webp" width="100%" alt="Ripples cross the reflection of the gate"><br>The Last Reflection</a></td>
  </tr>
</table>

## Integrations

The complete install runs these integrations automatically. The guides below cover configuration, troubleshooting and individual components.

### Terminal and editor

![Foot displays a gold ASCII gate and three chapters of system information beside TypeScript code in VS Code.](assets/previews/development.webp)

The [Fastfetch profile](extras/README.md#fastfetch) shows the High Gate alongside system details at 110 columns or wider. The screenshot uses sample data. VS Code uses the bundled theme.

### Obsidian

![The Ferryman in Obsidian Reading view, with a gold heading, a green selection and a diamond divider.](assets/previews/manuscript.webp)

The [Obsidian snippet](extras/applications/README.md) gives headings a gold serif face and keeps the selected note green. The sample vault shows links, quotations and a divider in Reading view.

### Setup guides

| Guide | What it adds |
| --- | --- |
| [Shell integrations](extras/README.md) | Fastfetch, a lock screen symbol, Shibumi V1 accents and notification icons |
| [Desktop identity](extras/identity/README.md) | 28 cursor designs, an animated screensaver, automatic icon tinting in Apps and the dock with Papercraft, and Roman numeral workspaces |
| [Terminal and developer experience](extras/terminal/README.md) | Moonwatch for Starship, Neovim, Lazygit, tmux, FZF and Herdr |
| [Cinematic motion](extras/motion/README.md) | Window and workspace animations, translucent terminals and screensaver fireflies |
| [Application ecosystem](extras/applications/README.md) | Spotify, Vesktop, Zen, Chromium, Obsidian, GTK and Qt styling |

## Switch back

Run `omarchy theme list` to find your previous theme. For example, `omarchy theme set "Tokyo Night"` switches to Tokyo Night.

Switching keeps the integrations installed for your next visit. To remove everything, use [Uninstall](#uninstall).

## Credits and license

Aurelorn is a theme by [mrboxs](https://github.com/mrboxs) for [Omarchy](https://omarchy.org/). See the [asset guide](assets/README.md) for the High Gate logo, cursor artwork and instructions for rendering the intro.

This repository does not specify a license for the code or artwork.
