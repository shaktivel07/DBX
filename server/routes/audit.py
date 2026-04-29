from fastapi import APIRouter
import json
from pathlib import Path

router = APIRouter()

@router.get("/")
async def get_audit_logs():
    log_path = Path(".dbx/audit.log")
    if not log_path.exists():
        return {"logs": []}
    logs = []
    with open(log_path, "r") as f:
        for line in f:
            if line.strip():
                logs.append(json.loads(line))
    return {"logs": logs}
