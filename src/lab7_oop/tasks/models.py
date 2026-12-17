#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import List

from lab7_oop.tasks.exceptions import DataFormatError, InvalidInputError

TIME_PATTERN = re.compile(r"^(\d{2}):(\d{2})$")


def validate_destination(destination: str) -> str:
    destination = destination.strip()
    if not destination or not all(ch.isalpha() or ch in " -" for ch in destination):
        raise InvalidInputError(destination, "некорректное название пункта")
    return destination


def validate_time(time_str: str) -> str:
    time_str = time_str.strip()
    match = TIME_PATTERN.match(time_str)
    if not match:
        raise InvalidInputError(time_str, "некорректное время (ожидается ЧЧ:ММ)")
    hours, minutes = int(match.group(1)), int(match.group(2))
    if not (0 <= hours <= 23 and 0 <= minutes <= 59):
        raise InvalidInputError(time_str, "время вне диапазона")
    return time_str


@dataclass(frozen=True)
class Train:
    destination: str
    number: str
    departure_time: str


@dataclass
class TrainList:
    trains: List[Train] = field(default_factory=list)

    def add(self, train: Train) -> None:
        self.trains.append(train)
        logging.info("Добавлен поезд: %s", train)

    def sort_by_time(self) -> List[Train]:
        return sorted(self.trains, key=lambda t: t.departure_time)

    def select(self, destination: str) -> List[Train]:
        dest = destination.lower()
        return [t for t in self.trains if t.destination.lower() == dest]

    def __str__(self) -> str:
        if not self.trains:
            return "Список поездов пуст."
        lines = [f"{'Пункт назначения':<20} {'Номер':<10} {'Время':<8}"]
        lines.append("-" * 40)
        for t in self.trains:
            lines.append(f"{t.destination:<20} {t.number:<10} {t.departure_time:<8}")
        return "\n".join(lines)

    def save(self, filename: str) -> None:
        root = ET.Element("trains")
        for t in self.trains:
            item = ET.SubElement(root, "train")
            ET.SubElement(item, "destination").text = t.destination
            ET.SubElement(item, "number").text = t.number
            ET.SubElement(item, "departure_time").text = t.departure_time
        tree = ET.ElementTree(root)
        tree.write(filename, encoding="utf-8", xml_declaration=True)
        logging.info("Данные сохранены в файл %s", filename)

    def load(self, filename: str) -> None:
        try:
            tree = ET.parse(filename)
        except ET.ParseError as err:
            raise DataFormatError(f"Ошибка разбора XML: {err}") from err
        root = tree.getroot()
        if root.tag != "trains":
            raise DataFormatError("Корневой элемент должен быть <trains>")
        loaded = []
        for item in root:
            if item.tag != "train":
                raise DataFormatError("Ожидается элемент <train>")
            dest = item.findtext("destination")
            num = item.findtext("number")
            time = item.findtext("departure_time")
            if not dest or not num or not time:
                raise DataFormatError("Не хватает полей в записи")
            loaded.append(Train(dest, num, time))
        self.trains = loaded
        logging.info("Данные загружены из файла %s", filename)