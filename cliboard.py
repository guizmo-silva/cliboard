#!/usr/bin/env python3
__version__ = "0.5.0"

import curses
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))

from i18n import t
from scanner import scan_binaries, filter_commands, PINS_FILE
from ui.grid import GridView
from ui.search import SearchBar


def _find_editor() -> str | None:
    for editor in ("nano", "vim", "neovim", "vi"):
        if shutil.which(editor):
            return editor
    return None


def _open_pins_editor(stdscr: curses.window) -> None:
    editor = _find_editor()
    if not editor:
        return

    PINS_FILE.parent.mkdir(parents=True, exist_ok=True)
    PINS_FILE.touch(exist_ok=True)

    curses.endwin()
    subprocess.run([editor, str(PINS_FILE)])
    stdscr.clear()
    stdscr.refresh()


def _draw_loading(stdscr: curses.window, current: int, total: int) -> None:
    h, w = stdscr.getmaxyx()
    bar_w = max(10, min(40, w - 6))
    filled = round(bar_w * current / total) if total > 0 else 0
    bar = "█" * filled + "░" * (bar_w - filled)
    line1 = t("loading", current=current, total=total)
    percent = f"{round(100 * current / total)}%" if total > 0 else "0%"
    line2 = f"{bar}  {percent}"
    y = h // 2 - 1
    stdscr.clear()
    try:
        stdscr.addstr(y,     max(0, (w - len(line1)) // 2), line1)
        stdscr.addstr(y + 1, max(0, (w - len(line2)) // 2), line2)
    except curses.error:
        pass
    stdscr.refresh()


def _load_commands(stdscr: curses.window) -> list:
    return filter_commands(
        scan_binaries(),
        progress_cb=lambda cur, tot: _draw_loading(stdscr, cur, tot),
    )


def main(stdscr: curses.window) -> str | None:
    curses.curs_set(0)
    h, w = stdscr.getmaxyx()
    msg = t("scanning")
    stdscr.clear()
    try:
        stdscr.addstr(h // 2, max(0, (w - len(msg)) // 2), msg)
    except curses.error:
        pass
    stdscr.refresh()

    all_commands = _load_commands(stdscr)

    grid = GridView(stdscr)
    search = SearchBar()

    while True:
        filtered = search.filter(all_commands)
        grid.clamp_cursor(len(filtered))
        selected = grid.selected(filtered)

        stdscr.clear()
        grid.draw(filtered, reserved_bottom=3)

        h, w = stdscr.getmaxyx()
        if selected and selected.description:
            desc_line = f"  {selected.name}: {selected.description}"
            try:
                stdscr.addstr(h - 2, 0, desc_line[:w - 1])
            except curses.error:
                pass

        search.draw(stdscr)
        stdscr.refresh()

        key = stdscr.getch()

        if (key == ord("q") or key == 27) and not search.active and not search.query:
            break
        elif key == ord("p") and not search.active and not search.query:
            _open_pins_editor(stdscr)
            all_commands = _load_commands(stdscr)
            grid.clamp_cursor(len(all_commands))
        elif key == ord("h") and not search.active and not search.query:
            if selected:
                return selected.name + " --help"
        elif key in (curses.KEY_ENTER, 10, 13):
            if selected:
                return selected.name
        elif key in (curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT):
            grid.handle_key(key, filtered)
        else:
            consumed = search.handle_key(key)
            if consumed:
                grid.cursor = 0

    return None


def run_curses() -> str | None:
    with open("/dev/tty", "r+b", buffering=0) as tty:
        saved_stdin = os.dup(sys.stdin.fileno())
        saved_stdout = os.dup(sys.stdout.fileno())
        os.dup2(tty.fileno(), sys.stdin.fileno())
        os.dup2(tty.fileno(), sys.stdout.fileno())
        try:
            result = curses.wrapper(main)
        finally:
            os.dup2(saved_stdin, sys.stdin.fileno())
            os.dup2(saved_stdout, sys.stdout.fileno())
            os.close(saved_stdin)
            os.close(saved_stdout)
    return result


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("--version", "-V"):
        print(f"cliboard {__version__}")
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] in ("--help", "-h"):
        print(t("help"), end="")
        sys.exit(0)

    try:
        selected_cmd = run_curses()
    except KeyboardInterrupt:
        selected_cmd = None

    if selected_cmd:
        sys.stdout.write(selected_cmd)
        sys.stdout.flush()
