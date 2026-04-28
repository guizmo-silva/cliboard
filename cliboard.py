# cliboard.py
import curses
import sys
from scanner import scan_binaries, filter_commands


def main(stdscr: curses.window) -> None:
    curses.curs_set(0)
    stdscr.clear()
    stdscr.addstr(0, 0, "Escaneando programas instalados...")
    stdscr.refresh()

    commands = filter_commands(scan_binaries())

    if not commands:
        stdscr.clear()
        stdscr.addstr(0, 0, "Nenhum programa encontrado. Pressione qualquer tecla para sair.")
        stdscr.getch()
        return

    stdscr.clear()
    stdscr.addstr(0, 0, f"{len(commands)} programas encontrados. Pressione q para sair.")
    stdscr.refresh()

    while True:
        key = stdscr.getch()
        if key == ord("q"):
            break


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        sys.exit(0)
