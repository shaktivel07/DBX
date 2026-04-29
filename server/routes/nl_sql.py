from fastapi import APIRouter, Body
import json
from pathlib import Path
from core.nl_sql.converter import NLToSQLConverter

router = APIRouter()

@router.post("/convert")
async def convert_nl_to_sql(prompt: str = Body(..., embed=True)):
    schema_path = Path(".dbx/schema.json")
    if not schema_path.exists():
        return {"error": "Schema not found"}
    with open(schema_path, "r") as f:
        schema = json.load(f)
        
    converter = NLToSQLConverter()
    return await converter.convert(prompt, schema)
