from io import TextIOWrapper
from pathlib import Path


class IOWrapper:
    def __init__(self, filepath: Path):
        self._filepath = filepath

    def open(self) -> TextIOWrapper:
        out: TextIOWrapper = self._filepath.open("r")

        return out

    def read(self) -> TextIOWrapper:
        return self.open().readlines()
