import importlib

import pytest

from app import config


def reload_config(monkeypatch: pytest.MonkeyPatch, **env: str | None):
    for key, value in env.items():
        if value is None:
            monkeypatch.delenv(key, raising=False)
        else:
            monkeypatch.setenv(key, value)
    return importlib.reload(config)


def test_reads_values_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    module = reload_config(
        monkeypatch,
        DATABASE_URL="postgresql://user:pass@localhost:5432/taskhabit",
        BACKEND_PORT="8001",
    )

    assert module.DATABASE_URL == "postgresql://user:pass@localhost:5432/taskhabit"
    assert module.BACKEND_PORT == 8001


def test_database_url_is_none_when_unset(monkeypatch: pytest.MonkeyPatch) -> None:
    module = reload_config(monkeypatch, DATABASE_URL=None, BACKEND_PORT="8000")

    assert module.DATABASE_URL is None


def test_missing_backend_port_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    with pytest.raises(TypeError):
        reload_config(monkeypatch, BACKEND_PORT=None)


def test_non_numeric_backend_port_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    with pytest.raises(ValueError):
        reload_config(monkeypatch, BACKEND_PORT="not-a-port")
