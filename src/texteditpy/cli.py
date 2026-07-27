from pathlib import Path

from texteditpy.io.io_wrapper import IOWrapper


def build_cli_menu(file_path: Path):
    return CLIMenu(io_wrapper=IOWrapper(file_path))


class CLIMenu:
    def __init__(self, io_wrapper: IOWrapper):
        self._wrapper = io_wrapper

    def run(self):
        self.__loop()

    def __loop(self):
        while True:
            option = input("Select 1 option: o) Open, r) read, e) exit:\n")

            match option.lower():
                case "o":
                    print("opening")
                case "r":
                    contents = self._wrapper.read()
                    print(contents)
                case "e":
                    print("break")
                    break
                case _:
                    raise ValueError("wrong key")
