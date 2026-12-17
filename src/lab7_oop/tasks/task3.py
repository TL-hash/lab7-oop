#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 3. Проверка содержимого файла.

Пользователь вводит имя файла для чтения.
Если файл существует, но пустой, выбросите исключение FileCorruptedError,
сохраняющее имя файла и длину содержимого (0 байт).
Пример сообщения:
FileCorruptedError: 'data.txt' -> файл пуст.
Если файл содержит данные, выведите количество строк.
"""

import os


class FileCorruptedError(Exception):

    def __init__(self, filename: str, size: int):
        self.filename = filename
        self.size = size
        super().__init__(f"'{filename}' -> файл пуст (длина: {size} байт)")


def check_file(filename: str) -> int:
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Файл '{filename}' не найден.")

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    if len(content.encode('utf-8')) == 0:
        raise FileCorruptedError(filename, 0)

    return len(content.splitlines())


if __name__ == '__main__':
    filename = input("Введите имя файла для чтения: ").strip()

    try:
        lines_count = check_file(filename)
        print(f"Количество строк в файле: {lines_count}")
    except FileNotFoundError as e:
        print("Ошибка:", e)
    except FileCorruptedError as e:
        print(f"{e.__class__.__name__}: {e}")