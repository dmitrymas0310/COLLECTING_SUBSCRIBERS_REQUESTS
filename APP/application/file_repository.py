from pathlib import Path
import json
from typing import Any, Mapping

class FileRepository:
    def __init__(self, base_dir: str | Path) -> None:
        self.base = Path(base_dir)
        self.base.mkdir(parents=True, exist_ok=True)

    def save_json(self, filename: str, payload: Mapping[str, Any]) -> Path:
        path = self.base / filename
        with path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        return path
