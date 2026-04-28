import subprocess


def get_man_description(name: str) -> str:
    """
    Fetch the short description of a command from its man page.

    Uses `man -f <name>` to get the one-line description.
    Returns empty string if the command has no man page or if the call fails.

    Args:
        name: Command name

    Returns:
        Short description (text after the " - "), or empty string
    """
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
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return ""


def get_help_output(name: str) -> str:
    """
    Fetch the full help output of a command.

    Tries `<cmd> --help` and falls back to stderr if needed.
    Returns a friendly message if the command has no help or if the call fails.

    Args:
        name: Command name

    Returns:
        Full help output or error message
    """
    try:
        result = subprocess.run(
            [name, "--help"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        output = result.stdout or result.stderr
        return output.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError, PermissionError):
        pass
    return f"(Sem ajuda disponível para '{name}')"
