from datetime import datetime


def show_tasks(tasks):
    """Отображение списка заданий."""
    if not tasks:
        print("Список заданий пуст")
        return

    for task in tasks:
        print("Название:", task["name"])
        print("Срок:", task["deadline"])
        print("Статус:", task["status"])
        print("--------------------")


def sort_tasks(tasks):
    """Сортировка заданий по сроку выполнения."""
    return sorted(
        tasks,
        key=lambda task: datetime.strptime(
            task["deadline"], "%d.%m.%Y"
        )
    )
