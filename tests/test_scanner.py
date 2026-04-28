from pathlib import Path
from scanner import Command


def test_command_has_name_and_path():
    cmd = Command(name="git", path=Path("/usr/bin/git"))
    assert cmd.name == "git"
    assert cmd.path == Path("/usr/bin/git")
    assert cmd.description == ""


def test_command_description_default():
    cmd = Command(name="curl", path=Path("/usr/bin/curl"))
    assert cmd.description == ""
