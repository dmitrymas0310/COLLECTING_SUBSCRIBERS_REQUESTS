from uuid import uuid4
from datetime import datetime, timezone
from pathlib import Path
from .file_repository import FileRepository 
from ..schemas.appeal_model import AppealIn

class AppealService:
    def __init__(self, data_dir: str | Path = "data") -> None:
        self.repo = FileRepository(data_dir)

    def create(self, appeal: AppealIn) -> Path:
        payload = appeal.model_dump()
        payload["_saved_at"] = datetime.now(timezone.utc).isoformat()
        filename = f"{appeal.surname}_{appeal.name}_{uuid4().hex}.json"
        return self.repo.save_json(filename, payload)
