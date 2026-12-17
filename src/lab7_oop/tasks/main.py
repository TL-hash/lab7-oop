#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Задание 4. Учёт поездов с поиском по пункту назначения.

Разработать консольное приложение для ведения базы данных поездов.
Каждая запись должна содержать пункт назначения, номер и время отправления.
Программа должна обеспечивать сортировку по времени отправления и поиск поездов, следующих в заданный пункт.
Если таких поездов нет — вывести соответствующее сообщение.
Добавить пользовательское исключение при вводе некорректного времени или названия пункта.
Все действия должны записываться в лог.

"""

import logging

from lab7_oop.tasks.exceptions import DataFormatError, InvalidInputError, UnknownCommandError
from lab7_oop.tasks.models import Train, TrainList, validate_destination, validate_time

logging.basicConfig(
    filename="program.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(message)s",
)


def main():
    train_list = TrainList()
    print("Введите 'help' для списка команд.")

    while True:
        command = input(">>> ").strip().lower()

        try:
            if command == "exit":
                break
            elif command == "help":
                print("add - добавить запись")
                print("list - вывести список")
                print("sort - отсортировать по времени")
                print("select <пункт> - найти поезда")
                print("save <файл> - сохранить в XML")
                print("load <файл> - загрузить из XML")
                print("exit - выход")
            elif command == "add":
                dest = validate_destination(input("Пункт назначения: "))
                num = input("Номер поезда: ").strip()
                time = validate_time(input("Время отправления (ЧЧ:ММ): "))
                train_list.add(Train(dest, num, time))
            elif command == "list":
                print(train_list)
            elif command == "sort":
                train_list.trains = train_list.sort_by_time()
                print(train_list)
            elif command.startswith("select "):
                dest = command.split(maxsplit=1)[1]
                found = train_list.select(dest)
                if found:
                    for t in found:
                        print(t)
                    logging.info("Найдено поездов в '%s': %d", dest, len(found))
                else:
                    print(f"Поездов в пункт '{dest}' не найдено.")
                    logging.info("Поездов в '%s' не найдено", dest)
            elif command.startswith("save "):
                filename = command.split(maxsplit=1)[1]
                train_list.save(filename)
            elif command.startswith("load "):
                filename = command.split(maxsplit=1)[1]
                train_list.load(filename)
            else:
                raise UnknownCommandError(command)

        except InvalidInputError as err:
            print(f"Ошибка ввода: {err}")
            logging.error("Ошибка ввода: %s", err)
        except DataFormatError as err:
            print(f"Ошибка данных: {err}")
            logging.error("Ошибка данных: %s", err)
        except UnknownCommandError as err:
            print(err)
            logging.error("%s", err)
        except Exception as err:
            print(f"Непредвиденная ошибка: {err}")
            logging.exception("Непредвиденная ошибка")


if __name__ == "__main__":
    main()