# ui/search.py
from __future__ import annotations
import curses
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from scanner import Command


class SearchBar:
    def __init__(self) -> None:
        self.query: str = ""
        self.active: bool = False

    def filter(self, commands: list[Command]) -> list[Command]:
        if not self.query:
            return commands
        q = self.query.lower()
        return [c for c in commands if q in c.name.lower()]

    def handle_key(self, key: int) -> bool:
        """Processa a tecla. Retorna True se a barra consumiu a tecla."""
        if key == ord("/") and not self.active:
            self.active = True
            return True
        if not self.active:
            if 32 <= key <= 126:
                self.query += chr(key)
                return True
            if key in (curses.KEY_BACKSPACE, 127, 8):
                self.query = self.query[:-1]
                return True
            if key == 27:  # Esc
                self.query = ""
                return True
            return False
        # modo ativo com /
        if key in (curses.KEY_BACKSPACE, 127, 8):
            self.query = self.query[:-1]
            if not self.query:
                self.active = False
        elif key == 27:  # Esc
            self.query = ""
            self.active = False
        elif 32 <= key <= 126:
            self.query += chr(key)
        return True

    def draw(self, win: "curses.window") -> None:
        h, w = win.getmaxyx()
        y = h - 1
        if self.query:
            label = f" / {self.query}_"
        else:
            label = "  q: sair  |  ←↑↓→: navegar  |  /: buscar"
        try:
            win.addstr(y, 0, label[:w - 1].ljust(w - 1))
        except curses.error:
            pass
