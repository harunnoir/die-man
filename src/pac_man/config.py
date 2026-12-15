"""Load the config file and replace bad values with safe defaults."""

import json
from dataclasses import dataclass, field, fields

MIN_LEVELS = 10
MIN_SIZE = 5
MAX_SIZE = 41


class ConfigError(Exception):
    """The config file cannot be read at all."""


def default_levels() -> list[dict[str, int]]:
    """Return the levels used when the config has none."""
    return [{"width": 15, "height": 15} for _ in range(MIN_LEVELS)]


@dataclass
class Config:
    """Game settings. The values here are the defaults."""

    highscore_filename: str = "highscores.json"
    level: list[dict[str, int]] = field(default_factory=default_levels)
    lives: int = 3
    pacgum: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_max_time: int = 90


# (smallest, biggest) accepted value for every number in the config.
LIMITS = {
    "lives": (1, 99),
    "pacgum": (1, 1000),
    "points_per_pacgum": (0, 10000),
    "points_per_super_pacgum": (0, 10000),
    "points_per_ghost": (0, 10000),
    "seed": (0, 2**31 - 1),
    "level_max_time": (10, 3600),
}


def clamp(name: str, value: object, low: int, high: int,
          default: int) -> int:
    """Return value as an int between low and high, or the default."""
    if not isinstance(value, int) or isinstance(value, bool):
        print(f"config: '{name}' must be a whole number, using {default}")
        return default
    fixed = max(low, min(high, value))
    if fixed != value:
        print(f"config: '{name}' out of range, using {fixed}")
    return fixed


def read_levels(value: object) -> list[dict[str, int]]:
    """Check the list of levels."""
    if not isinstance(value, list) or not value:
        print("config: 'level' must be a non-empty list, using defaults")
        return default_levels()
    levels = []
    for item in value:
        data = item if isinstance(item, dict) else {}
        levels.append({
            key: clamp(f"level {key}", data.get(key), MIN_SIZE, MAX_SIZE, 15)
            for key in ("width", "height")
        })
    if len(levels) < MIN_LEVELS:
        print(f"config: adding levels to reach {MIN_LEVELS}")
        levels += [dict(levels[-1])
                   for _ in range(MIN_LEVELS - len(levels))]
    return levels


def load_config(path: str) -> Config:
    """Read a JSON file that may contain # comment lines."""
    if not path.endswith(".json"):
        raise ConfigError("the config file must be a .json file")
    try:
        with open(path, encoding="utf-8") as file:
            # Comment lines become empty so error line numbers stay right.
            text = "".join(
                "\n" if line.lstrip().startswith("#") else line
                for line in file
            )
        data = json.loads(text)
    except (OSError, ValueError, RecursionError) as error:
        raise ConfigError(f"cannot read '{path}': {error}") from error
    if not isinstance(data, dict):
        raise ConfigError("the config file must contain a { } object")

    config = Config()
    for item in fields(Config):
        name = item.name
        default = getattr(config, name)
        if name not in data:
            print(f"config: '{name}' is missing, using the default")
        elif name in LIMITS:
            low, high = LIMITS[name]
            setattr(config, name,
                    clamp(name, data[name], low, high, default))
        elif name == "level":
            config.level = read_levels(data[name])
        elif isinstance(data[name], str) and data[name]:
            setattr(config, name, data[name])
        else:
            print(f"config: '{name}' is invalid, using the default")
    return config
