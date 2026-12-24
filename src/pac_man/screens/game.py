"""The game itself. This is where you start working."""

from pac_man import theme
from pac_man.canvas import Canvas
from pac_man.screens.base import Screen


class GameScreen(Screen):
    """Placeholder: add the maze, the player and the ghosts here."""

    # TODO: __init__  create the maze, player and ghosts
    # TODO: on_key    tell the player which way to turn
    # TODO: update    move, eat, collide, count down the timer

    def draw(self, canvas: Canvas) -> None:
        """Draw the placeholder."""
        # TODO: draw the maze, then the characters, then the HUD.
        canvas.centered(260, "THE MAZE IS NOT BUILT YET")
        canvas.centered(theme.HEIGHT - 50, "ESC : BACK", theme.FADED_BLOOD)
