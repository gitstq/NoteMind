#!/usr/bin/env python3
"""
Database layer for NoteMind - SQLite-based storage with vector search support
"""

import sqlite3
import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass, asdict


@dataclass
class Note:
    """Note data model"""
    id: Optional[int] = None
    title: str = ""
    content: str = ""
    filepath: str = ""
    tags: List[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    summary: Optional[str] = None
    embedding: Optional[List[float]] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
        if self.updated_at is None:
            self.updated_at = self.created_at
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert note to dictionary"""
        data = asdict(self)
        data["tags"] = json.dumps(self.tags) if self.tags else "[]"
        data["embedding"] = json.dumps(self.embedding) if self.embedding else None
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Note":
        """Create note from dictionary"""
        if data.get("tags"):
            try:
                data["tags"] = json.loads(data["tags"])
            except:
                data["tags"] = []
        if data.get("embedding"):
            try:
                data["embedding"] = json.loads(data["embedding"])
            except:
                data["embedding"] = None
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
    
    @property
    def content_hash(self) -> str:
        """Generate content hash for change detection"""
        return hashlib.md5(self.content.encode()).hexdigest()


class NoteDatabase:
    """SQLite database manager for notes"""
    
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn
    
    def _init_db(self) -> None:
        """Initialize database schema"""
        with self._get_connection() as conn:
            # Notes table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT,
                    filepath TEXT UNIQUE NOT NULL,
                    tags TEXT DEFAULT '[]',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    summary TEXT,
                    embedding TEXT,
                    content_hash TEXT
                )
            """)
            
            # Full-text search virtual table
            conn.execute("""
                CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(
                    title,
                    content,
                    content_rowid=rowid
                )
            """)
            
            # Tags table for efficient tag-based queries
            conn.execute("""
                CREATE TABLE IF NOT EXISTS tags (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    count INTEGER DEFAULT 0
                )
            """)
            
            # Note-Tag relationship table
            conn.execute("""
                CREATE TABLE IF NOT EXISTS note_tags (
                    note_id INTEGER,
                    tag_id INTEGER,
                    PRIMARY KEY (note_id, tag_id),
                    FOREIGN KEY (note_id) REFERENCES notes(id) ON DELETE CASCADE,
                    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
                )
            """)
            
            # Note links table for knowledge graph
            conn.execute("""
                CREATE TABLE IF NOT EXISTS note_links (
                    source_id INTEGER,
                    target_id INTEGER,
                    link_type TEXT DEFAULT 'reference',
                    PRIMARY KEY (source_id, target_id),
                    FOREIGN KEY (source_id) REFERENCES notes(id) ON DELETE CASCADE,
                    FOREIGN KEY (target_id) REFERENCES notes(id) ON DELETE CASCADE
                )
            """)
            
            # Indexes for performance
            conn.execute("CREATE INDEX IF NOT EXISTS idx_notes_updated ON notes(updated_at DESC)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_notes_created ON notes(created_at DESC)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_notes_filepath ON notes(filepath)")
            
            conn.commit()
    
    def add_note(self, note: Note) -> int:
        """Add a new note to database"""
        with self._get_connection() as conn:
            cursor = conn.execute("""
                INSERT INTO notes (title, content, filepath, tags, created_at, updated_at, summary, embedding, content_hash)
                VALUES (:title, :content, :filepath, :tags, :created_at, :updated_at, :summary, :embedding, :content_hash)
            """, {**note.to_dict(), "content_hash": note.content_hash})
            
            note_id = cursor.lastrowid
            
            # Update FTS index
            conn.execute("""
                INSERT INTO notes_fts (rowid, title, content)
                VALUES (?, ?, ?)
            """, (note_id, note.title, note.content))
            
            # Update tags
            self._update_note_tags(conn, note_id, note.tags)
            
            conn.commit()
            return note_id
    
    def update_note(self, note_id: int, note: Note) -> bool:
        """Update an existing note"""
        note.updated_at = datetime.now().isoformat()
        
        with self._get_connection() as conn:
            cursor = conn.execute("""
                UPDATE notes SET
                    title = :title,
                    content = :content,
                    tags = :tags,
                    updated_at = :updated_at,
                    summary = :summary,
                    embedding = :embedding,
                    content_hash = :content_hash
                WHERE id = :id
            """, {**note.to_dict(), "id": note_id, "content_hash": note.content_hash})
            
            if cursor.rowcount == 0:
                return False
            
            # Update FTS index
            conn.execute("""
                UPDATE notes_fts SET
                    title = ?,
                    content = ?
                WHERE rowid = ?
            """, (note.title, note.content, note_id))
            
            # Update tags
            self._update_note_tags(conn, note_id, note.tags)
            
            conn.commit()
            return True
    
    def delete_note(self, note_id: int) -> bool:
        """Delete a note"""
        with self._get_connection() as conn:
            # Delete from FTS
            conn.execute("DELETE FROM notes_fts WHERE rowid = ?", (note_id,))
            
            # Delete note (cascades to note_tags and note_links)
            cursor = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            
            conn.commit()
            return cursor.rowcount > 0
    
    def get_note(self, note_id: int) -> Optional[Note]:
        """Get a note by ID"""
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM notes WHERE id = ?", (note_id,)
            ).fetchone()
            
            if row:
                return Note.from_dict(dict(row))
            return None
    
    def get_note_by_path(self, filepath: str) -> Optional[Note]:
        """Get a note by file path"""
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM notes WHERE filepath = ?", (filepath,)
            ).fetchone()
            
            if row:
                return Note.from_dict(dict(row))
            return None
    
    def list_notes(
        self,
        limit: int = 50,
        offset: int = 0,
        tag: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Note]:
        """List notes with optional filtering"""
        with self._get_connection() as conn:
            if search:
                # Use FTS for search
                rows = conn.execute("""
                    SELECT n.* FROM notes n
                    JOIN notes_fts fts ON n.id = fts.rowid
                    WHERE notes_fts MATCH ?
                    ORDER BY rank
                    LIMIT ? OFFSET ?
                """, (search, limit, offset)).fetchall()
            elif tag:
                # Filter by tag
                rows = conn.execute("""
                    SELECT n.* FROM notes n
                    JOIN note_tags nt ON n.id = nt.note_id
                    JOIN tags t ON nt.tag_id = t.id
                    WHERE t.name = ?
                    ORDER BY n.updated_at DESC
                    LIMIT ? OFFSET ?
                """, (tag, limit, offset)).fetchall()
            else:
                # List all notes
                rows = conn.execute("""
                    SELECT * FROM notes
                    ORDER BY updated_at DESC
                    LIMIT ? OFFSET ?
                """, (limit, offset)).fetchall()
            
            return [Note.from_dict(dict(row)) for row in rows]
    
    def search_notes(
        self,
        query: str,
        limit: int = 20,
        semantic: bool = False,
        embeddings: Optional[Dict[int, List[float]]] = None
    ) -> List[Tuple[Note, float]]:
        """Search notes with ranking"""
        with self._get_connection() as conn:
            # FTS search
            rows = conn.execute("""
                SELECT n.*, rank as fts_rank FROM notes n
                JOIN notes_fts fts ON n.id = fts.rowid
                WHERE notes_fts MATCH ?
                ORDER BY rank
                LIMIT ?
            """, (query, limit)).fetchall()
            
            results = []
            for row in rows:
                score = 1.0 / (1.0 + abs(row["fts_rank"]))
                note = Note.from_dict({k: v for k, v in dict(row).items() if k != "fts_rank"})
                results.append((note, score))
            
            return results
    
    def get_all_tags(self) -> List[Dict[str, Any]]:
        """Get all tags with counts"""
        with self._get_connection() as conn:
            rows = conn.execute("""
                SELECT t.name, t.count, COUNT(nt.note_id) as actual_count
                FROM tags t
                LEFT JOIN note_tags nt ON t.id = nt.tag_id
                GROUP BY t.id
                ORDER BY actual_count DESC
            """).fetchall()
            
            return [{"name": row["name"], "count": row["actual_count"]} for row in rows]
    
    def get_related_notes(self, note_id: int, limit: int = 5) -> List[Note]:
        """Get related notes based on shared tags and links"""
        with self._get_connection() as conn:
            # Get notes with shared tags
            rows = conn.execute("""
                SELECT DISTINCT n.* FROM notes n
                JOIN note_tags nt ON n.id = nt.note_id
                WHERE nt.tag_id IN (
                    SELECT tag_id FROM note_tags WHERE note_id = ?
                ) AND n.id != ?
                LIMIT ?
            """, (note_id, note_id, limit)).fetchall()
            
            return [Note.from_dict(dict(row)) for row in rows]
    
    def add_note_link(self, source_id: int, target_id: int, link_type: str = "reference") -> bool:
        """Add a link between two notes"""
        try:
            with self._get_connection() as conn:
                conn.execute("""
                    INSERT OR IGNORE INTO note_links (source_id, target_id, link_type)
                    VALUES (?, ?, ?)
                """, (source_id, target_id, link_type))
                conn.commit()
                return True
        except:
            return False
    
    def get_note_links(self, note_id: int) -> List[Dict[str, Any]]:
        """Get all links for a note"""
        with self._get_connection() as conn:
            # Outgoing links
            outgoing = conn.execute("""
                SELECT n.id, n.title, nl.link_type, 'outgoing' as direction
                FROM note_links nl
                JOIN notes n ON nl.target_id = n.id
                WHERE nl.source_id = ?
            """, (note_id,)).fetchall()
            
            # Incoming links
            incoming = conn.execute("""
                SELECT n.id, n.title, nl.link_type, 'incoming' as direction
                FROM note_links nl
                JOIN notes n ON nl.source_id = n.id
                WHERE nl.target_id = ?
            """, (note_id,)).fetchall()
            
            return [dict(row) for row in outgoing + incoming]
    
    def _update_note_tags(self, conn: sqlite3.Connection, note_id: int, tags: List[str]) -> None:
        """Update tags for a note"""
        # Remove existing tags
        conn.execute("DELETE FROM note_tags WHERE note_id = ?", (note_id,))
        
        # Add new tags
        for tag_name in tags:
            tag_name = tag_name.strip().lower()
            if not tag_name:
                continue
            
            # Insert or get tag
            conn.execute("""
                INSERT OR IGNORE INTO tags (name) VALUES (?)
            """, (tag_name,))
            
            # Get tag id
            row = conn.execute(
                "SELECT id FROM tags WHERE name = ?", (tag_name,)
            ).fetchone()
            
            if row:
                conn.execute("""
                    INSERT INTO note_tags (note_id, tag_id) VALUES (?, ?)
                """, (note_id, row["id"]))
        
        # Update tag counts
        conn.execute("""
            UPDATE tags SET count = (
                SELECT COUNT(*) FROM note_tags WHERE note_tags.tag_id = tags.id
            )
        """)
    
    def get_stats(self) -> Dict[str, int]:
        """Get database statistics"""
        with self._get_connection() as conn:
            note_count = conn.execute(
                "SELECT COUNT(*) FROM notes"
            ).fetchone()[0]
            
            tag_count = conn.execute(
                "SELECT COUNT(*) FROM tags"
            ).fetchone()[0]
            
            link_count = conn.execute(
                "SELECT COUNT(*) FROM note_links"
            ).fetchone()[0]
            
            return {
                "notes": note_count,
                "tags": tag_count,
                "links": link_count
            }