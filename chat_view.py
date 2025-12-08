"""
Chat view for the chatbot application.
Provides chat interface with AI chatbot.
"""

import flet as ft
from database import DatabaseManager
from chatbot import ChatbotService
from typing import Callable


class ChatView:
    """Chat interface view."""
    
    def __init__(
        self,
        page: ft.Page,
        db: DatabaseManager,
        chatbot: ChatbotService,
        user_id: int,
        username: str,
        on_logout: Callable
    ):
        """
        Initialize chat view.
        
        Args:
            page: Flet page instance
            db: DatabaseManager instance
            chatbot: ChatbotService instance
            user_id: Current logged-in user ID
            username: Current logged-in username
            on_logout: Callback function when user logs out
        """
        self.page = page
        self.db = db
        self.chatbot = chatbot
        self.user_id = user_id
        self.username = username
        self.on_logout = on_logout
        
        # Create UI controls
        self.chat_list = ft.ListView(
            expand=True,
            spacing=10,
            auto_scroll=True,
            padding=20,
        )
        
        self.message_input = ft.TextField(
            label="Escribe tu mensaje...",
            multiline=True,
            max_lines=3,
            expand=True,
            border_color="blue",
            on_submit=self.send_message,
        )
        
        self.send_button = ft.IconButton(
            icon=ft.Icons.SEND,
            icon_color="blue",
            on_click=self.send_message,
            tooltip="Enviar mensaje",
        )
        
        self.logout_button = ft.ElevatedButton(
            text="Cerrar Sesión",
            icon=ft.Icons.LOGOUT,
            on_click=self.handle_logout,
            bgcolor="red",
            color="white",
        )
        
        self.clear_button = ft.TextButton(
            text="Limpiar Historial",
            icon=ft.Icons.DELETE_OUTLINE,
            on_click=self.clear_history,
        )
        
        # Load conversation history
        self.load_history()
    
    def load_history(self):
        """Load and display conversation history from database."""
        history = self.db.get_conversation_history(self.user_id)
        
        self.chat_list.controls.clear()
        
        if not history:
            # Show welcome message
            self.add_message_to_ui("assistant", "¡Hola! Soy tu asistente virtual. ¿En qué puedo ayudarte hoy?")
        else:
            # Display history
            for msg in history:
                self.add_message_to_ui(msg["role"], msg["content"])
        
        self.page.update()
    
    def add_message_to_ui(self, role: str, content: str):
        """Add a message to the UI chat list."""
        is_user = role == "user"
        
        message_container = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        value="Tú" if is_user else "🤖 Asistente",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color="#64B5F6" if is_user else "#81C784",
                    ),
                    ft.Text(
                        value=content,
                        selectable=True,
                        size=14,
                    ),
                ],
                spacing=5,
            ),
            bgcolor="#1E3A5F" if is_user else "#1B3A2F",
            border_radius=10,
            padding=15,
            margin=ft.margin.only(left=50 if is_user else 0, right=0 if is_user else 50),
        )
        
        self.chat_list.controls.append(message_container)
    
    def send_message(self, e):
        """Handle sending a message."""
        message = self.message_input.value.strip()
        
        if not message:
            return
        
        # Clear input field
        self.message_input.value = ""
        self.message_input.disabled = True
        self.send_button.disabled = True
        self.page.update()
        
        # Add user message to UI
        self.add_message_to_ui("user", message)
        self.page.update()
        
        # Save user message to database
        self.db.save_message(self.user_id, "user", message)
        
        # Show loading indicator
        loading_container = ft.Container(
            content=ft.Row(
                controls=[
                    ft.ProgressRing(width=20, height=20),
                    ft.Text("Pensando...", size=14, italic=True),
                ],
                spacing=10,
            ),
            bgcolor="#263238",
            border_radius=10,
            padding=15,
            margin=ft.margin.only(right=50),
        )
        self.chat_list.controls.append(loading_container)
        self.page.update()
        
        try:
            # Get conversation history
            history = self.db.get_conversation_history(self.user_id)
            
            # Get AI response
            response = self.chatbot.get_response(history)
            
            # Remove loading indicator
            self.chat_list.controls.remove(loading_container)
            
            # Add AI response to UI
            self.add_message_to_ui("assistant", response)
            
            # Save AI response to database
            self.db.save_message(self.user_id, "assistant", response)
        
        except Exception as ex:
            # Remove loading indicator
            self.chat_list.controls.remove(loading_container)
            
            error_msg = f"Error: {str(ex)}"
            self.add_message_to_ui("assistant", error_msg)
        
        finally:
            # Re-enable input
            self.message_input.disabled = False
            self.send_button.disabled = False
            self.message_input.focus()
            self.page.update()
    
    def clear_history(self, e):
        """Clear conversation history."""
        print(f"🔄 Clearing history for user {self.user_id}")
        
        # Clear from database
        self.db.clear_conversation(self.user_id)
        
        # Clear UI and add welcome message
        self.chat_list.controls.clear()
        self.add_message_to_ui("assistant", "✓ Historial limpiado. ¿En qué puedo ayudarte?")
        self.page.update()
        
        print("✓ History cleared successfully")
    
    def handle_logout(self, e):
        """Handle logout button click."""
        self.on_logout()
    
    def build(self) -> ft.Control:
        """Build and return the chat view."""
        return ft.Column(
            controls=[
                # Header
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(
                                f"💬 Chat - {self.username}",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color="#64B5F6",
                            ),
                            ft.Container(expand=True),
                            self.clear_button,
                            self.logout_button,
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    bgcolor="#1E1E1E",
                    padding=15,
                ),
                
                # Chat area
                ft.Container(
                    content=self.chat_list,
                    expand=True,
                    bgcolor="#121212",
                ),
                
                # Input area
                ft.Container(
                    content=ft.Row(
                        controls=[
                            self.message_input,
                            self.send_button,
                        ],
                        spacing=10,
                    ),
                    bgcolor="#1E1E1E",
                    padding=15,
                ),
            ],
            expand=True,
            spacing=0,
        )
