"""Everything that talks to MLX. The rest of the game only uses Canvas."""

import os
from pathlib import Path
from typing import Callable

from mlx import Mlx

from pac_man import theme

ASSETS = Path(__file__).resolve().parents[2] / "assets"


class Canvas:
    """One window with simple drawing functions."""

    def __init__(self) -> None:
        """Connect to the display and open the window."""
        if not os.environ.get("DISPLAY"):  # MLX would segfault
            raise RuntimeError("no display: run this in a graphical session")
        self.mlx = Mlx()
        self.ptr = self.mlx.mlx_init()
        if not self.ptr:
            raise RuntimeError("cannot start MLX (display or Vulkan driver)")
        self.win = self.mlx.mlx_new_window(
            self.ptr, theme.WIDTH, theme.HEIGHT, theme.TITLE)
        if not self.win:
            raise RuntimeError("cannot open the window")
        self.images: dict[str, int] = {}

    def clear(self) -> None:
        """Paint the window with the background colour."""
        self.image("background.png")

    def image(self, name: str, x: int = 0, y: int = 0) -> None:
        """Draw a PNG from the assets folder (loaded only once)."""
        if name not in self.images:
            image, _, _ = self.mlx.mlx_png_file_to_image(
                self.ptr, str(ASSETS / name))
            if not image:
                print(f"warning: cannot load {name}")
            self.images[name] = image or 0
        if self.images[name]:
            self.mlx.mlx_put_image_to_window(
                self.ptr, self.win, self.images[name], x, y)

    def text(self, x: int, y: int, text: str,
             color: int = theme.HELLFIRE_RED) -> None:
        """Write text with its top left corner at (x, y)."""
        self.mlx.mlx_string_put(self.ptr, self.win, x, y, color, text)

    def centered(self, y: int, text: str,
                 color: int = theme.HELLFIRE_RED) -> None:
        """Write text in the middle of the window."""
        x = (theme.WIDTH - len(text) * theme.CHAR_WIDTH) // 2
        self.text(x, y, text, color)

    def start(self, on_key: Callable[[int, object], None],
              on_close: Callable[[object], None],
              on_frame: Callable[[object], None]) -> None:
        """Connect the callbacks and run until stop() is called."""
        self.mlx.mlx_hook(self.win, 2, 1, on_key, None)  # key press
        self.mlx.mlx_hook(self.win, 33, 0, on_close, None)  # close button
        self.mlx.mlx_loop_hook(self.ptr, on_frame, None)
        self.mlx.mlx_loop(self.ptr)

    def stop(self) -> None:
        """Leave the event loop."""
        self.mlx.mlx_loop_exit(self.ptr)

    def close(self) -> None:
        """Free the images, the window and MLX."""
        for image in self.images.values():
            if image:
                self.mlx.mlx_destroy_image(self.ptr, image)
        self.mlx.mlx_destroy_window(self.ptr, self.win)
        self.mlx.mlx_release(self.ptr)
