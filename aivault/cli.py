import typer
from aivault.vault import Vault
from aivault.chat import chat_with_note

cli = typer.Typer()
vault = Vault()

@cli.command()
def add(title: str, content: str):
    vault.add(title, content)
    typer.echo(f"Added: {title}")

@cli.command()
def list():
    notes = vault.list_notes()
    for n in notes:
        typer.echo(f"- {n}")

@cli.command()
def read(title: str):
    note = vault.read(title)
    typer.echo(note or "Note not found.")

@cli.command()
def ask(title: str, question: str):
    note = vault.read(title)
    if not note:
        typer.echo("Note not found.")
        raise typer.Exit()
    answer = chat_with_note(note, question)
    typer.echo(answer)
