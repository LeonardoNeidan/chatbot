"""
Login view for the chatbot application.
Provides user authentication and registration interface.
"""

import flet as ft
from database import DatabaseManager


class LoginView:
    """Login and registration view."""
    
    def __init__(self, page: ft.Page, db: DatabaseManager, on_login_success):
        """
        Initialize login view.
        
        Args:
            page: Flet page instance
            db: DatabaseManager instance
            on_login_success: Callback function when login succeeds (receives user_id, username)
        """
        self.page = page
        self.db = db
        self.on_login_success = on_login_success
        
        # Create UI controls
        self.username_field = ft.TextField(
            label="Usuario",
            width=300,
            autofocus=True,
            border_color="blue",
        )
        
        self.password_field = ft.TextField(
            label="Contraseña",
            width=300,
            password=True,
            can_reveal_password=True,
            border_color="blue",
        )
        
        self.error_text = ft.Text(
            value="",
            color="red",
            size=14,
        )
        
        self.login_button = ft.ElevatedButton(
            text="Iniciar Sesión",
            width=300,
            on_click=self.handle_login,
            bgcolor="blue",
            color="white",
        )
        
        self.register_button = ft.TextButton(
            text="Registrar Nuevo Usuario",
            width=300,
            on_click=self.handle_register,
        )
        
    def handle_login(self, e):
        """Handle login button click."""
        username = self.username_field.value
        password = self.password_field.value
        
        # Authenticate user
        success, user_id, message = self.db.authenticate_user(username, password)
        
        if success:
            self.error_text.value = ""
            self.error_text.color = "green"
            self.error_text.value = "✓ " + message
            self.page.update()
            
            # Call success callback
            self.on_login_success(user_id, username)
        else:
            self.error_text.value = "✗ " + message
            self.error_text.color = "red"
            self.page.update()
    
    def handle_register(self, e):
        """Handle registration button click."""
        username = self.username_field.value
        password = self.password_field.value
        
        # Register user
        success, message = self.db.register_user(username, password)
        
        if success:
            self.error_text.value = "✓ " + message + " - Ahora puedes iniciar sesión"
            self.error_text.color = "green"
            self.password_field.value = ""
        else:
            self.error_text.value = "✗ " + message
            self.error_text.color = "red"
        
        self.page.update()
    
    def build(self) -> ft.Control:
        """Build and return the login view."""
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Container(height=50),
                    ft.Text(
                        "🤖 Chatbot Multi-Usuario",
                        size=32,
                        weight=ft.FontWeight.BOLD,
                        color="#64B5F6",
                    ),
                    ft.Container(height=10),
                    ft.Text(
                        "Inicia sesión o regístrate para comenzar",
                        size=16,
                        color="#B0BEC5",
                    ),
                    ft.Container(height=30),
                    self.username_field,
                    ft.Container(height=10),
                    self.password_field,
                    ft.Container(height=5),
                    self.error_text,
                    ft.Container(height=20),
                    self.login_button,
                    ft.Container(height=10),
                    ft.Divider(height=20, color="#424242"),
                    self.register_button,
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.START,
            ),
            padding=20,
            alignment=ft.alignment.center,
        )
