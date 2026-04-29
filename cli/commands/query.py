import typer
import asyncio
from rich.console import Console
from core.config import Config
from core.db.connector import DBConnector
from core.analyzer.explain import ExplainRunner
from core.analyzer.hints import HintEngine

console = Console()

def run(query_file: str = typer.Option(None, "--file"), query: str = typer.Option(None, "--query")):
    """Analyze SQL query performance."""
    if not query and not query_file:
        console.print("[red]Error: Provide --query or --file.[/red]")
        return
        
    if query_file:
        with open(query_file, "r") as f:
            query = f.read()
            
    asyncio.run(_analyze(query))

async def _analyze(query: str):
    config = Config()
    connector = DBConnector(config)
    runner = ExplainRunner(connector)
    engine = HintEngine()
    
    plan = await runner.run(query)
    hints = engine.get_hints(plan)
    
    console.print("[bold]Query Plan Diagnostics:[/bold]")
    console.print(plan)
    
    if hints:
        console.print("\n[bold yellow]Optimization Hints:[/bold yellow]")
        for hint in hints:
            console.print(f"- {hint}")
