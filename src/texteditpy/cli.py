import curses
from pathlib import Path

from texteditpy.io.io_wrapper import IOWrapper


def build_cli_menu(file_path: Path):
    return CLIMenu(io_wrapper=IOWrapper(file_path))


class CLIMenu:
    def __init__(self, io_wrapper: IOWrapper):
        self._wrapper = io_wrapper

    def run(self):
        curses.wrapper(self.__loop)

    def __loop(self, stdscr: curses.window):
        status_message = ""
        while True:
            stdscr.clear()
            stdscr.addstr(0, 0, "Select option: [o] Open | [r] Read | [e] Exit")
            stdscr.addstr(1, 0, "-----------------------------------------")
            if status_message:
                stdscr.addstr(3, 0, status_message)

            stdscr.refresh()

            option = stdscr.getkey()

            match option.lower():
                case "o":
                    status_message = "Status: File Opened."
                case "r":
                    contents = self._wrapper.read()
                    status_message = f"Contents: {contents}"
                case "e":
                    break
                case _:
                    status_message = f"Invalid key pressed: {option}"

