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

app.command(name="init")(init.run)
app.command(name="gen-api")(gen_api.run)
app.add_typer(schema.app, name="schema")
app.command(name="query")(query.run)
app.command(name="seed")(seed.run)
app.command(name="ui")(ui.run)
app.add_typer(system.app, name="system")

if __name__ == "__main__":
    app()
