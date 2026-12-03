import typer

from glpi_assistant.config import Settings
from glpi_assistant.glpi import GlpiClient

app = typer.Typer(no_args_is_help=True)


@app.callback()
def main() -> None:
    """Work assistant for GLPI."""


@app.command()
def whoami() -> None:
    """Check the GLPI connection and show the logged-in user."""
    with GlpiClient(Settings()) as glpi:
        session = glpi.get("/session")
    typer.echo(f"Connected as {session['name']} (id {session['user_id']})")
