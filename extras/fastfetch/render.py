#!/usr/bin/env python3
"""Render Omarchy's live Fastfetch data as the three chapters of Aurelorn."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tomllib
import unicodedata

HOME = Path.home()
HERE = Path(__file__).resolve().parent
ASSETS = HERE if (HERE / "colors.toml").is_file() else HERE.parent.parent
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
SWATCHES = ("bright_foreground", "foreground", "cyan", "magenta", "blue", "yellow", "green", "red")


def output(*argv, data=None):
    return subprocess.run(argv, input=data, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, timeout=8).stdout.strip()


def terminal_size():
    # Fastfetch captures the command's stdout and stderr in pipes.
    try:
        size = os.get_terminal_size(0)
        if size.columns:
            return size
    except OSError:
        pass
    return int(os.getenv("COLUMNS") or 110), int(os.getenv("LINES") or 32)


def time_modules():
    # Keep the user's install date and localized Omarchy commands private and live.
    # Standard Omarchy files are JSON with a .jsonc extension.
    commands = {}
    profile_dir = HOME / ".config/fastfetch"
    original = profile_dir / ".pre-aurelorn.jsonc"
    if not original.exists():
        original = profile_dir / "config.jsonc"
    for path in (Path("/etc/fastfetch/config.jsonc"), original):
        try:
            profile = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        if not isinstance(profile, dict):
            continue
        for module in profile.get("modules", []):
            if isinstance(module, dict) and module.get("type") == "command":
                for key in ("OS Age", "Uptime", "Update"):
                    if str(module.get("key", "")).endswith(key) and module.get("text"):
                        commands[key] = module["text"]
    return [dict(type="command", key=k, text=commands[k])
            for k in ("OS Age", "Uptime", "Update") if k in commands]


def font_fallback():
    # The terminalfont module may be empty when nested under About.
    font = output("omarchy-font-current")
    terminal = output("omarchy-default-terminal")
    patterns = {
        "foot": ("foot/foot.ini", r"^font=.*?:size=([\d.]+)"),
        "ghostty": ("ghostty/config", r"^font-size\s*=\s*([\d.]+)"),
        "alacritty": ("alacritty/alacritty.toml", r"^size\s*=\s*([\d.]+)"),
        "kitty": ("kitty/kitty.conf", r"^font_size\s+([\d.]+)"),
    }
    if terminal in patterns:
        filename, regex = patterns[terminal]
        path = HOME / ".config" / filename
        if path.is_file():
            match = re.search(regex, path.read_text(), re.MULTILINE)
            if match:
                font += f" ({match[1]}pt)"
    return font


def chapters():
    def command(key, text):
        return dict(type="command", key=key, text=text)

    modules = [
        dict(type="host", key="PC"),
        command("CPU", "omarchy-branding-about-cpu name"),
        command("Details", "omarchy-branding-about-cpu details"),
        dict(type="gpu", key="GPU {index}", detectionMethod="pci", format="{name}"),
        dict(type="display", key="Display"), dict(type="disk", key="Disk"),
        dict(type="memory", key="Memory"),
        command("OS", "omarchy-version | sed 's/^/Omarchy /'"),
        command("Branch", "omarchy-version-branch"), command("Channel", "omarchy-version-channel"),
        dict(type="title", key="Host", format="{host-name}"), dict(type="kernel", key="Kernel"),
        dict(type="wm", key="WM"), dict(type="de", key="DE"),
        dict(type="packages", key="Packages"), dict(type="wmtheme", key="WM theme"),
        command("Theme", "omarchy-theme-current"), dict(type="terminalfont", key="Font"),
        *time_modules(),
    ]
    # An explicit data-only config prevents the outer command module recursing.
    config = {"display": {"separator": "\t"}, "modules": modules}
    raw = output("fastfetch", "--config", "-", "--logo", "none", "--pipe", "true",
                 data=json.dumps(config))
    hardware, software, times = [], [], []
    for row in ANSI.sub("", raw).splitlines():
        key, _, value = row.partition("\t")
        value = "".join(c for c in value if c.isprintable()).strip()
        if not value:
            continue
        if key in ("OS Age", "Uptime", "Update"):
            times.append((key, value))
        elif key in ("PC", "CPU", "Details", "Display", "Memory", "Disk") or key.startswith("GPU"):
            hardware.append(("" if key == "Details" else key, value))
        else:
            software.append((key, value))
    if not any(k == "Font" for k, _ in software):
        software.append(("Font", font_fallback()))
    return [("I", "HARDWARE", hardware), ("II", "SOFTWARE", software),
            ("III", "AGE / UPTIME / UPDATE", times)]


def cells(text):
    return sum(0 if unicodedata.combining(c) else 2 if unicodedata.east_asian_width(c) in "FW" else 1
               for c in text)


def wrap(text, width):
    # Keep measurements such as "1.90 GHz" together.
    text = re.sub(r"(?<=\d) (?=(?:[KMGT]?i?B|[GM]?Hz|days?|hours?|minutes?)\b)", "\u00a0", text)
    line = ""
    for word in text.split(" "):
        if line and cells(line + " " + word) > width:
            yield line.replace("\u00a0", " ")
            line = ""
        for char in (" " if line else "") + word:
            if cells(line + char) > width:
                yield line.replace("\u00a0", " ")
                line = ""
            line += char
    if line:
        yield line.replace("\u00a0", " ")


def render(data, columns, height, color=True, ascii_only=False):
    palette = tomllib.loads((ASSETS / "colors.toml").read_text())
    art = (ASSETS / "about.txt").read_text().splitlines()
    wide = columns >= 110
    width = 54 if columns >= 54 else max(1, columns - 1)
    stroke, gem, stem, dot, sample = ("-", "<>", "|", ":", "*") if ascii_only else ("─", "◇", "│", "·", "●")

    def paint(text, role):
        if not color:
            return text
        rgb = bytes.fromhex(palette[role][1:])
        return f"\033[38;2;{rgb[0]};{rgb[1]};{rgb[2]}m{text}\033[0m"

    def rule(title):
        middle = f" {gem} {title} {gem} " if title else f" {gem} "
        if len(middle) > width:
            return paint(title[:width].center(width), "accent")
        left = (width - len(middle)) // 2
        return (paint(stroke * left, "hyprland_inactive_border") + paint(middle, "accent")
                + paint(stroke * (width - left - len(middle)), "hyprland_inactive_border"))

    name = "A U R E L O R N" if width >= 15 else "AURELORN"
    lines = [] if wide else [paint(name[:width].center(width), "accent")]
    for numeral, title, rows in data:
        if not rows:
            continue
        if lines and height >= 29:
            lines.append("")
        heading = f"{numeral}  {title}"
        if len(heading) > width:
            heading = f"{numeral}  TIME" if numeral == "III" else title
        lines.append(rule(heading))
        for label, value in rows:
            key = paint(stem, "hyprland_inactive_border") + paint(f" {label:<8}", "light_foreground")
            key += paint(f" {dot} " if label else "   ", "accent")
            indent = 13
            if width < 27:
                if label:
                    lines.append(paint(label[:width], "light_foreground"))
                indent = min(2, width - 1)
                key = " " * indent
            chunks = list(wrap(value, width - indent))
            for i, chunk in enumerate(chunks):
                prefix = key if i == 0 else " " * indent
                lines.append(prefix + paint(chunk, "foreground"))
            if label == "Theme" and width - indent >= len(SWATCHES):
                chips = "".join(paint(sample, tone) for tone in SWATCHES)
                if cells(chunks[-1]) + 10 <= width - indent:
                    lines[-1] += "  " + chips
                else:
                    lines.append(" " * indent + chips)
        if height >= 27:
            lines.append(rule(""))

    count = max(len(lines), len(art) if wide else 0)
    start = (count - len(art)) // 2
    top = min(2, max(0, (height - count - 1) // 2))
    result = [""] * top
    for i in range(count):
        content = lines[i] if i < len(lines) else ""
        if wide:
            j = i - start
            logo = art[j] if 0 <= j < len(art) else ""
            tone = "foreground" if j == len(art) - 1 else "accent"
            content = "  " + paint(logo.ljust(44), tone) + "      " + content
        elif columns >= 56:
            content = "  " + content
        result.append(content)
    return "\n".join(result)


if __name__ == "__main__":
    plain = os.getenv("TERM") == "dumb"
    ascii_only = plain or os.getenv("AURELORN_ASCII") == "1" or not sys.stdout.encoding.lower().startswith("utf")
    print(render(chapters(), *terminal_size(), color=not plain and "NO_COLOR" not in os.environ,
                 ascii_only=ascii_only))
