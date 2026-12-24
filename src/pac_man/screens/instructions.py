"""Controls and rules."""

from pac_man import theme
from pac_man.canvas import Canvas
from pac_man.screens.base import Screen

LINES = (
    "W A S D or ARROWS : move",
    "ESC : back to the menu",
    "",
    "Eat every pacgum to escape the maze.",
    "The ghosts are always awake.",
)


class InstructionsScreen(Screen):
    """Static text."""

    def draw(self, canvas: Canvas) -> None:
        """Draw the text."""
        canvas.centered(100, "INSTRUCTIONS")
        for index, line in enumerate(LINES):
            y = 180 + index * theme.LINE_HEIGHT
            canvas.centered(y, line, theme.CRIMSON)
        canvas.centered(theme.HEIGHT - 50, "ESC : BACK", theme.FADED_BLOOD)
