import os
from pathlib import Path

from platformdirs import user_data_path


def get_storage_file(name: str) -> Path:
    storage_dir = user_data_path("aoc-helper", "manucordova")

    if not os.path.exists(storage_dir):
        os.makedirs(storage_dir, exist_ok=True)

    storage_file = storage_dir / name
    return storage_file
