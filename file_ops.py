#!/usr/bin/env python3
"""
Pure filesystem operations used by the file management agent.
These helpers contain no AI or pydantic-ai dependencies.
"""

import os
from typing import List, Tuple


DEFAULT_LANGUAGES_DIR = "languages"


def list_files(languages_dir: str = DEFAULT_LANGUAGES_DIR) -> List[str]:
    """Return all file names (no directories) in the given folder."""
    if not os.path.exists(languages_dir):
        return []

    all_items = os.listdir(languages_dir)
    files_only = [
        item for item in all_items if os.path.isfile(os.path.join(languages_dir, item))
    ]
    return files_only


def rename_file(
    filename: str, new_extension: str, languages_dir: str = DEFAULT_LANGUAGES_DIR
) -> Tuple[bool, str, str]:
    """
    Rename a file by adding/changing/removing its extension.

    Returns (success, new_name, message).
    On failure, new_name may be an empty string and message explains the error.
    """
    source_path = os.path.join(languages_dir, filename)
    if not os.path.exists(source_path):
        return False, "", f"File '{filename}' not found in '{languages_dir}'"

    # Determine target filename
    if new_extension == "":
        base_name, _ext = os.path.splitext(filename)
        new_filename = base_name
    else:
        ext = new_extension if new_extension.startswith(".") else f".{new_extension}"
        new_filename = f"{filename}{ext}"

    destination_path = os.path.join(languages_dir, new_filename)
    if os.path.exists(destination_path):
        return False, new_filename, f"File '{new_filename}' already exists"

    try:
        os.rename(source_path, destination_path)
        return True, new_filename, (
            f"Successfully renamed '{filename}' to '{new_filename}'"
        )
    except Exception as exc:  # pragma: no cover - OS-specific
        return False, "", f"Error renaming file: {exc}"


def read_file(
    filename: str, languages_dir: str = DEFAULT_LANGUAGES_DIR
) -> Tuple[bool, str, str]:
    """
    Read file content.

    Returns (success, content, message). When not successful, content is ''.
    """
    file_path = os.path.join(languages_dir, filename)

    if not os.path.exists(file_path):
        return False, "", f"File '{filename}' not found in '{languages_dir}'"
    if not os.path.isfile(file_path):
        return False, "", f"'{filename}' is a directory, not a file"

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return True, content, f"Successfully read file '{filename}'"
    except Exception as exc:  # pragma: no cover - OS-specific
        return False, "", f"Error reading file: {exc}"


