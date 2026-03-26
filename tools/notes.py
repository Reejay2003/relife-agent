"""
Notes Tool - Local note management
"""

from typing import List, Dict, Any
import sqlite3
import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.base import BaseTool


class NotesTool(BaseTool):
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        """Initialize notes database"""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY,
                    title TEXT,
                    content TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
    
    def create_note(self, title: str, content: str) -> Dict[str, Any]:
        """Create a new note"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "INSERT INTO notes (title, content) VALUES (?, ?)",
                (title, content)
            )
            note_id = cursor.lastrowid
            
        return {"note_id": note_id, "status": "created"}
    
    def search_notes(self, query: str) -> List[Dict[str, Any]]:
        """Search notes by content or title"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT * FROM notes WHERE title LIKE ? OR content LIKE ? ORDER BY updated_at DESC",
                (f"%{query}%", f"%{query}%")
            )
            return [dict(row) for row in cursor.fetchall()]
    
    def get_note(self, note_id: int) -> Dict[str, Any]:
        """Get a specific note"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,))
            row = cursor.fetchone()
            return dict(row) if row else {}
    
    def update_note(self, note_id: int, title: str = None, content: str = None) -> Dict[str, Any]:
        """Update an existing note"""
        updates = []
        params = []
        
        if title is not None:
            updates.append("title = ?")
            params.append(title)
        
        if content is not None:
            updates.append("content = ?")
            params.append(content)
        
        if not updates:
            return {"status": "no_changes"}
        
        updates.append("updated_at = CURRENT_TIMESTAMP")
        params.append(note_id)
        
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                f"UPDATE notes SET {', '.join(updates)} WHERE id = ?",
                params
            )
            
        return {"status": "updated"}
    
    def get_available_actions(self) -> List[str]:
        return ["create_note", "search_notes", "get_note", "update_note"]