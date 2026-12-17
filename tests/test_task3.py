import pytest
from lab7_oop.tasks.task3 import FileCorruptedError, check_file


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        check_file("nonexistent_file.txt")


def test_file_empty(tmp_path):
    empty_file = tmp_path / "empty.txt"
    empty_file.write_text("", encoding="utf-8")
    with pytest.raises(FileCorruptedError) as exc_info:
        check_file(str(empty_file))
    assert "файл пуст" in str(exc_info.value)


def test_file_with_lines(tmp_path):
    data_file = tmp_path / "data.txt"
    data_file.write_text("line1\nline2\nline3", encoding="utf-8")
    assert check_file(str(data_file)) == 3