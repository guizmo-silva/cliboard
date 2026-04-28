# ui/detail.py
import curses
from scanner import Command
from utils import get_help_output


class DetailView:
    def __init__(self, stdscr: "curses.window", command: Command) -> None:
        self.stdscr = stdscr
        self.command = command
        self.scroll: int = 0

    def run(self) -> None:
        output = get_help_output(self.command.name)
        lines = output.splitlines()

        while True:
            self._draw(lines)
            key = self.stdscr.getch()
            if key in (ord("q"), 27, curses.KEY_BACKSPACE):
                break
            elif key in (curses.KEY_DOWN, ord("j")):
                self.scroll = min(self.scroll + 1, max(0, len(lines) - 1))
            elif key in (curses.KEY_UP, ord("k")):
                self.scroll = max(self.scroll - 1, 0)

    def _draw(self, lines: list[str]) -> None:
        self.stdscr.clear()
        h, w = self.stdscr.getmaxyx()
        header = f"  {self.command.name} --help  (q/Esc: voltar  ↑↓/jk: rolar)"
        try:
            self.stdscr.addstr(0, 0, header[:w - 1], curses.A_REVERSE)
        except curses.error:
            pass

        visible = lines[self.scroll : self.scroll + h - 2]
        for row, line in enumerate(visible, start=1):
            try:
                self.stdscr.addstr(row, 0, line[:w - 1])
            except curses.error:
                pass

        self.stdscr.refresh()
