import os
import shutil
from dataclasses import dataclass
from pathlib import Path

from utils import get_man_description, get_pkg_description


@dataclass
class Command:
    name: str
    path: Path
    description: str = ""


SCAN_DIRS = [
    Path.home() / ".local/bin",
    Path.home() / "go" / "bin",
    Path.home() / ".cargo" / "bin",
    Path.home() / ".npm" / "bin",
    Path("/usr/local/bin"),
]

PINS_FILE = Path.home() / ".config" / "cliboard" / "pins.txt"


def load_pins() -> list[str]:
    if not PINS_FILE.exists():
        return []
    try:
        lines = PINS_FILE.read_text().splitlines()
        return [s for l in lines if (s := l.strip()) and not s.startswith("#")]
    except OSError:
        return []


def scan_binaries() -> list[Command]:
    seen: set[str] = set()
    commands: list[Command] = []

    for dir_path in SCAN_DIRS:
        if not dir_path.exists():
            continue
        try:
            entries = dir_path.iterdir()
        except PermissionError:
            continue
        for p in entries:
            if p.name in seen:
                continue
            if p.is_file() and os.access(p, os.X_OK):
                seen.add(p.name)
                commands.append(Command(name=p.name, path=p))

    for name in load_pins():
        if name in seen:
            continue
        found = shutil.which(name)
        if found:
            seen.add(name)
            commands.append(Command(name=name, path=Path(found)))

    return sorted(commands, key=lambda c: c.name.lower())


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
    "cliboard",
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


def filter_commands(commands: list[Command], progress_cb=None) -> list[Command]:
    candidates = filter_by_prefix(commands)
    total = len(candidates)
    for i, cmd in enumerate(candidates):
        if progress_cb:
            progress_cb(i + 1, total)
        cmd.description = get_man_description(cmd.name) or get_pkg_description(str(cmd.path))
    return candidates
