"""The main loop: send keys to the current screen and draw it."""

import time

from pac_man import theme
from pac_man.canvas import Canvas
from pac_man.config import Config
from pac_man.screens.base import Screen
from pac_man.screens.game import GameScreen
from pac_man.screens.highscores import HighscoresScreen
from pac_man.screens.instructions import InstructionsScreen
from pac_man.screens.menu import MenuScreen


class App:
    """Owns the window and the current screen."""

    def __init__(self, config: Config) -> None:
        """Open the window and show the menu."""
        self.config = config
        self.canvas = Canvas()
        # To add a screen: write its class, then add one line here.
        self.screens: dict[str, type[Screen]] = {
            "menu": MenuScreen,
            "game": GameScreen,
            "highscores": HighscoresScreen,
            "instructions": InstructionsScreen,
        }
        self.screen: Screen = MenuScreen(config)
        self.last_time = time.perf_counter()
        self.failed = False

    def run(self) -> None:
        """Run the game until the player leaves."""
        try:
            self.canvas.start(self.on_key, self.on_close, self.on_frame)
        finally:
            self.canvas.close()
        if self.failed:
            raise RuntimeError("the game stopped because of a bug")

    def go_to(self, name: str) -> None:
        """Change screen. The name "quit" closes the game."""
        if name == "quit":
            self.canvas.stop()
        else:
            self.screen = self.screens[name](self.config)

    def fail(self, error: Exception) -> None:
        """MLX would print a traceback and go on, so stop cleanly instead."""
        print(f"error: {type(error).__name__}: {error}")
        self.failed = True
        self.canvas.stop()

    def on_key(self, key: int, _: object) -> None:
        """Called by MLX when a key is pressed."""
        try:
            next_screen = self.screen.on_key(key)
            if next_screen:
                self.go_to(next_screen)
        except Exception as error:
            self.fail(error)

    def on_close(self, _: object) -> None:
        """Called by MLX when the window is closed."""
        self.canvas.stop()

    def on_frame(self, _: object) -> None:
        """Called by MLX all the time: update and draw at a fixed rate."""
        try:
            wait = 1 / theme.FPS - (time.perf_counter() - self.last_time)
            if wait > 0:
                time.sleep(wait)
            now = time.perf_counter()
            elapsed = min(now - self.last_time, 0.1)
            self.last_time = now
            self.screen.update(elapsed)
            self.canvas.clear()
            self.screen.draw(self.canvas)
        except Exception as error:
            self.fail(error)
