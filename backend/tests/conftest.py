import importlib
import os
from collections.abc import Iterator

import pytest

os.environ.setdefault("DATABASE_URL", "postgresql://localhost/taskhabit")
os.environ.setdefault("BACKEND_PORT", "8000")

from app import config  # noqa: E402


@pytest.fixture(autouse=True)
def restore_config() -> Iterator[None]:
    yield
    os.environ.setdefault("DATABASE_URL", "postgresql://localhost/taskhabit")
    os.environ.setdefault("BACKEND_PORT", "8000")
    importlib.reload(config)
