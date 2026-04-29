import typer
import sys
import asyncio
from core.config import Config
from core.db.connector import DBConnector
from sqlalchemy import text

app = typer.Typer()

@app.command()
def validate():
    """Test configuration and DB connection."""
    config = Config()
    if not config.database_url:
        typer.echo("Error: DBX_DATABASE_URL not set in .dbx/config.json")
        raise typer.Exit(code=1)
    
    typer.echo("Validating connection...")
    async def _test():
        try:
            connector = DBConnector(config)
            async with await connector.get_connection() as conn:
                await conn.execute(text("SELECT 1"))
            typer.echo("Connection successful!")
        except Exception as e:
            typer.echo(f"Connection failed: {e}")
            raise typer.Exit(code=1)
            
    asyncio.run(_test())

@app.command()
def version():
    """Print version info."""
    typer.echo(f"DBX version 0.1.0")
    typer.echo(f"Python version {sys.version}")
