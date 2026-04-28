# cliboard.py
import curses
import sys
from scanner import scan_binaries, filter_commands
from ui.grid import GridView


def main(stdscr: curses.window) -> None:
    curses.curs_set(0)
    stdscr.clear()
    stdscr.addstr(0, 0, "Escaneando programas instalados...")
    stdscr.refresh()

    all_commands = filter_commands(scan_binaries())

    grid = GridView(stdscr)

    while True:
        stdscr.clear()
        grid.draw(all_commands)
        h, w = stdscr.getmaxyx()
        stdscr.addstr(h - 1, 0, "  q: sair  |  ←↑↓→: navegar")
        stdscr.refresh()

        key = stdscr.getch()
        if key == ord("q"):
            break
        elif key in (curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT):
            grid.handle_key(key, all_commands)


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        sys.exit(0)
