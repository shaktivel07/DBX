import typer
import uvicorn

def run(port: int = typer.Option(7731, help="Port to run the UI server on")):
    """Start DBX web UI."""
    typer.echo(f"Starting UI server on http://localhost:{port}")
    uvicorn.run("server.main:app", host="0.0.0.0", port=port, reload=True)
