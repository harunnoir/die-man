"""Load the config file and replace bad values with safe defaults."""

import json

MIN_LEVELS = 10
MIN_SIZE = 5
MAX_SIZE = 41


class ConfigError(Exception):
    """The config file cannot be read at all."""


class Config:
    """Game settings. The values here are the defaults."""

    def __init__(self) -> None:
        """Set every setting to its default value."""
        self.highscore_filename = "highscores.json"
        self.level = [{"width": 15, "height": 15}
                      for _ in range(MIN_LEVELS)]
        self.lives = 3
        self.pacgum = 42
        self.points_per_pacgum = 10
        self.points_per_super_pacgum = 50
        self.points_per_ghost = 200
        self.seed = 42
        self.level_max_time = 90


def read_number(data: dict[str, object], name: str, low: int, high: int,
                default: int) -> int:
    """Read one whole number and keep it between low and high."""
    if name not in data:
        print(f"config: '{name}' is missing, using {default}")
        return default
    value = data[name]
    if not isinstance(value, int) or isinstance(value, bool):
        print(f"config: '{name}' must be a whole number, using {default}")
        return default
    fixed = max(low, min(high, value))
    if fixed != value:
        print(f"config: '{name}' out of range, using {fixed}")
    return fixed


def read_levels(value: object) -> list[dict[str, int]]:
    """Read the size of every level and add copies up to ten levels."""
    if not isinstance(value, list) or not value:
        print("config: 'level' must be a non-empty list, using defaults")
        return [{"width": 15, "height": 15} for _ in range(MIN_LEVELS)]
    levels = []
    for item in value:
        data = item if isinstance(item, dict) else {}
        levels.append({
            key: read_number(data, key, MIN_SIZE, MAX_SIZE, 15)
            for key in ("width", "height")
        })
    missing = MIN_LEVELS - len(levels)
    if missing > 0:
        print(f"config: adding levels to reach {MIN_LEVELS}")
        levels += [dict(levels[-1]) for _ in range(missing)]
    return levels


def load_config(path: str) -> Config:
    """Read a JSON file that may contain # comment lines."""
    if not path.endswith(".json"):
        raise ConfigError("the config file must be a .json file")
    try:
        with open(path, encoding="utf-8") as file:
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
    name = "highscore_filename"
    if name not in data:
        print(f"config: '{name}' is missing, using the default")
    elif isinstance(data[name], str) and data[name]:
        config.highscore_filename = data[name]
    else:
        print(f"config: '{name}' is invalid, using the default")

    if "level" in data:
        config.level = read_levels(data["level"])
    else:
        print("config: 'level' is missing, using the default")

    config.lives = read_number(data, "lives", 1, 99, config.lives)
    config.pacgum = read_number(data, "pacgum", 1, 1000, config.pacgum)
    config.points_per_pacgum = read_number(
        data, "points_per_pacgum", 0, 10000, config.points_per_pacgum)
    config.points_per_super_pacgum = read_number(
        data, "points_per_super_pacgum", 0, 10000,
        config.points_per_super_pacgum)
    config.points_per_ghost = read_number(
        data, "points_per_ghost", 0, 10000, config.points_per_ghost)
    config.seed = read_number(data, "seed", 0, 2**31 - 1, config.seed)
    config.level_max_time = read_number(
        data, "level_max_time", 10, 3600, config.level_max_time)
    return config
