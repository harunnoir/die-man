"""Start the game: python3 pac-man.py config.json"""

import sys

from pac_man.app import App
from pac_man.config import ConfigError, load_config


def main() -> int:
    """Read the config file, then open the game window."""
    if len(sys.argv) != 2:
        print("usage: python3 pac-man.py config.json")
        return 1
    try:
        config = load_config(sys.argv[1])
        App(config).run()
    except (ConfigError, RuntimeError) as error:
        print(f"error: {error}")
        return 1
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
