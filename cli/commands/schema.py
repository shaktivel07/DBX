import typer
import json
import asyncio
from pathlib import Path
from datetime import datetime
from rich.console import Console
from core.config import Config
from core.db.connector import DBConnector
from core.db.introspect import Introspector
from core.diff.schema_diff import SchemaDiffer
from core.audit.logger import SchemaVersioner
from core.registry import registry

app = typer.Typer()
console = Console()

async def _export(message: str):
    config = Config()
    connector = DBConnector(config)
    introspector = Introspector(connector)
    
    # Retrieve versioner from registry
    versioner = registry.get("versioner")
    
    schema = await introspector.get_full_schema()
    
    output = {
        "generated_at": datetime.utcnow().isoformat(),
        "database": config.database_url.split('/')[-1],
        "dialect": config.dialect,
        "tables": schema
    }
    
    # Save current
    dbx_dir = Path(".dbx")
    with open(dbx_dir / "schema.json", "w") as f:
        json.dump(output, f, indent=2)
    
    # Commit version
    v_file = versioner.commit(output, message)
    
    # Log audit
    audit = registry.get("audit")
    if audit:
        audit.log("schema_export", {"version": v_file, "message": message})
    
    typer.echo(f"Schema exported and versioned: {v_file}")

@app.command(name="export")
def export(message: str = typer.Option("Auto-export", "--message")):
    """Export schema to .dbx/schema.json and commit to versions."""
    asyncio.run(_export(message))

@app.command(name="diff")
def diff():
    """Diff schema changes."""
    dbx_dir = Path(".dbx")
    schema_path = dbx_dir / "schema.json"
    prev_path = dbx_dir / "schema.prev.json"
    
    if not schema_path.exists() or not prev_path.exists():
        console.print("[red]Error: Both schema.json and schema.prev.json are required for diffing.[/red]")
        return
        
    with open(prev_path, "r") as f:
        schema_prev = json.load(f)
    with open(schema_path, "r") as f:
        schema_curr = json.load(f)
        
    differ = SchemaDiffer()
    diffs = differ.diff(schema_prev, schema_curr)
    
    if not any(diffs.values()):
        console.print("[green]No schema changes detected.[/green]")
        return
        
    if diffs.get("added_tables"):
        console.print(f"[green]Added tables: {', '.join(diffs['added_tables'])}[/green]")
    if diffs.get("removed_tables"):
        console.print(f"[red]Removed tables: {', '.join(diffs['removed_tables'])}[/red]")
    if diffs.get("modified_tables"):
        console.print(f"[yellow]Modified tables: {', '.join(diffs['modified_tables'])}[/yellow]")
