from fastapi import APIRouter, Body
from core.config import Config
from core.db.connector import DBConnector
from core.analyzer.explain import ExplainRunner
from core.analyzer.hints import HintEngine

router = APIRouter()

@router.post("/analyze")
async def analyze_query(query: str = Body(..., embed=True)):
    config = Config()
    connector = DBConnector(config)
    runner = ExplainRunner(connector)
    engine = HintEngine()
    
    plan = await runner.run(query)
    hints = engine.get_hints(plan)
    
    return {"plan": plan, "hints": hints}
