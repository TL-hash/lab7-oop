import pytest
from lab7_oop.tasks.task1 import to_number, process


def test_to_number_float():
    assert to_number("3.14") == 3.14
    assert to_number("10") == 10.0
    assert to_number("-5.5") == -5.5


def test_to_number_invalid():
    assert to_number("abc") is None
    assert to_number("") is None


def test_process_both_numbers():
    assert process("4", "5") == 9.0
    assert process("2.5", "1.5") == 4.0


def test_process_one_string():
    assert process("a", "9") == "a9"
    assert process("4", "b") == "4b"


def test_process_both_strings():
    assert process("hello", "world") == "helloworld"