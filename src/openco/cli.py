import typer

from openco import __version__

app = typer.Typer(
    name="openco",
    help="Query and extract open data from Colombian sources (datos.gov.co, DANE).",
    no_args_is_help=True,
)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"openco {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False, "--version", callback=_version_callback, is_eager=True,
        help="Show the openco version and exit.",
    ),
) -> None:
    """openco: queryable access to Colombian open data."""
