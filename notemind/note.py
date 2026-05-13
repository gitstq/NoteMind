#!/usr/bin/env python3
"""
Core note management functionality for NoteMind
"""

import os
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple

from .database import NoteDatabase, Note
from .config import get_config
from .ai_engine import AIEngine


class NoteManager:
    """Main note management class"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config = get_config(config_path)
        self.db = NoteDatabase(self.config.db_path)
        self.ai = AIEngine(self.config) if self.config.ai_enabled else None
        
        # Ensure notes directory exists
        self.config.notes_dir.mkdir(parents=True, exist_ok=True)
    
    def create_note(
        self,
        title: str,
        content: str = "",
        tags: Optional[List[str]] = None,
        template: Optional[str] = None
    ) -> Note:
        """Create a new note"""
        # Generate filename from title
        filename = self._sanitize_filename(title) + ".md"
        filepath = self.config.notes_dir / filename
        
        # Check for duplicates
        counter = 1
        original_filepath = filepath
        while filepath.exists():
            filename = f"{self._sanitize_filename(title)}_{counter}.md"
            filepath = self.config.notes_dir / filename
            counter += 1
        
        # Apply template if specified
        if template:
            content = self._apply_template(template, title, content)
        
        # Create note object
        note = Note(
            title=title,
            content=content,
            filepath=str(filepath),
            tags=tags or [],
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()
        )
        
        # AI features
        if self.ai:
            if self.config.get("ai.auto_tag_enabled", True) and not tags:
                note.tags = self.ai.suggest_tags(content)
            if self.config.get("ai.summary_enabled", True):
                note.summary = self.ai.generate_summary(content)
        
        # Save to file
        self._write_note_file(note)
        
        # Save to database
        note.id = self.db.add_note(note)
        
        return note
    
    def open_note(self, note_id: Optional[int] = None, filepath: Optional[str] = None) -> Optional[Note]:
        """Open a note in the configured editor"""
        # Get note
        if note_id:
            note = self.db.get_note(note_id)
        elif filepath:
            note = self.db.get_note_by_path(filepath)
        else:
            return None
        
        if not note:
            return None
        
        # Open in editor
        editor = self.config.editor
        try:
            subprocess.run([editor, note.filepath], check=True)
            
            # Reload content after editing
            new_content = self._read_note_file(note.filepath)
            if new_content != note.content:
                note.content = new_content
                note.updated_at = datetime.now().isoformat()
                
                # Update AI features if content changed significantly
                if self.ai and len(new_content) > 100:
                    note.summary = self.ai.generate_summary(new_content)
                
                self._write_note_file(note)
                self.db.update_note(note.id, note)
        except subprocess.CalledProcessError:
            pass
        
        return note
    
    def quick_note(self, content: str, title: Optional[str] = None) -> Note:
        """Create a quick note with minimal input"""
        if not title:
            # Extract title from first line or generate timestamp
            lines = content.strip().split("\n")
            if lines:
                title = lines[0][:50]  # First 50 chars of first line
            else:
                title = f"Quick Note {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        
        return self.create_note(title=title, content=content)
    
    def list_notes(
        self,
        limit: int = 50,
        tag: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Note]:
        """List notes with filtering"""
        return self.db.list_notes(limit=limit, tag=tag, search=search)
    
    def search_notes(self, query: str, limit: int = 20) -> List[Tuple[Note, float]]:
        """Search notes with ranking"""
        return self.db.search_notes(query, limit=limit)
    
    def get_note(self, note_id: int) -> Optional[Note]:
        """Get a note by ID"""
        return self.db.get_note(note_id)
    
    def delete_note(self, note_id: int, delete_file: bool = True) -> bool:
        """Delete a note"""
        note = self.db.get_note(note_id)
        if not note:
            return False
        
        # Delete file
        if delete_file:
            try:
                Path(note.filepath).unlink()
            except FileNotFoundError:
                pass
        
        # Delete from database
        return self.db.delete_note(note_id)
    
    def get_tags(self) -> List[Dict[str, Any]]:
        """Get all tags with counts"""
        return self.db.get_all_tags()
    
    def get_related_notes(self, note_id: int, limit: int = 5) -> List[Note]:
        """Get related notes"""
        return self.db.get_related_notes(note_id, limit)
    
    def get_stats(self) -> Dict[str, Any]:
        """Get note statistics"""
        stats = self.db.get_stats()
        stats["notes_dir"] = str(self.config.notes_dir)
        stats["ai_enabled"] = self.config.ai_enabled
        return stats
    
    def sync(self) -> Dict[str, int]:
        """Sync filesystem with database"""
        synced = {"added": 0, "updated": 0, "removed": 0}
        
        # Scan filesystem for new/modified notes
        for md_file in self.config.notes_dir.rglob("*.md"):
            filepath = str(md_file)
            content = self._read_note_file(filepath)
            
            # Extract title from first line
            title = self._extract_title(content) or md_file.stem
            
            # Check if note exists
            existing = self.db.get_note_by_path(filepath)
            
            if existing:
                # Check if modified
                new_hash = hash(content.encode()).hexdigest()
                if new_hash != existing.content_hash:
                    existing.title = title
                    existing.content = content
                    existing.updated_at = datetime.now().isoformat()
                    self.db.update_note(existing.id, existing)
                    synced["updated"] += 1
            else:
                # Add new note
                note = Note(
                    title=title,
                    content=content,
                    filepath=filepath,
                    created_at=datetime.fromtimestamp(md_file.stat().st_ctime).isoformat(),
                    updated_at=datetime.fromtimestamp(md_file.stat().st_mtime).isoformat()
                )
                self.db.add_note(note)
                synced["added"] += 1
        
        return synced
    
    def _sanitize_filename(self, title: str) -> str:
        """Convert title to safe filename"""
        # Remove or replace unsafe characters
        filename = re.sub(r'[<>:"/\\|?*]', "", title)
        filename = re.sub(r'\s+', "_", filename)
        return filename[:100]  # Limit length
    
    def _extract_title(self, content: str) -> Optional[str]:
        """Extract title from markdown content"""
        lines = content.strip().split("\n")
        for line in lines:
            line = line.strip()
            # Check for markdown heading
            if line.startswith("# "):
                return line[2:].strip()
            # Check for frontmatter title
            if line.lower().startswith("title:"):
                return line.split(":", 1)[1].strip()
        return None
    
    def _apply_template(self, template_name: str, title: str, content: str) -> str:
        """Apply a template to note content"""
        templates = {
            "standard": f"# {title}\n\n{content}\n\n---\n",
            "meeting": f"# {title}\n\n**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n## Attendees\n\n- \n\n## Agenda\n\n{content}\n\n## Notes\n\n\n## Action Items\n\n- [ ] \n\n---\n",
            "daily": f"# Daily Log - {datetime.now().strftime('%Y-%m-%d')}\n\n{content}\n\n## Today's Tasks\n\n- [ ] \n\n## Notes\n\n\n---\n",
            "idea": f"# 💡 {title}\n\n{content}\n\n## Related Ideas\n\n\n## Next Steps\n\n- \n\n---\n"
        }
        return templates.get(template_name, templates["standard"])
    
    def _write_note_file(self, note: Note) -> None:
        """Write note content to file"""
        filepath = Path(note.filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        # Build frontmatter
        frontmatter = f"""---
title: {note.title}
created: {note.created_at}
updated: {note.updated_at}
tags: {', '.join(note.tags) if note.tags else ''}
---

"""
        content = frontmatter + note.content
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    
    def _read_note_file(self, filepath: str) -> str:
        """Read note content from file"""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Remove frontmatter if present
            if content.startswith("---"):
                parts = content.split("---", 2)
                if len(parts) >= 3:
                    return parts[2].strip()
            
            return content
        except FileNotFoundError:
            return ""
        except Exception as e:
            print(f"Error reading file {filepath}: {e}")
            return ""