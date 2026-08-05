from pathlib import Path

from texteditpy.io.io_wrapper import IOWrapper


def build_cli_menu(file_path: Path):
    return CLIMenu(io_wrapper=IOWrapper(file_path))


class CLIMenu:
    def __init__(self, io_wrapper: IOWrapper):
        self._wrapper = io_wrapper

    def run(self): ...
