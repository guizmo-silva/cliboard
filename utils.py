import shutil
import subprocess


_PKG_MGR = next((m for m in ("rpm", "dpkg", "pacman") if shutil.which(m)), None)


def _try_rpm(path: str) -> str:
    try:
        r = subprocess.run(
            ["rpm", "-qf", path, "--queryformat", "%{SUMMARY}"],
            capture_output=True, text=True, timeout=2,
        )
        out = r.stdout.strip()
        if r.returncode == 0 and out and "not owned" not in out:
            return out
    except (subprocess.TimeoutExpired, OSError):
        pass
    return ""


def _try_dpkg(path: str) -> str:
    try:
        r = subprocess.run(
            ["dpkg", "-S", path], capture_output=True, text=True, timeout=2,
        )
        if r.returncode != 0:
            return ""
        pkg = r.stdout.split(":")[0].strip()
        if not pkg:
            return ""
        info = subprocess.run(
            ["dpkg", "-s", pkg], capture_output=True, text=True, timeout=2,
        )
        for line in info.stdout.splitlines():
            if line.startswith("Description:"):
                return line.split(":", 1)[1].strip()
    except (subprocess.TimeoutExpired, OSError):
        pass
    return ""


def _try_pacman(path: str) -> str:
    try:
        r = subprocess.run(
            ["pacman", "-Qo", path], capture_output=True, text=True, timeout=2,
        )
        if r.returncode != 0:
            return ""
        # saída: "/path/to/file is owned by pkg version"
        parts = r.stdout.split()
        if len(parts) < 5:
            return ""
        pkg = parts[4]
        info = subprocess.run(
            ["pacman", "-Qi", pkg], capture_output=True, text=True, timeout=2,
        )
        for line in info.stdout.splitlines():
            if line.startswith("Description"):
                return line.split(":", 1)[1].strip()
    except (subprocess.TimeoutExpired, OSError):
        pass
    return ""


def get_pkg_description(path: str) -> str:
    if _PKG_MGR == "rpm":
        return _try_rpm(path)
    if _PKG_MGR == "dpkg":
        return _try_dpkg(path)
    if _PKG_MGR == "pacman":
        return _try_pacman(path)
    return ""


def get_man_description(name: str) -> str:
    try:
        result = subprocess.run(
            ["man", "-f", name],
            capture_output=True,
            text=True,
            timeout=2,
        )
        if result.returncode == 0 and result.stdout.strip():
            line = result.stdout.splitlines()[0]
            if " - " in line:
                return line.split(" - ", 1)[1].strip()
    except (subprocess.TimeoutExpired, OSError):
        pass
    return ""
