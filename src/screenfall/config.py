"""Loads config/tuning.toml and checks it."""

import tomllib
from pathlib import Path

TUNING_FILE = Path(__file__).resolve().parents[2] / "config" / "tuning.toml"

# Sections and keys the game needs right now. Add more as the game grows.
REQUIRED = {"window": ["width", "height", "fps"]}


def load_config(path: Path = TUNING_FILE) -> dict:
    with open(path, "rb") as file:
        config = tomllib.load(file)

    for section, keys in REQUIRED.items():
        for key in keys:
            value = config.get(section, {}).get(key)
            if not isinstance(value, int) or value <= 0:
                raise ValueError(f"{path}: [{section}] {key} must be a whole number above 0")

    return config
