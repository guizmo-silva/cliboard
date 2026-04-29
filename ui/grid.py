import curses
from dataclasses import dataclass
from scanner import Command

BUTTON_HEIGHT = 3
BUTTON_MIN_WIDTH = 8
BUTTON_MAX_VISIBLE = 22  # max chars for command name inside button
COL_GAP = 1              # espaço entre colunas
HEADER = "C L I B O A R D"
HEADER_HEIGHT = 3        # linha em branco + título + linha em branco


@dataclass
class GridLayout:
    cols: int
    button_width: int
    button_height: int = BUTTON_HEIGHT


def calculate_layout(commands: list[Command], term_width: int) -> GridLayout:
    if not commands:
        return GridLayout(cols=1, button_width=BUTTON_MIN_WIDTH + 2)
    max_name = max(len(c.name) for c in commands)
    visible = min(max_name, BUTTON_MAX_VISIBLE)
    button_width = max(visible + 4, BUTTON_MIN_WIDTH)  # +4: 2 border + 2 padding
    cols = max(1, (term_width + COL_GAP) // (button_width + COL_GAP))
    return GridLayout(cols=cols, button_width=button_width)


def draw_button(
    win: "curses.window",
    y: int,
    x: int,
    width: int,
    name: str,
    selected: bool,
) -> None:
    attr = curses.A_REVERSE if selected else curses.A_NORMAL
    inner = width - 4  # espaço para o nome: width - 2 bordas - 2 padding
    label = name[:inner].center(inner)
    try:
        win.addstr(y,     x, "╭" + "─" * (width - 2) + "╮", attr)
        win.addstr(y + 1, x, "│ " + label + " │", attr)
        win.addstr(y + 2, x, "╰" + "─" * (width - 2) + "╯", attr)
    except curses.error:
        pass  # ignora se o botão sair da tela


class GridView:
    def __init__(self, stdscr: "curses.window") -> None:
        self.stdscr = stdscr
        self.cursor: int = 0
        self.scroll_offset: int = 0  # primeira linha de botões visível

    def draw(self, commands: list[Command], reserved_bottom: int = 2) -> None:
        if not commands:
            return
        h, w = self.stdscr.getmaxyx()

        try:
            self.stdscr.addstr(1, max(0, (w - len(HEADER)) // 2), HEADER, curses.A_BOLD)
        except curses.error:
            pass

        layout = calculate_layout(commands, w)
        available_h = h - reserved_bottom - HEADER_HEIGHT
        row_height = layout.button_height + 1
        visible_rows = max(1, available_h // row_height)

        # Sincroniza scroll para manter o cursor visível
        cursor_row = self.cursor // layout.cols
        if cursor_row < self.scroll_offset:
            self.scroll_offset = cursor_row
        elif cursor_row >= self.scroll_offset + visible_rows:
            self.scroll_offset = cursor_row - visible_rows + 1

        for idx, cmd in enumerate(commands):
            row = idx // layout.cols
            if row < self.scroll_offset:
                continue
            col = idx % layout.cols
            y = HEADER_HEIGHT + (row - self.scroll_offset) * row_height
            x = col * (layout.button_width + COL_GAP)
            if y + layout.button_height > h - reserved_bottom:
                break
            draw_button(
                self.stdscr, y, x, layout.button_width,
                cmd.name, selected=(idx == self.cursor),
            )

    def clamp_cursor(self, count: int) -> None:
        self.cursor = max(0, min(self.cursor, count - 1))

    def handle_key(self, key: int, commands: list[Command]) -> None:
        count = len(commands)
        if count == 0:
            return
        _, w = self.stdscr.getmaxyx()
        layout = calculate_layout(commands, w)

        if key == curses.KEY_RIGHT:
            self.cursor = min(self.cursor + 1, count - 1)
        elif key == curses.KEY_LEFT:
            self.cursor = max(self.cursor - 1, 0)
        elif key == curses.KEY_DOWN:
            self.cursor = min(self.cursor + layout.cols, count - 1)
        elif key == curses.KEY_UP:
            self.cursor = max(self.cursor - layout.cols, 0)

    def selected(self, commands: list[Command]) -> "Command | None":
        if not commands or self.cursor >= len(commands):
            return None
        return commands[self.cursor]
