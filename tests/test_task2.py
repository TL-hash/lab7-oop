import pytest
from lab7_oop.tasks.task2 import read_int, generate_matrix, print_matrix


def test_read_int_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt="": "5")
    assert read_int("Введите: ") == 5


def test_read_int_min_value(monkeypatch):
    inputs = iter(["0", "3"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(inputs))
    assert read_int("Введите: ", min_value=1) == 3


def test_generate_matrix_dimensions():
    matrix = generate_matrix(3, 4, 1, 10)
    assert len(matrix) == 3
    assert all(len(row) == 4 for row in matrix)


def test_generate_matrix_range():
    matrix = generate_matrix(5, 5, 10, 20)
    for row in matrix:
        for value in row:
            assert 10 <= value <= 20


def test_print_matrix(capsys):
    matrix = [[1, 2], [3, 4]]
    print_matrix(matrix)
    out = capsys.readouterr().out
    assert "1" in out and "2" in out
    assert "3" in out and "4" in out