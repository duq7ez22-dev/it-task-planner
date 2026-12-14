def create_task(name, deadline):
    """Создание нового задания."""
    if not name:
        raise ValueError("Название задания не указано")

    return {
        "name": name,
        "deadline": deadline,
        "status": "Не выполнено"
    }


def change_status(task, status):
    """Изменение статуса задания."""
    if status not in [
        "Не выполнено",
        "Выполнено, ожидает проверки",
        "Выполнено и проверено"
    ]:
        raise ValueError("Недопустимый статус")

    task["status"] = status
    return task
