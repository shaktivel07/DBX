import typer
import json
from pathlib import Path
from core.seed.generator import SeedGenerator

def run(table: str = typer.Option(..., "--table"), rows: int = typer.Option(10, "--rows")):
    """Seed database with fake data."""
    schema_path = Path(".dbx/schema.json")
    if not schema_path.exists():
        typer.echo("Error: Schema not found. Run 'dbx schema export' first.")
        return
        
    with open(schema_path, "r") as f:
        schema = json.load(f)
        
    table_meta = next((t for t in schema.get('tables', []) if t['table_name'] == table), None)
    if not table_meta:
        typer.echo(f"Error: Table {table} not found.")
        return
        
    generator = SeedGenerator()
    data = generator.generate(table_meta.get('columns', []), rows)
    
    typer.echo(f"Generated {rows} rows for table {table}:")
    typer.echo(json.dumps(data, indent=2))
