import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import filetool  # noqa: E402


def test_count_lines(tmp_path):
    path = tmp_path / "a.txt"
    path.write_text("1\n2\n3\n")
    assert filetool.count_lines(path) == 3


def test_find_duplicates(tmp_path):
    for name, text in [("a", "x"), ("b", "x"), ("c", "y")]:
        (tmp_path / name).write_text(text)
    assert [[p.name for p in g] for g in filetool.find_duplicates(tmp_path)] == [["a", "b"]]


def test_missing_file_returns_error(capsys):
    assert filetool.main(["hash", "no-such-file"]) == 1
    assert "filetool:" in capsys.readouterr().err
