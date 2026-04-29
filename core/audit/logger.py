import json
from datetime import datetime
from pathlib import Path

class AuditLogger:
    def __init__(self):
        self.log_path = Path(".dbx/audit.log")

    def log(self, action, details):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "action": action,
            "details": details
        }
        with open(self.log_path, "a") as f:
            f.write(json.dumps(entry) + "\n")

class SchemaVersioner:
    def __init__(self):
        self.versions_dir = Path(".dbx/versions")

    def commit(self, schema_data, message):
        timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
        version_file = self.versions_dir / f"schema_{timestamp}.json"
        
        with open(version_file, "w") as f:
            json.dump({
                "message": message,
                "timestamp": timestamp,
                "schema": schema_data
            }, f, indent=2)
        return version_file.name
