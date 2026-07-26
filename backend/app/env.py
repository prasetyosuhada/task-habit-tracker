import os


class MissingEnvironmentVariable(RuntimeError):
    def __init__(self, name: str) -> None:
        super().__init__(f"Missing required environment variable: {name}")


def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if value is None:
        raise MissingEnvironmentVariable(name)
    return value


def get_int_env(name: str, default: int | None = None) -> int:
    value = os.getenv(name)
    if value is None or value == "":
        if default is None:
            raise MissingEnvironmentVariable(name)
        return default
    return int(value)
