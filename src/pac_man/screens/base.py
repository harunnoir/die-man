"""What every screen can do."""

from pac_man import keys
from pac_man.canvas import Canvas
from pac_man.config import Config


class Screen:
    """Base class. Override what you need."""

    def __init__(self, config: Config) -> None:
        """Keep the settings."""
        self.config = config

    def on_key(self, key: int) -> str | None:
        """Return the next screen name, or None to stay."""
        return "menu" if key == keys.ESC else None

    def update(self, elapsed: float) -> None:
        """Move things. elapsed is in seconds."""

    def draw(self, canvas: Canvas) -> None:
        """Draw the screen. The background is already drawn."""
