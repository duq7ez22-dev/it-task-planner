import pytest
from src.tasks import create_task, change_status


def test_create_task():
    task = create_task("Python", "15.12.2026")

    assert task["name"] == "Python"
    assert task["deadline"] == "15.12.2026"
    assert task["status"] == "Не выполнено"


def test_change_status():
    task = create_task("Python", "15.12.2026")

    change_status(task, "Выполнено, ожидает проверки")
    assert task["status"] == "Выполнено, ожидает проверки"

    change_status(task, "Выполнено и проверено")
    assert task["status"] == "Выполнено и проверено"


def test_invalid_status():
    task = create_task("Python", "15.12.2026")

    with pytest.raises(ValueError):
        change_status(task, "Ошибка")
