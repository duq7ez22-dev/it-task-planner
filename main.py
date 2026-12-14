from datetime import datetime
from src.tasks import create_task, change_status
from src.storage import save_tasks, load_tasks
from src.view import show_tasks, sort_tasks


def main():
    try:
        tasks = load_tasks()
    except (OSError, ValueError):
        print("Ошибка загрузки заданий")
        return

    while True:
        print("\nПланировка IT-заданий")
        print("1. Создать задание")
        print("2. Просмотреть задания")
        print("3. Изменить статус задания")
        print("4. Сортировать задания по сроку")
        print("0. Выход")

        choice = input("Выберите действие: ")

        try:
            if choice == "1":
                name = input("Название задания: ")
                deadline = input("Срок (ДД.ММ.ГГГГ): ")

                datetime.strptime(deadline, "%d.%m.%Y")

                task = create_task(name, deadline)
                tasks.append(task)
                save_tasks(tasks)

                print("Задание создано")

            elif choice == "2":
                show_tasks(tasks)

            elif choice == "3":
                if not tasks:
                    print("Список заданий пуст")
                    continue

                for i, task in enumerate(tasks, 1):
                    print(i, task["name"], task["status"])

                number = int(input("Номер задания: "))

                if not 1 <= number <= len(tasks):
                    print("Неверный номер задания")
                    continue

                statuses = [
                    "Не выполнено",
                    "Выполнено, ожидает проверки",
                    "Выполнено и проверено"
                ]

                for i, status in enumerate(statuses, 1):
                    print(i, status)

                status_number = int(input("Номер статуса: "))

                if not 1 <= status_number <= len(statuses):
                    print("Неверный номер статуса")
                    continue

                change_status(
                    tasks[number - 1],
                    statuses[status_number - 1]
                )

                save_tasks(tasks)
                print("Статус изменён")

            elif choice == "4":
                show_tasks(sort_tasks(tasks))

            elif choice == "0":
                print("Работа завершена")
                break

            else:
                print("Неизвестная команда")

        except ValueError:
            print("Ошибка: проверьте введённые данные")

        except OSError:
            print("Ошибка сохранения заданий")


if __name__ == "__main__":
    main()
