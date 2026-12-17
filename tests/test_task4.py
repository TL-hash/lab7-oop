import logging
import pytest
from lab7_oop.tasks.exceptions import InvalidInputError, DataFormatError, UnknownCommandError
from lab7_oop.tasks.models import Train, TrainList, validate_destination, validate_time


def test_validate_destination_ok():
    assert validate_destination("Москва") == "Москва"
    assert validate_destination("Санкт-Петербург") == "Санкт-Петербург"


def test_validate_destination_error():
    with pytest.raises(InvalidInputError):
        validate_destination("")
    with pytest.raises(InvalidInputError):
        validate_destination("Москва123")


def test_validate_time_ok():
    assert validate_time("15:30") == "15:30"
    assert validate_time("00:00") == "00:00"
    assert validate_time("23:59") == "23:59"


def test_validate_time_error():
    with pytest.raises(InvalidInputError):
        validate_time("25:99")
    with pytest.raises(InvalidInputError):
        validate_time("abc")
    with pytest.raises(InvalidInputError):
        validate_time("5:30")


def test_train_frozen():
    t = Train("Москва", "123", "15:30")
    with pytest.raises(Exception):
        t.destination = "Казань"


def test_train_list_add_and_str():
    tl = TrainList()
    tl.add(Train("Москва", "123", "15:30"))
    tl.add(Train("Санкт-Петербург", "456", "08:15"))
    text = str(tl)
    assert "Москва" in text
    assert "123" in text
    assert "08:15" in text


def test_train_list_sort_by_time():
    tl = TrainList()
    tl.add(Train("Москва", "123", "15:30"))
    tl.add(Train("Санкт-Петербург", "456", "08:15"))
    sorted_trains = tl.sort_by_time()
    assert sorted_trains[0].departure_time == "08:15"
    assert sorted_trains[1].departure_time == "15:30"


def test_train_list_select():
    tl = TrainList()
    tl.add(Train("Москва", "123", "15:30"))
    tl.add(Train("Санкт-Петербург", "456", "08:15"))
    tl.add(Train("Москва", "789", "12:00"))
    found = tl.select("москва")
    assert len(found) == 2
    assert tl.select("Казань") == []


def test_train_list_save_and_load_xml(tmp_path):
    tl = TrainList()
    tl.add(Train("Москва", "123", "15:30"))
    tl.add(Train("Санкт-Петербург", "456", "08:15"))
    xml_file = tmp_path / "trains.xml"
    tl.save(str(xml_file))

    tl2 = TrainList()
    tl2.load(str(xml_file))
    assert len(tl2.trains) == 2
    assert tl2.trains[0].destination == "Москва"
    assert tl2.trains[1].number == "456"


def test_train_list_load_invalid_xml(tmp_path):
    bad_file = tmp_path / "bad.xml"
    bad_file.write_text("<wrong></wrong>", encoding="utf-8")
    tl = TrainList()
    with pytest.raises(DataFormatError):
        tl.load(str(bad_file))


def test_exceptions_classes():
    with pytest.raises(InvalidInputError):
        raise InvalidInputError("bad")
    with pytest.raises(DataFormatError):
        raise DataFormatError()
    with pytest.raises(UnknownCommandError):
        raise UnknownCommandError("xyz")