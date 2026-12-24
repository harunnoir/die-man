"""Top 10 screen."""

from pac_man import theme
from pac_man.canvas import Canvas
from pac_man.screens.base import Screen


class HighscoresScreen(Screen):
    """Empty for now."""

    def draw(self, canvas: Canvas) -> None:
        """Draw the title."""
        # TODO: load the scores with scores.py and list the top 10.
        canvas.centered(100, "HIGHSCORES")
        canvas.centered(260, "no names yet...", theme.CRIMSON)
        canvas.centered(theme.HEIGHT - 50, "ESC : BACK", theme.FADED_BLOOD)
