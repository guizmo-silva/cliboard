import os
from dataclasses import dataclass
from pathlib import Path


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
        for p in sorted(dir_path.iterdir()):
            if p.name in seen:
                continue
            if p.is_file() and os.access(p, os.X_OK):
                seen.add(p.name)
                commands.append(Command(name=p.name, path=p))
    return commands
