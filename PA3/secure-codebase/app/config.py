# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
from dataclasses import dataclass
from pathlib import Path
import os


@dataclass(frozen=True)
class Settings:
    database_url: str
    storage_dir: Path
    jwks_path: Path
    encryption_key_path: Path
    issuer: str = "http://localhost:9000"
    audience: str = "cs763-api"
    max_file_bytes: int = 4 * 1024 * 1024
    max_project_bytes: int = 16 * 1024 * 1024
    max_archive_bytes: int = 16 * 1024 * 1024
    max_artifacts: int = 100
    max_body_bytes: int = 5 * 1024 * 1024
    max_concurrent_requests: int = 16

    @classmethod
    def from_env(cls):
        required = ("JWT_JWKS_FILE", "ENCRYPTION_KEY_FILE")
        if any(not os.getenv(name) for name in required):
            raise RuntimeError("JWT_JWKS_FILE and ENCRYPTION_KEY_FILE are required")
        return cls(
            database_url=os.getenv("DATABASE_URL", "sqlite:///./secure.db"),
            storage_dir=Path(os.getenv("STORAGE_DIR", "./data/manuscripts")),
            jwks_path=Path(os.environ["JWT_JWKS_FILE"]),
            encryption_key_path=Path(os.environ["ENCRYPTION_KEY_FILE"]),
            issuer=os.getenv("JWT_ISSUER", "http://localhost:9000"),
            audience=os.getenv("JWT_AUDIENCE", "cs763-api"),
        )
