"""
Database manager for multi-user chatbot application.
Handles user authentication, conversation storage, and retrieval.
"""

import sqlite3
import bcrypt
from typing import List, Dict, Optional, Tuple
from datetime import datetime


class DatabaseManager:
    """Manages SQLite database operations for users and conversations."""
    
    def __init__(self, db_path: str = "chatbot.db"):
        """Initialize database manager and create tables if needed."""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database from schema.sql file."""
        try:
            with open("schema.sql", "r", encoding="utf-8") as f:
                schema = f.read()
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.executescript(schema)
            conn.commit()
            conn.close()
            print("✓ Database initialized successfully")
        except Exception as e:
            print(f"✗ Error initializing database: {e}")
            raise
    
    def register_user(self, username: str, password: str) -> Tuple[bool, str]:
        """
        Register a new user with hashed password.
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        if not username or not password:
            return False, "Usuario y contraseña son requeridos"
        
        if len(password) < 4:
            return False, "La contraseña debe tener al menos 4 caracteres"
        
        try:
            # Hash the password
            password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
            
            conn.commit()
            conn.close()
            
            return True, "Usuario registrado exitosamente"
        
        except sqlite3.IntegrityError:
            return False, "El usuario ya existe"
        except Exception as e:
            return False, f"Error al registrar usuario: {str(e)}"
    
    def authenticate_user(self, username: str, password: str) -> Tuple[bool, Optional[int], str]:
        """
        Authenticate user with username and password.
        
        Returns:
            Tuple of (success: bool, user_id: Optional[int], message: str)
        """
        if not username or not password:
            return False, None, "Usuario y contraseña son requeridos"
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                "SELECT user_id, password_hash FROM users WHERE username = ?",
                (username,)
            )
            
            result = cursor.fetchone()
            conn.close()
            
            if not result:
                return False, None, "Usuario no encontrado"
            
            user_id, stored_hash = result
            
            # Verify password
            if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
                return True, user_id, "Login exitoso"
            else:
                return False, None, "Contraseña incorrecta"
        
        except Exception as e:
            return False, None, f"Error de autenticación: {str(e)}"
    
    def save_message(self, user_id: int, role: str, message: str):
        """Save a conversation message to the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                "INSERT INTO conversations (user_id, role, message) VALUES (?, ?, ?)",
                (user_id, role, message)
            )
            
            conn.commit()
            conn.close()
        
        except Exception as e:
            print(f"✗ Error saving message: {e}")
            raise
    
    def get_conversation_history(self, user_id: int, limit: int = 50) -> List[Dict[str, str]]:
        """
        Retrieve conversation history for a specific user.
        
        Args:
            user_id: User ID to retrieve history for
            limit: Maximum number of messages to retrieve (default: 50)
        
        Returns:
            List of message dictionaries with 'role' and 'content' keys
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute(
                """
                SELECT role, message FROM conversations 
                WHERE user_id = ? 
                ORDER BY timestamp ASC 
                LIMIT ?
                """,
                (user_id, limit)
            )
            
            messages = []
            for row in cursor.fetchall():
                messages.append({
                    "role": row[0],
                    "content": row[1]
                })
            
            conn.close()
            return messages
        
        except Exception as e:
            print(f"✗ Error retrieving conversation history: {e}")
            return []
    
    def get_username(self, user_id: int) -> Optional[str]:
        """Get username for a given user_id."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("SELECT username FROM users WHERE user_id = ?", (user_id,))
            result = cursor.fetchone()
            conn.close()
            
            return result[0] if result else None
        
        except Exception as e:
            print(f"✗ Error getting username: {e}")
            return None
    
    def clear_conversation(self, user_id: int):
        """Clear all conversation history for a specific user."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute("DELETE FROM conversations WHERE user_id = ?", (user_id,))
            
            conn.commit()
            conn.close()
            
            print(f"✓ Conversation cleared for user {user_id}")
        
        except Exception as e:
            print(f"✗ Error clearing conversation: {e}")
            raise
