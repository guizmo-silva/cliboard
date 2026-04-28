from pathlib import Path
from scanner import Command
from ui.grid import GridLayout, calculate_layout


def _cmds(names: list[str]) -> list[Command]:
    return [Command(name=n, path=Path(f"/usr/bin/{n}")) for n in names]


def test_calculate_layout_single_command():
    layout = calculate_layout(_cmds(["git"]), term_width=80)
    assert layout.cols >= 1
    assert layout.button_width >= len("git") + 4


def test_calculate_layout_fills_terminal_width():
    cmds = _cmds(["a", "b", "c", "d", "e", "f", "g", "h"])
    layout = calculate_layout(cmds, term_width=80)
    # total occupied width should not exceed term_width
    total = layout.cols * (layout.button_width + 1)
    assert total <= 80 + 1  # +1 tolerance for no trailing space


def test_calculate_layout_adapts_to_narrow_terminal():
    cmds = _cmds(["git", "curl", "wget"])
    layout_wide = calculate_layout(cmds, term_width=120)
    layout_narrow = calculate_layout(cmds, term_width=40)
    assert layout_narrow.cols <= layout_wide.cols


def test_calculate_layout_button_width_capped():
    long_name = "a" * 40
    layout = calculate_layout(_cmds([long_name]), term_width=80)
    assert layout.button_width <= 26  # cap at 22 chars visible + 4 (2 borders + 2 padding)


def test_calculate_layout_empty_list():
    layout = calculate_layout([], term_width=80)
    assert layout.cols >= 1
    assert layout.button_width >= 8
