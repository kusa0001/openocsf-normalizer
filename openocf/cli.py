"""Command-line interface for OpenOCSF Normalizer."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import typer

from openocsf import __version__
from openocsf.normalizer import Normalizer

app = typer.Typer(
    name="openocsf",
    help="OpenOCSF Normalizer — convert raw security telemetry into validated OCSF events.",
    add_completion=False,
)


def version_callback(value: bool) -> None:
    if value:
        typer.echo(f"openocsf-normalizer {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: Optional[bool] = typer.Option(
        None,
        "--version",
        "-v",
        callback=version_callback,
        is_eager=True,
        help="Show version and exit.",
    ),
) -> None:
    """OpenOCSF Normalizer CLI."""


@app.command()
def convert(
    source: str = typer.Option("sentinelone", "--source", "-s", help="Vendor source (e.g. sentinelone)"),
    input_path: Path = typer.Option(..., "--input", "-i", help="Input file (JSON or NDJSON)"),
    output_path: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path"),
    format: str = typer.Option("json", "--format", "-f", help="Output format: json | ndjson | parquet"),
) -> None:
    """Convert raw events into OCSF format."""
    typer.echo(f"Source: {source}")
    typer.echo(f"Input:  {input_path}")
    typer.echo(f"Format: {format}")

    # TODO: implement real conversion
    normalizer = Normalizer(source=source)

    if not input_path.exists():
        typer.echo(f"Error: input file not found: {input_path}", err=True)
        raise typer.Exit(code=1)

    # Placeholder
    typer.echo("Conversion engine not yet implemented.")
    typer.echo("This is a skeleton CLI — core mapping logic coming next.")


if __name__ == "__main__":
    app()
