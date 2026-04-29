import json
import logging
from sqlalchemy import text
from core.db.connector import DBConnector

logger = logging.getLogger(__name__)

class ExplainRunner:
    """Robust engine for database query plan execution and analysis."""
    def __init__(self, connector: DBConnector):
        self.connector = connector

    async def run(self, query: str):
        """Execute EXPLAIN ANALYZE and structure performance data."""
        if not query.strip().upper().startswith("SELECT"):
            logger.warning("Query analysis only supports SELECT statements.")
            return {"error": "Only SELECT queries are supported for analysis."}
            
        try:
            logger.info(f"Analyzing query: {query[:50]}...")
            async with await self.connector.get_connection() as conn:
                result = await conn.execute(text(f"EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) {query}"))
                plan_json = result.scalar()
                
                parsed_plan = json.loads(plan_json)
                return self._enrich_plan(parsed_plan)
        except Exception as e:
            logger.error(f"Failed to execute query plan: {e}")
            return {"error": str(e)}

    def _enrich_plan(self, plan):
        """Enriches raw plan data with summary statistics."""
        # This can be expanded to calculate total time, memory, etc.
        logger.info("Enriching execution plan data.")
        return plan
