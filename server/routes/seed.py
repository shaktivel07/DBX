from fastapi import APIRouter, Body
from core.seed.generator import SeedGenerator

router = APIRouter()

@router.post("/")
async def generate_seed(table_schema: list = Body(...), count: int = Body(...)):
    generator = SeedGenerator()
    data = generator.generate(table_schema, count)
    return {"data": data}
