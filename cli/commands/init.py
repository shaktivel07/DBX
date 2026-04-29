import typer
import json
import os
from pathlib import Path
from rich.console import Console

console = Console()

def run(db_url: str = typer.Option(None, "--url", help="Database connection URL")):
    """Initialize DBX configuration."""
    if not db_url:
        db_url = os.getenv("DBX_DATABASE_URL")
    
    if not db_url:
        db_url = typer.prompt("Please enter your database connection URL (e.g., postgresql://user:pass@localhost:5432/db)")
    
    # Simple validation/test could go here
    
    config_dir = Path(".dbx")
    config_dir.mkdir(exist_ok=True)
    
    config = {
        "database_url": db_url,
        "dialect": "postgresql" if "postgresql" in db_url else "mysql"
    }
    
    with open(config_dir / "config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    console.print(f"[green]Successfully initialized DBX. Configuration saved to .dbx/config.json[/green]")
