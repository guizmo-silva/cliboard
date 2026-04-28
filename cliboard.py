# cliboard.py
import curses
import sys
from scanner import scan_binaries, filter_commands
from ui.grid import GridView
from ui.search import SearchBar


def main(stdscr: curses.window) -> None:
    curses.curs_set(0)
    stdscr.clear()
    stdscr.addstr(0, 0, "Escaneando programas instalados...")
    stdscr.refresh()

    all_commands = filter_commands(scan_binaries())

    grid = GridView(stdscr)
    search = SearchBar()

    while True:
        filtered = search.filter(all_commands)
        grid.clamp_cursor(len(filtered))

        stdscr.clear()
        grid.draw(filtered)
        search.draw(stdscr)
        stdscr.refresh()

        key = stdscr.getch()

        if key == ord("q") and not search.active and not search.query:
            break

        if key in (curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT):
            grid.handle_key(key, filtered)
        else:
            consumed = search.handle_key(key)
            if consumed:
                grid.cursor = 0


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        sys.exit(0)
