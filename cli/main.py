import typer
from cli.commands import init, gen_api, schema, query, seed, ui, system
from core.registry import registry
from core.audit.logger import AuditLogger, SchemaVersioner

# Register core services
registry.register("audit", AuditLogger())
registry.register("versioner", SchemaVersioner())

# Load dynamic plugins
registry.load_plugins()

app = typer.Typer(
    name="dbx",
    help="DBX — Developer layer on top of databases",
    add_completion=False,
)

# Flattened "One-Word" Commands
app.command(name="init")(init.run)
app.command(name="export")(schema.export)
app.command(name="diff")(schema.diff)
app.command(name="generate")(gen_api.run)
app.command(name="analyze")(query.run)
app.command(name="seed")(seed.run)
app.command(name="ui")(ui.run)
app.command(name="validate")(system.validate)
app.command(name="version")(system.version)

if __name__ == "__main__":
    app()
