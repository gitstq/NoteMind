#!/usr/bin/env python3
"""
TUI (Terminal User Interface) for NoteMind using Textual
"""

from typing import List, Optional
from datetime import datetime

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import (
    Header, Footer, DataTable, Static, Input, Button,
    ListView, ListItem, Label, Markdown, TabbedContent, TabPane
)
from textual.binding import Binding
from textual.reactive import reactive

from .note import NoteManager
from .database import Note


class NoteListItem(ListItem):
    """Custom list item for notes"""
    
    def __init__(self, note: Note):
        self.note = note
        title = note.title[:40] + "..." if len(note.title) > 40 else note.title
        date = note.updated_at[:10] if note.updated_at else ""
        tags = ", ".join(note.tags[:3]) if note.tags else ""
        super().__init__(Label(f"{title:45} {date:12} {tags}"))


class NoteMindApp(App):
    """NoteMind TUI Application"""
    
    CSS = """
    Screen {
        align: center middle;
    }
    
    #main-container {
        width: 100%;
        height: 100%;
    }
    
    #sidebar {
        width: 35%;
        height: 100%;
        border: solid green;
    }
    
    #content {
        width: 65%;
        height: 100%;
        border: solid blue;
    }
    
    #search-input {
        width: 100%;
    }
    
    #note-list {
        width: 100%;
        height: 1fr;
    }
    
    #note-preview {
        width: 100%;
        height: 1fr;
        padding: 1;
    }
    
    #stats-bar {
        dock: bottom;
        height: 1;
        background: $surface-darken-1;
        color: $text;
        content-align: center middle;
    }
    
    .title {
        text-style: bold;
        color: $text-accent;
    }
    
    .metadata {
        color: $text-muted;
    }
    
    .tag {
        background: $accent;
        color: $text;
        padding: 0 1;
    }
    """
    
    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("n", "new_note", "New Note"),
        Binding("e", "edit_note", "Edit"),
        Binding("d", "delete_note", "Delete"),
        Binding("s", "search", "Search"),
        Binding("r", "refresh", "Refresh"),
        Binding("?", "help", "Help"),
    ]
    
    selected_note: reactive[Optional[Note]] = reactive(None)
    notes: reactive[List[Note]] = reactive([])
    
    def __init__(self, note_manager: NoteManager):
        self.note_manager = note_manager
        super().__init__()
    
    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        
        with Horizontal(id="main-container"):
            # Sidebar with search and note list
            with Vertical(id="sidebar"):
                yield Input(placeholder="Search notes...", id="search-input")
                yield ListView(id="note-list")
            
            # Content area with note preview
            with Vertical(id="content"):
                yield Static("Select a note to preview", id="note-preview")
        
        yield Static("Ready", id="stats-bar")
        yield Footer()
    
    def on_mount(self) -> None:
        """Called when app is mounted"""
        self.load_notes()
        self.update_stats()
    
    def load_notes(self) -> None:
        """Load notes into the list"""
        self.notes = self.note_manager.list_notes(limit=100)
        note_list = self.query_one("#note-list", ListView)
        note_list.clear()
        
        for note in self.notes:
            note_list.append(NoteListItem(note))
    
    def watch_selected_note(self, note: Optional[Note]) -> None:
        """Update preview when selection changes"""
        preview = self.query_one("#note-preview", Static)
        
        if note:
            # Build preview content
            content = f"""
# {note.title}

**Created:** {note.created_at[:19] if note.created_at else 'Unknown'}  
**Updated:** {note.updated_at[:19] if note.updated_at else 'Unknown'}

**Tags:** {', '.join(f'#{tag}' for tag in note.tags) if note.tags else 'None'}

---

{note.content[:2000]}{'...' if len(note.content) > 2000 else ''}
"""
            preview.update(content)
        else:
            preview.update("Select a note to preview")
    
    def on_list_view_selected(self, event: ListView.Selected) -> None:
        """Handle note selection"""
        item = event.item
        if isinstance(item, NoteListItem):
            self.selected_note = item.note
    
    def on_input_changed(self, event: Input.Changed) -> None:
        """Handle search input"""
        query = event.value.strip()
        if query:
            results = self.note_manager.search_notes(query, limit=50)
            self.notes = [note for note, _ in results]
        else:
            self.notes = self.note_manager.list_notes(limit=100)
        
        # Update list
        note_list = self.query_one("#note-list", ListView)
        note_list.clear()
        for note in self.notes:
            note_list.append(NoteListItem(note))
    
    def action_new_note(self) -> None:
        """Create a new note"""
        # Simple implementation - in real app would show dialog
        self.notify("Press Ctrl+C to exit and use 'notemind new \"Title\"' to create notes")
    
    def action_edit_note(self) -> None:
        """Edit selected note"""
        if self.selected_note:
            self.note_manager.open_note(self.selected_note.id)
            self.load_notes()
            self.notify(f"Edited: {self.selected_note.title}")
    
    def action_delete_note(self) -> None:
        """Delete selected note"""
        if self.selected_note:
            self.note_manager.delete_note(self.selected_note.id)
            self.load_notes()
            self.selected_note = None
            self.notify("Note deleted")
    
    def action_search(self) -> None:
        """Focus search input"""
        self.query_one("#search-input", Input).focus()
    
    def action_refresh(self) -> None:
        """Refresh note list"""
        self.load_notes()
        self.update_stats()
        self.notify("Refreshed")
    
    def update_stats(self) -> None:
        """Update status bar"""
        stats = self.note_manager.get_stats()
        stats_bar = self.query_one("#stats-bar", Static)
        stats_bar.update(
            f"Notes: {stats['notes']} | Tags: {stats['tags']} | Links: {stats['links']} | AI: {'ON' if stats['ai_enabled'] else 'OFF'}"
        )


def run_tui(config_path: Optional[str] = None):
    """Run the TUI application"""
    note_manager = NoteManager(config_path)
    app = NoteMindApp(note_manager)
    app.run()
