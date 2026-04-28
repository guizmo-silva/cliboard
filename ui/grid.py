from dataclasses import dataclass
from scanner import Command

BUTTON_HEIGHT = 3
BUTTON_MIN_WIDTH = 8
BUTTON_MAX_VISIBLE = 22  # max chars for command name inside button
COL_GAP = 1              # espaço entre colunas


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
