from pathlib import Path
from scanner import Command
import os
from unittest.mock import patch
from scanner import scan_binaries


def test_command_has_name_and_path():
    cmd = Command(name="git", path=Path("/usr/bin/git"))
    assert cmd.name == "git"
    assert cmd.path == Path("/usr/bin/git")
    assert cmd.description == ""


def test_command_description_default():
    cmd = Command(name="curl", path=Path("/usr/bin/curl"))
    assert cmd.description == ""


def test_scan_binaries_finds_executables(tmp_path):
    fake_bin = tmp_path / "myapp"
    fake_bin.write_text("#!/bin/sh\necho hi")
    fake_bin.chmod(0o755)

    with patch("scanner.SCAN_DIRS", [tmp_path]):
        result = scan_binaries()

    assert any(c.name == "myapp" for c in result)


def test_scan_binaries_ignores_non_executable(tmp_path):
    data_file = tmp_path / "readme.txt"
    data_file.write_text("not a program")
    data_file.chmod(0o644)

    with patch("scanner.SCAN_DIRS", [tmp_path]):
        result = scan_binaries()

    assert not any(c.name == "readme.txt" for c in result)


def test_scan_binaries_deduplicates_by_name(tmp_path):
    dir1 = tmp_path / "bin1"
    dir2 = tmp_path / "bin2"
    dir1.mkdir()
    dir2.mkdir()

    for d in (dir1, dir2):
        p = d / "shared"
        p.write_text("#!/bin/sh")
        p.chmod(0o755)

    with patch("scanner.SCAN_DIRS", [dir1, dir2]):
        result = scan_binaries()

    names = [c.name for c in result]
    assert names.count("shared") == 1


def test_scan_binaries_skips_missing_dirs(tmp_path):
    nonexistent = tmp_path / "does_not_exist"

    with patch("scanner.SCAN_DIRS", [nonexistent]):
        result = scan_binaries()

    assert result == []


from scanner import filter_by_prefix


def test_filter_excludes_cross_compile_prefix():
    cmds = [Command("x86_64-linux-gnu-gcc", Path("/usr/bin/x86_64-linux-gnu-gcc"))]
    assert filter_by_prefix(cmds) == []


def test_filter_excludes_dh_prefix():
    cmds = [Command("dh_auto_build", Path("/usr/bin/dh_auto_build"))]
    assert filter_by_prefix(cmds) == []


def test_filter_excludes_systemd_prefix():
    cmds = [Command("systemd-run", Path("/usr/bin/systemd-run"))]
    assert filter_by_prefix(cmds) == []


def test_filter_keeps_user_facing_commands():
    cmds = [
        Command("git", Path("/usr/bin/git")),
        Command("curl", Path("/usr/bin/curl")),
        Command("python3", Path("/usr/bin/python3")),
    ]
    result = filter_by_prefix(cmds)
    names = [c.name for c in result]
    assert "git" in names
    assert "curl" in names


def test_filter_excludes_exact_known_internals():
    cmds = [Command("ld", Path("/usr/bin/ld"))]
    assert filter_by_prefix(cmds) == []
