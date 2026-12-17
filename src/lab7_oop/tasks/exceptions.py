#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class InvalidInputError(Exception):
    def __init__(self, value, message="Некорректное значение"):
        self.value = value
        self.message = message
        super().__init__(f"{value} -> {message}")


class DataFormatError(Exception):
    def __init__(self, message="Некорректная структура XML-файла"):
        self.message = message
        super().__init__(message)


class UnknownCommandError(Exception):
    def __init__(self, command):
        self.command = command
        super().__init__(f"Неизвестная команда: {command}")