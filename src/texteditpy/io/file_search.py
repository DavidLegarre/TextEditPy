"""For now it will only work in linux"""

from pathlib import Path


def get_filepath(file_arg: str):
    file_path = Path(file_arg)
    # check if absolute path
    if file_path.is_absolute():
        return file_path
    # if not search in cwd
    return file_path
