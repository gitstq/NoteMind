#!/usr/bin/env python3
"""
Command Line Interface for NoteMind
"""

import sys
import click
from pathlib import Path
from typing import Optional

from . import __version__
from .note import NoteManager
from .config import get_config


@click.group(invoke_without_command=True)
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
@click.option("--version", "-v", is_flag=True, help="Show version")
@click.pass_context
def cli(ctx, config, version):
    """NoteMind - AI-Powered Terminal Markdown Note Manager"""
    if version:
        click.echo(f"NoteMind v{__version__}")
        sys.exit(0)
    
    if ctx.invoked_subcommand is None:
        # Launch TUI if no subcommand
        from .tui import run_tui
        run_tui(config)


@cli.command()
@click.argument("title")
@click.option("--content", "-t", default="", help="Note content")
@click.option("--tag", "-g", multiple=True, help="Tags for the note")
@click.option("--template", "-p", type=click.Choice(["standard", "meeting", "daily", "idea"]), 
              default="standard", help="Note template")
@click.option("--editor", "-e", is_flag=True, help="Open in editor immediately")
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def new(title, content, tag, template, editor, config):
    """Create a new note"""
    manager = NoteManager(config)
    
    note = manager.create_note(
        title=title,
        content=content,
        tags=list(tag) if tag else None,
        template=template
    )
    
    click.echo(f"✅ Created note: {note.title}")
    click.echo(f"   File: {note.filepath}")
    
    if note.tags:
        click.echo(f"   Tags: {', '.join(f'#{t}' for t in note.tags)}")
    
    if editor:
        manager.open_note(note.id)
        click.echo("✏️  Opened in editor")


@cli.command()
@click.argument("content", nargs=-1, required=True)
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def quick(content, config):
    """Create a quick note from command line"""
    manager = NoteManager(config)
    
    text = " ".join(content)
    note = manager.quick_note(text)
    
    click.echo(f"✅ Quick note created: {note.title}")
    click.echo(f"   File: {note.filepath}")


@cli.command()
@click.option("--limit", "-l", default=20, help="Number of notes to show")
@click.option("--tag", "-g", help="Filter by tag")
@click.option("--search", "-s", help="Search query")
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def list(limit, tag, search, config):
    """List all notes"""
    manager = NoteManager(config)
    
    if search:
        results = manager.search_notes(search, limit=limit)
        notes = [note for note, _ in results]
    else:
        notes = manager.list_notes(limit=limit, tag=tag)
    
    if not notes:
        click.echo("No notes found.")
        return
    
    click.echo(f"\n{'ID':<6} {'Title':<40} {'Updated':<20} {'Tags'}")
    click.echo("-" * 90)
    
    for note in notes:
        title = note.title[:37] + "..." if len(note.title) > 40 else note.title
        updated = note.updated_at[:16] if note.updated_at else "N/A"
        tags = ", ".join(note.tags[:3]) if note.tags else ""
        click.echo(f"{note.id:<6} {title:<40} {updated:<20} {tags}")


@cli.command()
@click.argument("note_id", type=int)
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def open(note_id, config):
    """Open a note in the configured editor"""
    manager = NoteManager(config)
    
    note = manager.open_note(note_id)
    if note:
        click.echo(f"✏️  Opened: {note.title}")
    else:
        click.echo(f"❌ Note not found: {note_id}")
        sys.exit(1)


@cli.command()
@click.argument("note_id", type=int)
@click.option("--yes", "-y", is_flag=True, help="Skip confirmation")
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def delete(note_id, yes, config):
    """Delete a note"""
    manager = NoteManager(config)
    
    note = manager.get_note(note_id)
    if not note:
        click.echo(f"❌ Note not found: {note_id}")
        sys.exit(1)
    
    if not yes:
        click.confirm(f"Delete '{note.title}'?", abort=True)
    
    manager.delete_note(note_id)
    click.echo(f"🗑️  Deleted: {note.title}")


@cli.command()
@click.argument("query")
@click.option("--limit", "-l", default=10, help="Number of results")
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def search(query, limit, config):
    """Search notes"""
    manager = NoteManager(config)
    
    results = manager.search_notes(query, limit=limit)
    
    if not results:
        click.echo("No results found.")
        return
    
    click.echo(f"\n{'ID':<6} {'Score':<8} {'Title':<40} {'Tags'}")
    click.echo("-" * 80)
    
    for note, score in results:
        title = note.title[:37] + "..." if len(note.title) > 40 else note.title
        tags = ", ".join(note.tags[:3]) if note.tags else ""
        click.echo(f"{note.id:<6} {score:.3f}    {title:<40} {tags}")


@cli.command()
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def tags(config):
    """List all tags"""
    manager = NoteManager(config)
    
    tags = manager.get_tags()
    
    if not tags:
        click.echo("No tags found.")
        return
    
    click.echo(f"\n{'Tag':<20} {'Count'}")
    click.echo("-" * 30)
    
    for tag in tags:
        click.echo(f"#{tag['name']:<19} {tag['count']}")


@cli.command()
@click.argument("note_id", type=int)
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def related(note_id, config):
    """Show related notes"""
    manager = NoteManager(config)
    
    note = manager.get_note(note_id)
    if not note:
        click.echo(f"❌ Note not found: {note_id}")
        sys.exit(1)
    
    related_notes = manager.get_related_notes(note_id)
    
    if not related_notes:
        click.echo("No related notes found.")
        return
    
    click.echo(f"\nNotes related to '{note.title}':\n")
    click.echo(f"{'ID':<6} {'Title':<40} {'Tags'}")
    click.echo("-" * 70)
    
    for related in related_notes:
        title = related.title[:37] + "..." if len(related.title) > 40 else related.title
        tags = ", ".join(related.tags[:3]) if related.tags else ""
        click.echo(f"{related.id:<6} {title:<40} {tags}")


@cli.command()
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def stats(config):
    """Show statistics"""
    manager = NoteManager(config)
    
    stats = manager.get_stats()
    
    click.echo("\n📊 NoteMind Statistics")
    click.echo("=" * 40)
    click.echo(f"📝 Total Notes:    {stats['notes']}")
    click.echo(f"🏷️  Total Tags:     {stats['tags']}")
    click.echo(f"🔗 Total Links:    {stats['links']}")
    click.echo(f"📁 Notes Directory: {stats['notes_dir']}")
    click.echo(f"🤖 AI Features:    {'Enabled' if stats['ai_enabled'] else 'Disabled'}")


@cli.command()
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def sync(config):
    """Sync filesystem with database"""
    manager = NoteManager(config)
    
    click.echo("🔄 Syncing notes...")
    result = manager.sync()
    
    click.echo(f"✅ Sync complete!")
    click.echo(f"   Added:   {result['added']}")
    click.echo(f"   Updated: {result['updated']}")
    click.echo(f"   Removed: {result['removed']}")


@cli.command()
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def config_cmd(config):
    """Show configuration"""
    cfg = get_config(config)
    
    click.echo("\n⚙️  NoteMind Configuration")
    click.echo("=" * 40)
    click.echo(f"Config file: {cfg.config_path}")
    click.echo(f"Notes dir:   {cfg.notes_dir}")
    click.echo(f"Database:    {cfg.db_path}")
    click.echo(f"Editor:      {cfg.editor}")
    click.echo(f"AI enabled:  {cfg.ai_enabled}")


@cli.command()
@click.argument("note_id", type=int)
@click.option("--config", "-c", type=click.Path(), help="Path to config file")
def show(note_id, config):
    """Show note content"""
    manager = NoteManager(config)
    
    note = manager.get_note(note_id)
    if not note:
        click.echo(f"❌ Note not found: {note_id}")
        sys.exit(1)
    
    click.echo(f"\n# {note.title}\n")
    click.echo(f"**Created:** {note.created_at}")
    click.echo(f"**Updated:** {note.updated_at}")
    if note.tags:
        click.echo(f"**Tags:** {', '.join(f'#{t}' for t in note.tags)}")
    if note.summary:
        click.echo(f"**Summary:** {note.summary}")
    click.echo(f"**File:** {note.filepath}")
    click.echo("\n" + "-" * 50 + "\n")
    click.echo(note.content)


@cli.command()
def init():
    """Initialize NoteMind configuration"""
    cfg = get_config()
    
    # Create directories
    cfg.notes_dir.mkdir(parents=True, exist_ok=True)
    cfg.db_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save default config
    cfg.save()
    
    click.echo("✅ NoteMind initialized!")
    click.echo(f"   Notes directory: {cfg.notes_dir}")
    click.echo(f"   Config file:     {cfg.config_path}")
    click.echo(f"\n🚀 Get started with: notemind new \"My First Note\"")


# Entry point
def main():
    """Main entry point"""
    cli()