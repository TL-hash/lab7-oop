#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 2.

Напишите программу, которая будет генерировать матрицу из случайных
целых чисел. Пользователь может указать число строк и столбцов,
а также диапазон целых чисел. Произведите обработку ошибок ввода
пользователя.
"""

import random


def read_int(prompt: str, min_value=None) -> int:
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        return value


def generate_matrix(rows: int, cols: int, low: int, high: int):
    return [[random.randint(low, high) for _ in range(cols)]
            for _ in range(rows)]


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(f"{value:5d}" for value in row))


if __name__ == '__main__':
    rows = read_int("Введите число строк: ", min_value=1)
    cols = read_int("Введите число столбцов: ", min_value=1)
    low = read_int("Введите нижнюю границу диапазона: ")
    high = read_int("Введите верхнюю границу диапазона: ")

    if low > high:
        print("Ошибка: нижняя граница не может быть больше верхней.")
    else:
        matrix = generate_matrix(rows, cols, low, high)
        print("\nСгенерированная матрица:")
        print_matrix(matrix)