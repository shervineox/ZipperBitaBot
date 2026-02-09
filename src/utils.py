from zipfile import ZipFile
from pathlib import Path


def add_to_zip(zip_path: Path, file_path: Path) -> None:
    """
    Appends a file to a zip file.

    Args:
        zip_path: the zip file path.
        file_path: the path to the file that must be added.
    """
    mode = 'a' if zip_path.is_file() else 'w'
    with ZipFile(zip_path, mode) as zfile:
        zfile.write(file_path, file_path.name)
