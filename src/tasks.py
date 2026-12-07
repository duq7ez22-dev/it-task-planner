def create_task(name, deadline):
    """Создание нового задания."""
    if not name:
        raise ValueError("Название задания не указано")

    return {
        "name": name,
        "deadline": deadline,
        "status": "To Do"
    }

def change_status(task, status):
    """Изменение статуса задания."""
    if status not in ["To Do", "В работе", "Готово"]:
        raise ValueError("Недопустимый статус")

    task["status"] = status
    return task