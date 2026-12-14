from src import storage


def test_save_tasks(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "FILE_PATH",
                        tmp_path / "tasks.json")

    tasks = [{"name": "Python", "deadline": "15.12.2026"}]

    assert storage.save_tasks(tasks) is True
    assert storage.FILE_PATH.exists()


def test_load_tasks(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "FILE_PATH",
                        tmp_path / "tasks.json")

    tasks = [{"name": "Python", "deadline": "15.12.2026"}]

    storage.save_tasks(tasks)
    assert storage.load_tasks() == tasks


def test_empty_storage(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "FILE_PATH",
                        tmp_path / "tasks.json")

    assert storage.load_tasks() == []
