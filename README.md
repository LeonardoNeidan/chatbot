# Chatbot Multi-Usuario con Flet y Groq AI

Aplicación de escritorio con interfaz gráfica que permite a múltiples usuarios autenticarse y mantener conversaciones individuales con un chatbot impulsado por IA.

## 🚀 Características

- ✅ **Autenticación de usuarios**: Sistema de login y registro seguro con contraseñas encriptadas
- ✅ **Multi-usuario**: Cada usuario tiene su propio historial de conversación aislado
- ✅ **IA conversacional**: Integración con Groq AI para respuestas inteligentes
- ✅ **Persistencia**: Almacenamiento de conversaciones en base de datos SQLite
- ✅ **Interfaz moderna**: UI construida con Flet, responsive y atractiva
- ✅ **Gestión de historial**: Capacidad de limpiar el historial de conversaciones

## 📋 Requisitos Previos

- Python 3.8 o superior
- Cuenta en Groq (para obtener API key): https://console.groq.com/

## 🛠️ Instalación

1. **Clonar o descargar el proyecto**

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Configurar API Key**:
   - Abre el archivo `.env`
   - Reemplaza `your_groq_api_key_here` con tu API key de Groq
   - Guarda el archivo

Ejemplo de `.env`:
```
GROQ_API_KEY=gsk_tu_api_key_aqui
```

## ▶️ Ejecución

```bash
python main.py
```

## 📖 Uso

1. **Registro**:
   - Al iniciar la aplicación, ingresa un nombre de usuario y contraseña
   - Haz clic en "Registrar Nuevo Usuario"
   - La contraseña debe tener al menos 4 caracteres

2. **Login**:
   - Ingresa tu usuario y contraseña
   - Haz clic en "Iniciar Sesión"

3. **Chatear**:
   - Escribe tu mensaje en el campo de texto
   - Presiona Enter o haz clic en el botón de enviar
   - El chatbot responderá automáticamente

4. **Gestión**:
   - "Limpiar Historial": Elimina todas las conversaciones del usuario actual
   - "Cerrar Sesión": Vuelve a la pantalla de login

## 🏗️ Estructura del Proyecto

```
Proyecto/
├── main.py              # Punto de entrada de la aplicación
├── login_view.py        # Vista de login/registro
├── chat_view.py         # Vista de chat
├── database.py          # Gestor de base de datos
├── chatbot.py           # Integración con Groq AI
├── config.py            # Configuración y variables de entorno
├── schema.sql           # Esquema de base de datos
├── requirements.txt     # Dependencias de Python
├── .env                 # Variables de entorno (API keys)
├── .env.template        # Plantilla para .env
└── .gitignore          # Archivos ignorados por git
```

## 🗄️ Base de Datos

La aplicación crea automáticamente una base de datos SQLite (`chatbot.db`) con dos tablas:

- **users**: Almacena usuarios con contraseñas encriptadas (bcrypt)
- **conversations**: Almacena el historial de mensajes por usuario

## 🔒 Seguridad

- Las contraseñas se almacenan encriptadas usando bcrypt
- Cada usuario solo puede ver sus propias conversaciones
- El API key se mantiene en archivo `.env` (no incluido en git)

## 🤖 Modelo de IA

Por defecto, la aplicación usa el modelo `llama-3.1-70b-versatile` de Groq, que ofrece un buen balance entre velocidad y calidad de respuestas.

## 📝 Notas

- La base de datos se crea automáticamente en el primer inicio
- Los usuarios son independientes entre sí
- El historial permanece entre sesiones
- La aplicación requiere conexión a internet para las respuestas del chatbot

## 🐛 Solución de Problemas

**Error de API Key**: Verifica que hayas configurado correctamente el archivo `.env`

**Error de dependencias**: Asegúrate de haber instalado todas las dependencias con `pip install -r requirements.txt`

**Error de base de datos**: Si hay problemas, elimina el archivo `chatbot.db` para recrear la base de datos
