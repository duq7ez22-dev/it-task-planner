import pytest 
from src.tasks import create_task, change_status

def test_create_task():
    task = create_task("Python", "15.12.2026")
    assert task["name"] == "Python"
    assert task["deadline"] == "15.12.2026"
    assert task["status"] == "To Do"

def test_change_status():
    task = create_task("Python", "15.12.2026")
    result = change_status(task, "Готово")
    assert result["status"] == "Готово"

def test_invalid_status():
    task = create_task("Python", "15.12.2026")
    with pytest.raises(ValueError):
        change_status(task, "Ошибка")