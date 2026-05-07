"""
Tests for pathutils.py.
Students: do not modify this file. Write the workflow instead.
Run locally with:  pytest tests/ -v
"""

import pytest
from src.pathutils import join_paths, get_extension, normalize_slashes


class TestJoinPaths:
    def test_joins_two_parts(self):
        result = join_paths("home", "user")
        assert result in ("home/user", "home\\user")

    def test_joins_three_parts(self):
        result = join_paths("a", "b", "c")
        assert result in ("a/b/c", "a\\b\\c")

    def test_parts_are_present(self):
        result = join_paths("base", "sub", "file.txt")
        assert "base" in result
        assert "file.txt" in result

    def test_single_part_returns_unchanged(self):
        assert join_paths("only") == "only"


class TestGetExtension:
    def test_common_extension(self):
        assert get_extension("report.pdf") == ".pdf"

    def test_hidden_dotfile_has_no_extension(self):
        assert get_extension(".gitignore") == ""

    def test_no_extension(self):
        assert get_extension("Makefile") == ""

    def test_multiple_dots_last_wins(self):
        assert get_extension("archive.tar.gz") == ".gz"

    def test_uppercase_extension(self):
        assert get_extension("README.MD") == ".MD"


class TestNormalizeSlashes:
    def test_backslash_replaced(self):
        assert normalize_slashes("a\\b\\c") == "a/b/c"

    def test_forward_slash_unchanged(self):
        assert normalize_slashes("a/b/c") == "a/b/c"

    def test_mixed_slashes(self):
        assert normalize_slashes("a\\b/c\\d") == "a/b/c/d"

    def test_empty_string(self):
        assert normalize_slashes("") == ""

    def test_no_slashes(self):
        assert normalize_slashes("filename.txt") == "filename.txt"
