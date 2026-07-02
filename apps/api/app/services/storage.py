from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from uuid import uuid4

from app.core.config import settings


class StorageService(ABC):
    @abstractmethod
    def save_text(self, namespace: str, content: str, suffix: str = ".txt") -> str:
        raise NotImplementedError


class LocalStorageService(StorageService):
    def __init__(self, root: str | None = None) -> None:
        self.root = Path(root or settings.storage_root)
        self.root.mkdir(parents=True, exist_ok=True)

    def save_text(self, namespace: str, content: str, suffix: str = ".txt") -> str:
        folder = self.root / namespace
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"{uuid4().hex}{suffix}"
        path.write_text(content, encoding="utf-8")
        return str(path)
