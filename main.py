import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

import click
from agents.orchestrator import OrchestratorAgent
import os

orchestrator = OrchestratorAgent()

@click.group()
def cli():
    pass

@cli.command()
@click.argument('file_path')
def upload(file_path):
    """Upload and process a document"""
    if not os.path.exists(file_path):
        click.echo("File not found")
        return
    orchestrator.add_document(file_path)
    click.echo("Document uploaded and processed")

@cli.command()
@click.argument('query')
def generate(query):
    """Generate notes for a query"""
    notes = orchestrator.generate_notes(query)
    click.echo(notes)

@cli.command()
@click.argument('feedback')
def feedback(feedback):
    """Add feedback to improve the system"""
    orchestrator.add_feedback(feedback)
    click.echo("Feedback processed")

if __name__ == "__main__":
    cli()