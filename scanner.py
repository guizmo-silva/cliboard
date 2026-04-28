import os
from dataclasses import dataclass
from pathlib import Path

from utils import get_man_description


@dataclass
class Command:
    name: str
    path: Path
    description: str = ""


SCAN_DIRS = [
    Path.home() / ".local/bin",
    Path("/usr/local/bin"),
    Path("/usr/bin"),
]


def scan_binaries() -> list[Command]:
    seen: set[str] = set()
    commands: list[Command] = []
    for dir_path in SCAN_DIRS:
        if not dir_path.exists():
            continue
        try:
            entries = sorted(dir_path.iterdir())
        except PermissionError:
            continue
        for p in entries:
            if p.name in seen:
                continue
            if p.is_file() and os.access(p, os.X_OK):
                seen.add(p.name)
                commands.append(Command(name=p.name, path=p))
    return commands


EXCLUDED_PREFIXES: tuple[str, ...] = (
    "x86_64-", "aarch64-", "arm-", "i686-", "i386-",  # cross-compile
    "dh_",                                               # debhelper
    "systemd-",                                          # systemd internals
    "dbus-",                                             # dbus internals
    "gtk-update-", "gdk-", "gdbus",                     # GTK internals
    "glib-", "gio-",                                    # GLib internals
    "llvm-", "clang-",                                  # versioned llvm tools
    "python3.",                                          # python3.11, python3.12...
    "perl5.", "pod2",                                   # perl internals
    "pkg-config-",                                      # pkg-config variants
)

EXCLUDED_EXACT: frozenset[str] = frozenset({
    "ld", "as", "ar", "nm", "objdump", "objcopy",      # binutils
    "strip", "strings", "size", "ranlib", "addr2line",
    "ld.bfd", "ld.gold",
})


def filter_by_prefix(commands: list[Command]) -> list[Command]:
    result = []
    for cmd in commands:
        if cmd.name in EXCLUDED_EXACT:
            continue
        if any(cmd.name.startswith(p) for p in EXCLUDED_PREFIXES):
            continue
        result.append(cmd)
    return result


def filter_commands(commands: list[Command]) -> list[Command]:
    candidates = filter_by_prefix(commands)
    result = []
    for cmd in candidates:
        desc = get_man_description(cmd.name)
        if desc:
            cmd.description = desc
            result.append(cmd)
    return result
