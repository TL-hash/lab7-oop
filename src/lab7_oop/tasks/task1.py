#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 1.

Напишите программу, которая запрашивает ввод двух значений.
Если хотя бы одно из них не является числом, то должна выполняться
конкатенация, т. е. соединение, строк.
В остальных случаях введенные числа суммируются.
"""


def to_number(s: str):
    try:
        return float(s)
    except ValueError:
        return None


def process(a: str, b: str):
    num_a = to_number(a)
    num_b = to_number(b)

    if num_a is None or num_b is None:
        return a + b
    return num_a + num_b


if __name__ == '__main__':
    a = input("Первое значение: ")
    b = input("Второе значение: ")
    result = process(a, b)
    print("Результат:", result)