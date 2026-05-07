"""
pathutils.py — cross-platform path helpers.
Students: do not modify this file. Write the workflow instead.
"""

import os


def join_paths(*parts: str) -> str:
    """Join path components using the OS path separator."""
    return os.path.join(*parts)


def get_extension(filename: str) -> str:
    """Return the file extension including the leading dot, e.g. '.txt'.
    Returns an empty string if there is no extension.
    """
    _, ext = os.path.splitext(filename)
    return ext


def normalize_slashes(path: str) -> str:
    """Replace all backslashes with forward slashes."""
    return path.replace("\\", "/")
