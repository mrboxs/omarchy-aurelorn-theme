# Aurelorn compatibility

[Installation](README.md#install) · [Optional integrations](README.md#setup-guides) · [Switch back](README.md#switch-back)

Tested on 28 December 2026 with Omarchy 4.6.3-1, Hyprland 0.57.2 and the Lua configuration. The base theme came from the public GitHub checkout at `30bd22a`. The optional integrations included the local fixes for Desktop Identity and Zen described below.

## Installation and updates

A fresh HTTPS install selected `aurelorn`, displayed **The Dusk Gate** first and registered the preview in Omarchy’s theme picker. The Git pack was 55.71 MiB. The checkout contained all nine 3840 × 2160 wallpapers and the intro, with no dependency on a separate design directory.

| Action | Observed behavior |
| --- | --- |
| Reinstall from the same URL | Omarchy replaced the checkout, including a test file inside it. Personal files in the separate wallpaper and template directories survived. A saved wallpaper selection took precedence. |
| Update a previous checkout | `omarchy theme update` pulled the next revision. An unrelated palette edit and an untracked file survived. `omarchy theme refresh` applied the edited palette. |
| Update with a conflicting file | Git stopped before overwriting the local file. Move or commit the conflicting work before retrying. |

`omarchy theme update` visits each installed theme with a Git directory. It skips symlinks and linked worktrees. Check the output for each theme. An update to the checkout does not reinstall the optional integrations.

## Desktop and displays

Hyprland and Omarchy Shell ran inside a separate Wayland session with a temporary home, private process namespace and isolated D-Bus. These were virtual outputs. The display checks covered the bar, menu, dock and High Gate screensaver. The two-output check covered background, bar, dock and screensaver placement on both screens.

| Output | Scale | Logical size |
| --- | --- | --- |
| 1366 × 768 | 100% | 1366 × 768 |
| 1920 × 1080 | 100% | 1920 × 1080 |
| 2560 × 1440 | 100% and 125% | 2560 × 1440 and 2048 × 1152 |
| 3840 × 2160 | 150% and 200% | 2560 × 1440 and 1920 × 1080 |
| 3440 × 1440 | 100% | 3440 × 1440 |
| 1920 × 1080 plus 2560 × 1440 | 100% plus 125% | 1920 × 1080 plus 2048 × 1152 |

The active border used Antique Gold and the inactive border used Muted Teal. The menu and a notification with a custom icon rendered in the running shell. All nine wallpapers cycled back to the starting image. OWE played the four-second intro and returned to the still image.

### Terminal contrast

The lowest measured contrast for Warm Ivory was **11.55:1**. The test sampled the central area of an empty Foot window over every wallpaper at 1366 × 768 and 3840 × 2160. Each row gives the lowest ratio between the specified text color and the brightest sampled background pixel across nine scenes. The calculation uses relative luminance in sRGB and excludes antialiasing at glyph edges.

| Foot background | Warm Ivory | Antique Gold | Comments | Burnt Copper |
| --- | ---: | ---: | ---: | ---: |
| 94% opacity, blur off | 11.55:1 | 6.60:1 | 4.93:1 | 4.47:1 |
| 90% opacity, blur on | 11.67:1 | 6.67:1 | 4.98:1 | 4.52:1 |

Burnt Copper reached 4.47:1 over **Path of Roots** without blur. For small orange text, use `bright_orange` or choose an opaque window. The default palette is unchanged.

## Optional integrations

| Area | What was exercised |
| --- | --- |
| [Desktop Identity](extras/identity/README.md) | Xcursor and Hyprcursor loaded 28 designs, 136 aliases and the blank cursor at 24, 32 and 48 px. All 1,131 frames matched across loaders, including hotspots and timing. All 182 Papercraft SVGs rendered. |
| [Lock screen](extras/README.md#lock-screen) | The High Gate rendered at 1366 × 768. A disposable local account unlocked the nested session through Omarchy’s PAM configuration with animations on and off. The plugin’s authentication service matched the installed service byte for byte. Disabling the plugin restored the built-in lock. |
| Apps and workspaces | The Apps search and pins ran in an offscreen shell. A Shibumi V1 fixture covered Roman I–X, decimal fallback and urgent indicators. A fresh profile can now use Omarchy’s packaged shell defaults. Rerunning setup picks up a newly added numeric Shibumi widget. |
| [Cinematic Motion](extras/motion/README.md) | Seven animation rules loaded. Two Foot windows tiled and resized. Background opacity was 94% without blur and 90% with the tested blur settings. Disabling animations suppressed intro resolution and produced three pixel-identical screensaver captures over seven seconds. Pointer movement and Escape each dismissed the saver. |
| [Fastfetch](extras/README.md#fastfetch) and [terminal tools](extras/terminal/README.md) | Fastfetch ran at 29–120 columns, including ASCII and no-color modes. Starship, tmux, LazyGit, btop, Herdr and FZF ran in isolated terminals. FZF showed previews at 90 columns and hid them at 89. Herdr reloaded its theme in a live split session. |
| Editors | Neovim 0.12.6 loaded Aether, Snacks and the Lua and TypeScript parsers. VS Code 1.151.1 rendered seven TypeScript token categories, including a blue function at weight 700 and italic comments. |
| [Applications](extras/applications/README.md) | Native Zen 1.28b, Chromium 159, Obsidian 1.15.1, GTK 3/4 and Qt 6.12.1 ran with disposable profiles or widget probes. Zen Compact Mode showed one panel on hover. On a light desktop, the New Tab contrast improved from 1.27:1 to 8.36:1 and the floating address placeholder from 1.21:1 to 6.11:1. |
| Spotify and Discord | Offline browser fixtures covered Spicetify and Vesktop CSS. Live accounts, media playback and client updates remain untested. |

## Performance on Intel HD Graphics 5500

These short runs used an Intel Core i3-5005U and the i915 driver. Each row covers the indicated test interval. CPU is a percentage of one logical core. GPU is the sum of render-engine time for distinct i915 clients divided by elapsed time. Memory is the mean proportional set size (PSS) of the sampled processes.

| Scenario | Sample | CPU | GPU render | Mean PSS |
| --- | ---: | ---: | ---: | ---: |
| 1366 × 768, idle desktop | 7.3 s | 0.1% | 0.0% | 250 MiB |
| 1366 × 768, intro startup, playback and return to still | 10.3 s | 33.3% | 24.8% | 351 MiB |
| 1366 × 768, 12 workspace switches with blur | 8.0 s | 12.3% | 12.0% | 337 MiB |
| 1366 × 768, animated screensaver | 13.3 s | 23.8% | 4.5% | 352 MiB |
| 1920 × 1080, idle Foot without blur | 7.3 s | 0.0% | 0.0% | 291 MiB |
| 1920 × 1080, idle Foot with blur | 7.0 s | 0.1% | 0.0% | 289 MiB |
| 1920 × 1080, 12 workspace switches without blur | 8.2 s | 8.9% | 10.4% | 288 MiB |
| 1920 × 1080, 12 workspace switches with blur | 8.4 s | 10.8% | 16.1% | 289 MiB |
| 1920 × 1080, animated screensaver | 13.1 s | 17.7% | 4.9% | 394 MiB |
| 1920 × 1080, reduced-motion screensaver | 7.3 s | 0.4% | 0.1% | 390 MiB |

Sampling included Hyprland, Quickshell, Foot and OWE processes when present, including the parked wallpaper renderer. The figures include the desktop itself. They exclude the parent compositor and other applications. Quickshell used the Qt Quick software backend. Hyprland rendered on Intel. Blur used size 4, two passes and brightness 0.75. The GeForce 920M, physical monitor connections, cold boot and fingerprint authentication were outside this run.

## Switching and recovery

The test profile started on Tokyo Night, switched to Aurelorn, installed the extras, switched back to Tokyo Night and returned to Aurelorn. After restarting the isolated session and running the post-boot hooks, it switched back to Tokyo Night for removal. The six original files for Bash, tmux, Fastfetch, GTK 3, GTK 4 and Hyprland matched their original bytes. Shell settings matched the original JSON. No active Aurelorn hooks, broken configuration links or Aurelorn animation rules remained.

1. Switch to another theme while the hooks are still installed. Allow the intro and background work to finish. Check the theme name with `omarchy theme current`.
2. Follow the [removal instructions for the integrations you installed](README.md#setup-guides). Disable the optional lock plugin while unlocked and check `omarchy-shell lock status` for `passwordPam`.
3. Keep the backup directories until you have checked your settings. Disabling the lock plugin and removing the Fastfetch hook leave their inactive files in `~/.config/omarchy/plugins/aurelorn.lock/` and `~/.config/omarchy/aurelorn/fastfetch/`. The base theme stays installed.

The nested compositor’s configuration checker occasionally exited on SIGSEGV before reporting a result. The motion installer retries this specific interruption once. A failed check stops installation or removal before any profile files change. The browser policy writer was redirected to the test profile. The host’s system policy and boot files were left untouched.

