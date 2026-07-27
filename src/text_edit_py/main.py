import argparse

from text_edit_py.io.arguments import get_arg_parser


def main():
    arg_parser: argparse.ArgumentParser = get_arg_parser()
    print("Hello from texteditpy!")
    args = arg_parser.parse_args()
    print(f"Args: {args}")


if __name__ == "__main__":
    main()
