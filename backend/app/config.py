import os


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def _split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
IS_PRODUCTION = ENVIRONMENT == "production"

DATABASE_URL = _require("DATABASE_URL")
BACKEND_PORT = int(os.getenv("BACKEND_PORT", "8000"))

CORS_ALLOW_ORIGINS = _split_csv(
    os.getenv("CORS_ALLOW_ORIGINS", "http://localhost:5173")
)

if "*" in CORS_ALLOW_ORIGINS and IS_PRODUCTION:
    raise RuntimeError("CORS_ALLOW_ORIGINS must not be a wildcard in production")
