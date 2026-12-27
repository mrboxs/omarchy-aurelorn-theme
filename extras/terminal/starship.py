#!/usr/bin/env python3
"""Build Aurelorn profiles without editing the user's Starship configuration."""
import copy
import json
import os
from pathlib import Path
import sys
import tempfile
import tomllib

GOLD = "#C5A167"
GREEN = "#97B47E"
RED = "#F19887"
SAGE = "#96ADA0"
YELLOW = "#DDBD70"
IVORY = "#E0DBCB"
TEAL = "#527773"
PROFILES = ("starship.toml", "starship-compact.toml", "starship-ascii.toml")


def profile(source, compact=False, ascii_only=False):
    """Retain enabled modules, private custom commands, palettes and font symbols."""
    config = copy.deepcopy(source)
    # $all expands remaining modules once. Keep the result immediately above input.
    config["format"] = (
        "$directory$git_branch$git_commit$git_state$git_status"
        "$all$cmd_duration$status$character"
    )
    directory = config.setdefault("directory", {})
    diamond = "" if compact else f"[◆]({GOLD}) "
    directory.update(
        format=diamond + "[$path]($style)[$read_only]($read_only_style) ",
        style="bold " + IVORY, read_only_style=RED,
        truncation_length=1 if compact else 2, truncate_to_repo=False,
        truncation_symbol=".../" if ascii_only else "…/",
    )
    branch = config.setdefault("git_branch", {})
    branch.setdefault("symbol", " ")
    rule = "" if compact else f"[──]({TEAL}) [$symbol]({GOLD})"
    branch.update(
        format=rule + "[$branch(:$remote_branch)]($style) ", style=GREEN,
        truncation_length=6 if compact else 12,
        truncation_symbol="." if ascii_only else "…",
    )
    git = config.setdefault("git_status", {})
    git.update(
        format="([$staged$modified$untracked$deleted$conflicted$stashed"
               "$renamed$typechanged$ahead_behind]($style) )",
        style=YELLOW, staged=f"[+$count]({GREEN})", modified=f" [~$count]({YELLOW})",
        untracked=f" [?$count]({SAGE})", deleted=f" [-$count]({RED})",
        conflicted=f" [!$count](bold {RED})",
    )
    # Leave custom formats intact. Trim the stock "via"/"is" prefixes so there
    # is room for the result even in a repo with several active runtimes.
    for module in ("bun", "golang", "java", "lua", "nodejs", "python", "ruby", "rust"):
        options = config.setdefault(module, {})
        suffix = "($virtualenv )" if module == "python" else ""
        options.setdefault("format", "[$symbol($version )" + suffix + "]($style)")
        options.setdefault("version_format", "${major}" if compact else "${major}.${minor}")
    package = config.setdefault("package", {})
    package.setdefault("format", "[$symbol]($style)" if compact else "[$symbol$version]($style) ")
    package.setdefault("style", SAGE)
    config.setdefault("cmd_duration", {}).update(format="[$duration]($style) ", style=SAGE)
    config.setdefault("status", {}).update(
        disabled=False, format="[$symbol$status]($style)", style="bold " + RED,
        symbol="x " if ascii_only else "× ", success_symbol="",
    )
    # Put the break in character, so success is a green check, without a trailing 0.
    config.setdefault("line_break", {})["disabled"] = True
    sword = ">" if ascii_only else "󰓥"
    check = "ok" if ascii_only else "✓"
    back = "<" if ascii_only else "❮"
    config.setdefault("character", {}).update(
        disabled=False, format="$symbol ",
        success_symbol=f"[{check}]({GREEN})\n[{sword}]({GOLD})",
        error_symbol=f"\n[{sword}]({RED})",
        vimcmd_symbol=f"\n[{back}]({YELLOW})",
        vimcmd_visual_symbol=f"\n[{back} V](#72B4A8)",
        vimcmd_replace_symbol=f"\n[{back} R](#D9ADCA)",
        vimcmd_replace_one_symbol=f"\n[{back} r](#D9ADCA)",
    )
    if ascii_only:
        directory["read_only"] = " ro"
    return config


def literal(value):
    """Inline TOML preserves dotted names, nested palettes and arrays of tables."""
    if isinstance(value, dict):
        return "{ " + ", ".join(f"{literal(k)} = {literal(v)}" for k, v in value.items()) + " }"
    if isinstance(value, list):
        return "[" + ", ".join(map(literal, value)) + "]"
    if isinstance(value, (str, bool)):
        return json.dumps(value, ensure_ascii=False).replace("\x7f", "\\u007f")
    return str(value)


def generate(directory):
    directory = directory.resolve()
    default = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "starship.toml"
    inherited = os.environ.get("AURELORN_BASE_STARSHIP", os.environ.get("STARSHIP_CONFIG"))
    source = Path(inherited or default).expanduser()
    # A theme switch may be triggered from a shell already using one of our profiles.
    if source.resolve() in (directory / name for name in PROFILES):
        source = default
    original = tomllib.loads(source.read_text()) if source.is_file() else {}
    for name in PROFILES:
        cfg = profile(original, compact=name != PROFILES[0], ascii_only=name == PROFILES[2])
        result = "".join(f"{literal(key)} = {literal(v)}\n" for key, v in cfg.items())
        tomllib.loads(result)
        with tempfile.NamedTemporaryFile(mode="w", dir=directory, delete=False) as tmp:
            tmp.write(result)
        os.replace(tmp.name, directory / name)


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
