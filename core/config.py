import json
from pathlib import Path
from typing import Dict, Any

class Config:
    def __init__(self, config_path: str = ".dbx/config.json"):
        self.config_path = Path(config_path)
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        if not self.config_path.exists():
            return {}
        with open(self.config_path, "r") as f:
            return json.load(f)

    @property
    def database_url(self) -> str:
        return self.data.get("database_url", "")

    @property
    def dialect(self) -> str:
        return self.data.get("dialect", "postgresql")
