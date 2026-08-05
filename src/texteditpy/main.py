import argparse
import tkinter as tk

from texteditpy.gui_app import GUIApp
from texteditpy.io.arguments import get_arg_parser
from texteditpy.logger_set import logger, setup_logger


def main():
    setup_logger()
    arg_parser: argparse.ArgumentParser = get_arg_parser()
    print("Hello from texteditpy!")
    args = arg_parser.parse_args()
    print(f"Args: {args}")
    if not args.file_input:
        logger.warning("Missing input file")

    root = tk.Tk()
    app = GUIApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
