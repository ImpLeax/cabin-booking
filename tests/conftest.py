import pytest


@pytest.fixture(autouse=True)
def temporary_database(tmp_path, monkeypatch):
    monkeypatch.setenv("CABIN_DB", str(tmp_path / "test.db"))
