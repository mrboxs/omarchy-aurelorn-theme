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

**Back up any local edits and check your HTTPS access first.** Omarchy removes `~/.config/omarchy/themes/aurelorn/` before cloning, then activates the theme.

```sh
omarchy theme install https://github.com/mrboxs/omarchy-aurelorn-theme.git
```

The first wallpaper is **The Dusk Gate**. Its [four-second mist intro](backgrounds/intros/00-the-dusk-gate.mp4) plays when animations and wallpaper intros are enabled. If you have a personal wallpaper or a saved selection, Omarchy may show that instead.

## Update

Run `omarchy theme update` to pull changes for **all** installed Git themes. Once the update succeeds, run `omarchy theme refresh` to rebuild the active theme without cycling the wallpaper. If Git reports a conflict, save your edits before retrying. Reinstalling removes the entire Aurelorn checkout, including untracked files.

Rerun the installers for the [optional integrations](#setup-guides) you use. See [compatibility and recovery](COMPATIBILITY.md) for the tested versions, display setups and performance measurements.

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

## Optional integrations

The base theme works on its own. To add an integration, open the installed repository with `cd ~/.config/omarchy/themes/aurelorn` and follow its guide. The setup and removal steps use the Omarchy 4.6.3-1 directory layout.

### Terminal and editor

![Foot displays a gold ASCII gate and three chapters of system information beside TypeScript code in VS Code.](assets/previews/development.webp)

The [optional Fastfetch profile](extras/README.md#fastfetch) shows the High Gate alongside system details at 110 columns or wider. The screenshot uses sample data. VS Code uses the bundled theme.

### Obsidian

![The Ferryman in Obsidian Reading view, with a gold heading, a green selection and a diamond divider.](assets/previews/manuscript.webp)

The [optional Obsidian snippet](extras/applications/README.md) gives headings a gold serif face and keeps the selected note green. The sample vault shows links, quotations and a divider in Reading view.

### Setup guides

| Guide | What it adds |
| --- | --- |
| [Shell integrations](extras/README.md) | Fastfetch, a lock screen symbol, Shibumi V1 accents and notification icons |
| [Desktop identity](extras/identity/README.md) | 28 cursor designs, an animated screensaver, app launcher styling and Roman numeral workspaces |
| [Terminal and developer experience](extras/terminal/README.md) | Starship, Neovim, Lazygit, tmux, FZF and Herdr |
| [Cinematic motion](extras/motion/README.md) | Window and workspace animations, translucent terminals and screensaver fireflies |
| [Application ecosystem](extras/applications/README.md) | Spotify, Vesktop, Zen, Chromium, Obsidian, GTK and Qt styling |

## Switch back

Run `omarchy theme list` to find your previous theme. For example, `omarchy theme set "Tokyo Night"` switches to Tokyo Night.

If you installed extras, switch themes before removing their hooks so they can restore your settings. Follow the removal steps in each [setup guide](#setup-guides).

## Credits and license

Aurelorn is a theme by [mrboxs](https://github.com/mrboxs) for [Omarchy](https://omarchy.org/). See the [asset guide](assets/README.md) for the High Gate logo, cursor artwork and instructions for rendering the intro.

This repository does not specify a license for the code or artwork.
