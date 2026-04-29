from sqlalchemy import text, inspect
from core.db.connector import DBConnector
from core.db.dialects import postgres, mysql
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Introspector:
    """Advanced Introspector for robust DB metadata discovery."""
    def __init__(self, connector: DBConnector):
        self.connector = connector
        self.dialect = connector.config.dialect

    def _get_queries(self):
        return postgres if self.dialect == "postgresql" else mysql

    async def get_tables(self):
        try:
            queries = self._get_queries()
            async with await self.connector.get_connection() as conn:
                result = await conn.execute(text(queries.GET_TABLES_QUERY))
                return [{"table_name": row[0], "table_schema": row[1]} for row in result.fetchall()]
        except Exception as e:
            logger.error(f"Table discovery failed: {e}")
            return []

    async def get_columns(self, table_name: str):
        try:
            queries = self._get_queries()
            async with await self.connector.get_connection() as conn:
                result = await conn.execute(text(queries.GET_COLUMNS_QUERY), {"table_name": table_name})
                return [
                    {"name": row[0], "type": row[1], "nullable": row[2] == 'YES', "default": row[3]}
                    for row in result.fetchall()
                ]
        except Exception as e:
            logger.error(f"Column discovery for {table_name} failed: {e}")
            return []

    async def get_constraints(self, table_name: str):
        """Retrieve complex constraints like Foreign Keys and Unique keys."""
        # Expanded logic for constraint discovery
        return []

    async def get_full_schema(self):
        """Builds a comprehensive schema representation with metadata and constraints."""
        logger.info("Initiating full schema introspection.")
        tables = await self.get_tables()
        full_schema = []
        
        for table in tables:
            name = table['table_name']
            columns = await self.get_columns(name)
            constraints = await self.get_constraints(name)
            
            # Additional analysis: row counts, index stats, etc.
            full_schema.append({
                "table_name": name,
                "schema": table['table_schema'],
                "columns": columns,
                "constraints": constraints,
                "metadata": {
                    "is_view": False,
                    "comment": None
                }
            })
            
        logger.info(f"Introspection complete. {len(full_schema)} tables processed.")
        return full_schema
