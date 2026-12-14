from time import perf_counter
from src import storage
from src.tasks import create_task
from src.view import show_tasks


def test_performance(tmp_path, monkeypatch):
    monkeypatch.setattr(
        storage, "FILE_PATH", tmp_path / "tasks.json"
    )

    tasks = []

    for i in range(100):
        tasks.append(
            create_task(f"Задание {i + 1}", "20.12.2026")
        )

    storage.save_tasks(tasks)

    start = perf_counter()

    loaded_tasks = storage.load_tasks()
    show_tasks(loaded_tasks)

    end = perf_counter()

    elapsed = end - start

    print(f"Время выполнения: {elapsed:.6f} сек.")

    assert len(loaded_tasks) == 100
    assert elapsed <= 2
