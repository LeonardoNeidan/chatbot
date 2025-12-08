"""
Main application entry point.
Multi-user chatbot with Flet UI and Groq AI integration.
"""

import flet as ft
from database import DatabaseManager
from chatbot import ChatbotService
from config import Config
from login_view import LoginView
from chat_view import ChatView


class ChatbotApp:
    """Main chatbot application."""
    
    def __init__(self, page: ft.Page):
        """Initialize the application."""
        self.page = page
        self.page.title = "Chatbot Multi-Usuario"
        self.page.window_width = 900
        self.page.window_height = 700
        self.page.window_min_width = 600
        self.page.window_min_height = 500
        self.page.theme_mode = ft.ThemeMode.DARK
        
        # Session state
        self.current_user_id = None
        self.current_username = None
        
        # Initialize services
        try:
            self.db = DatabaseManager()
            
            # Validate configuration
            if not Config.validate():
                self.show_config_error()
                return
            
            self.chatbot = ChatbotService()
            
            # Show login view
            self.show_login()
        
        except Exception as e:
            self.show_error(f"Error al inicializar la aplicación: {str(e)}")
    
    def show_config_error(self):
        """Show configuration error message."""
        error_view = ft.Column(
            controls=[
                ft.Icon(
                    name=ft.Icons.ERROR_OUTLINE,
                    size=100,
                    color="red",
                ),
                ft.Text(
                    "⚠️ Configuración Incompleta",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color="red",
                ),
                ft.Container(height=20),
                ft.Text(
                    Config.get_error_message(),
                    size=16,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Container(height=10),
                ft.Text(
                    "1. Obtén tu API key desde: https://console.groq.com/",
                    size=14,
                ),
                ft.Text(
                    "2. Edita el archivo .env en la carpeta del proyecto",
                    size=14,
                ),
                ft.Text(
                    "3. Reemplaza 'your_groq_api_key_here' con tu API key",
                    size=14,
                ),
                ft.Text(
                    "4. Reinicia la aplicación",
                    size=14,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        )
        
        self.page.add(
            ft.Container(
                content=error_view,
                alignment=ft.alignment.center,
                expand=True,
            )
        )
    
    def show_error(self, message: str):
        """Show error message."""
        error_view = ft.Column(
            controls=[
                ft.Icon(
                    name=ft.Icons.ERROR_OUTLINE,
                    size=100,
                    color="red",
                ),
                ft.Text(
                    "❌ Error",
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color="red",
                ),
                ft.Container(height=20),
                ft.Text(
                    message,
                    size=16,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        )
        
        self.page.add(
            ft.Container(
                content=error_view,
                alignment=ft.alignment.center,
                expand=True,
            )
        )
    
    def show_login(self):
        """Show login view."""
        self.page.controls.clear()
        
        login_view = LoginView(
            page=self.page,
            db=self.db,
            on_login_success=self.handle_login_success
        )
        
        self.page.add(login_view.build())
        self.page.update()
    
    def show_chat(self):
        """Show chat view."""
        self.page.controls.clear()
        
        chat_view = ChatView(
            page=self.page,
            db=self.db,
            chatbot=self.chatbot,
            user_id=self.current_user_id,
            username=self.current_username,
            on_logout=self.handle_logout
        )
        
        self.page.add(chat_view.build())
        self.page.update()
    
    def handle_login_success(self, user_id: int, username: str):
        """Handle successful login."""
        self.current_user_id = user_id
        self.current_username = username
        self.show_chat()
    
    def handle_logout(self):
        """Handle user logout."""
        self.current_user_id = None
        self.current_username = None
        self.show_login()


def main(page: ft.Page):
    """Main entry point for Flet application."""
    ChatbotApp(page)


if __name__ == "__main__":
    ft.app(target=main)
