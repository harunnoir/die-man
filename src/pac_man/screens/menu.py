"""Main menu."""

from pac_man import keys, theme
from pac_man.canvas import Canvas
from pac_man.config import Config
from pac_man.screens.base import Screen

# (label, screen to open)
ITEMS = (
    ("START GAME", "game"),
    ("HIGHSCORES", "highscores"),
    ("INSTRUCTIONS", "instructions"),
    ("EXIT", "quit"),
)
FIRST_ITEM_Y = 270


class MenuScreen(Screen):
    """The menu drawn on top of the artwork."""

    def __init__(self, config: Config) -> None:
        """Select the first item."""
        super().__init__(config)
        self.selected = 0

    def on_key(self, key: int) -> str | None:
        """Move the selection or open the selected screen."""
        if key == keys.ESC:
            return "quit"
        if key in keys.UP:
            self.selected = (self.selected - 1) % len(ITEMS)
        elif key in keys.DOWN:
            self.selected = (self.selected + 1) % len(ITEMS)
        elif key in keys.ENTER:
            return ITEMS[self.selected][1]
        return None

    def draw(self, canvas: Canvas) -> None:
        """Draw the background and the items."""
        canvas.image("menu.png")
        for index, (label, _) in enumerate(ITEMS):
            y = FIRST_ITEM_Y + index * theme.LINE_HEIGHT
            if index == self.selected:
                canvas.centered(y, f">  {label}  <")
            else:
                canvas.centered(y, label, theme.GREY)
