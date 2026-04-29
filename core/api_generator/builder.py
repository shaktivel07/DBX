import os
import logging
from jinja2 import Template
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIGenerator:
    """Advanced Generator for creating robust CRUD APIs."""
    def __init__(self, schema):
        self.schema = schema
        self.template_path = Path(__file__).parent / "templates" / "api_template.py.j2"

    def _map_db_type_to_pydantic(self, db_type):
        """Maps DB types to Pydantic/Python types."""
        type_map = {
            "integer": "int",
            "text": "str",
            "boolean": "bool",
            "uuid": "str",
            "timestamp": "datetime"
        }
        return type_map.get(db_type.lower(), "Any")

    def _prepare_table_metadata(self, table):
        """Processes table metadata for template injection."""
        logger.info(f"Processing metadata for table: {table['table_name']}")
        columns = []
        for col in table.get('columns', []):
            columns.append({
                "name": col['name'],
                "type": self._map_db_type_to_pydantic(col['type']),
                "nullable": col['nullable']
            })
        return {
            "table_name": table['table_name'],
            "columns": columns,
            "pk": "id"  # Simplified for MVP
        }

    def generate(self, output_path: str):
        """Generate high-quality API code."""
        try:
            logger.info("Starting API generation process.")
            if not self.template_path.exists():
                raise FileNotFoundError(f"Template missing: {self.template_path}")
            
            with open(self.template_path, "r") as f:
                template = Template(f.read())
            
            processed_tables = [self._prepare_table_metadata(t) for t in self.schema.get('tables', [])]
            
            code = template.render(tables=processed_tables)
            
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "w") as f:
                f.write(code)
            
            logger.info(f"API successfully generated at {output_path}")
        except Exception as e:
            logger.error(f"API generation failed: {e}")
            raise
