import argparse

from texteditpy.cli import CLIMenu
from texteditpy.io.arguments import get_arg_parser
from texteditpy.io.file_search import get_filepath


def main():
    arg_parser: argparse.ArgumentParser = get_arg_parser()
    print("Hello from texteditpy!")
    args = arg_parser.parse_args()
    print(f"Args: {args}")
    if not args.file_input:
        raise ValueError("Missing input file")
    file_path = get_filepath(args.file_input)
    print(repr(file_path))
    out = file_path.open("r")
    print(out)
    print(20 * "-")
    print(out.readlines())
    menu = CLIMenu()
    menu.run()


if __name__ == "__main__":
    main()
