from src.view import show_tasks, sort_tasks


def test_show_tasks(capsys):
    tasks = [
        {
            "name": "Python",
            "deadline": "15.12.2026",
            "status": "Не выполнено"
        }
    ]

    show_tasks(tasks)
    output = capsys.readouterr().out

    assert "Python" in output
    assert "15.12.2026" in output
    assert "Не выполнено" in output


def test_empty_tasks(capsys):
    show_tasks([])

    output = capsys.readouterr().out
    assert "Список заданий пуст" in output


def test_sort_tasks():
    tasks = [
        {"name": "Python", "deadline": "20.12.2026"},
        {"name": "Linux", "deadline": "15.12.2026"},
        {"name": "SQL", "deadline": "18.12.2026"}
    ]

    result = sort_tasks(tasks)

    assert result[0]["name"] == "Linux"
    assert result[1]["name"] == "SQL"
    assert result[2]["name"] == "Python"
