import os


class ConfigError(RuntimeError):
    """Raised when the application configuration is missing or invalid."""


def _require(name: str) -> str:
    value = os.getenv(name)
    if value is None or not value.strip():
        raise ConfigError(
            f"Required environment variable {name} is not set. "
            "See .env.example for the expected configuration."
        )
    return value.strip()


def _require_int(name: str) -> int:
    value = _require(name)
    try:
        return int(value)
    except ValueError as exc:
        raise ConfigError(
            f"Environment variable {name} must be an integer, got {value!r}."
        ) from exc


DATABASE_URL = _require("DATABASE_URL")
BACKEND_PORT = _require_int("BACKEND_PORT")
