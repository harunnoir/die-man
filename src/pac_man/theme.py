"""Window size and colours. Change the look of the game here."""

WIDTH = 1000
HEIGHT = 563
TITLE = "pac-man"
FPS = 60


def rgb(value: str) -> int:
    """Turn a #RRGGBB colour into the 0xAABBGGRR number MLX expects."""
    red = int(value[1:3], 16)
    green = int(value[3:5], 16)
    blue = int(value[5:7], 16)
    return 0xFF000000 | (blue << 16) | (green << 8) | red


# Blood Moon / Cursed Arcade palette.
# (Colors are swapped inside rgb() because MLX uses 0xAABBGGRR.)
VOID_BLACK = rgb("#050303")  # main background
BLACK_CHERRY = rgb("#180405")  # deep shadows
DARK_OXBLOOD = rgb("#310608")  # maze background
BLOOD_SHADOW = rgb("#57090D")  # ghosts and walls
BLOOD_RED = rgb("#8E1018")  # main elements
CRIMSON = rgb("#B51C27")  # text and details, Pac-Man, pellets
HELLFIRE_RED = rgb("#D52A35")  # highlights, UI, title, ghost eyes
FADED_BLOOD = rgb("#72141B")  # secondary details

# Size of one character of the MLX font, in pixels.
CHAR_WIDTH = 10
LINE_HEIGHT = 36
