import argparse


def get_arg_parser() -> argparse.ArgumentParser:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description="TextEditPy - A simple text editor"
    )

    parser.add_argument(
        "-f", "--file-input", help="Specift the file to open in the editor"
    )

    return parser
