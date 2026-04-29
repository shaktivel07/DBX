import typer
import json
from pathlib import Path
from core.api_generator.builder import APIGenerator

def run():
    """Generate API routes based on schema."""
    schema_path = Path(".dbx/schema.json")
    if not schema_path.exists():
        typer.echo("Error: No schema found. Run 'dbx schema export' first.")
        return
        
    with open(schema_path, "r") as f:
        schema = json.load(f)
        
    generator = APIGenerator(schema)
    output_path = "generated/api/main.py"
    generator.generate(output_path)
    
    typer.echo(f"API generated successfully at {output_path}")
