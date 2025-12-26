import typer
import sys
from typing import Optional
from . import core

app = typer.Typer(help="SMS Gateway Storage CLI")

@app.command("get")
def get_sms():
    """
    Get the list of SMS.
    """
    try:
        sms_list = core.get_sms_list()
        if not sms_list:
            typer.echo("No SMS found in the list.")
            return

        for sms in sms_list:
            typer.echo(f"Number: {sms['number']}, Message: {sms['message']}")
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        sys.exit(1)

@app.command("update")
def update_sms(
    number: str = typer.Argument(..., help="Mobile phone number"),
    message: str = typer.Argument(..., help="Message to be sent")
):
    """
    Update (upsert) an SMS in the list.
    """
    try:
        result = core.update_sms_list(number, message)
        typer.echo(result)
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        sys.exit(1)

@app.command("delete-list")
def delete_list():
    """
    Clear the entire SMS list.
    """
    try:
        result = core.delete_sms_list()
        typer.echo(result)
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        sys.exit(1)

@app.command("delete")
def delete_sms(
    number: str = typer.Argument(..., help="Mobile phone number to delete")
):
    """
    Delete a specific SMS by number.
    """
    try:
        result = core.delete_sms_by_number(number)
        typer.echo(result)
    except Exception as e:
        typer.echo(f"Error: {e}", err=True)
        sys.exit(1)

if __name__ == "__main__":
    app()
