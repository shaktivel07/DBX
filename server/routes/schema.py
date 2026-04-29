from fastapi import APIRouter, Body
import json
from pathlib import Path
from sqlalchemy import text
from core.config import Config
from core.db.connector import DBConnector

router = APIRouter()

@router.get("/")
async def get_schema():
    schema_path = Path(".dbx/schema.json")
    if not schema_path.exists():
        return {"error": "Schema not found"}
    with open(schema_path, "r") as f:
        return json.load(f)

@router.post("/create-table")
async def create_table(table_name: str = Body(...), columns: list = Body(...)):
    # Simple DDL builder
    col_defs = [f"{c['name']} {c['type']}" for c in columns]
    ddl = f"CREATE TABLE {table_name} ({', '.join(col_defs)});"
    
    config = Config()
    connector = DBConnector(config)
    async with await connector.get_connection() as conn:
        await conn.execute(text(ddl))
        await conn.commit()
    return {"status": "table created"}
