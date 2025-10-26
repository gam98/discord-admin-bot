# Bot de Discord con Python

Bot básico de Discord creado con discord.py

## 🚀 Características

- Comandos básicos de interacción
- Sistema de eventos (bienvenida, errores)
- Comandos con embeds
- Moderación básica
- Manejo de permisos

## 📋 Requisitos

- Python 3.8 o superior
- Una cuenta de Discord
- Un bot creado en Discord Developer Portal

## 🔧 Instalación

1. **Clonar o descargar el proyecto**

2. **Crear un entorno virtual (recomendado)**
```bash
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate  # En Windows
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar el bot**
   - Copia el archivo `.env.example` a `.env`
   - Ve a [Discord Developer Portal](https://discord.com/developers/applications)
   - Crea una nueva aplicación
   - Ve a la sección "Bot" y crea un bot
   - Copia el token y pégalo en el archivo `.env`

5. **Invitar el bot a tu servidor**
   - En Discord Developer Portal, ve a OAuth2 > URL Generator
   - Selecciona los scopes: `bot` y `applications.commands`
   - Selecciona los permisos necesarios (mínimo: Send Messages, Read Messages)
   - Copia la URL generada y ábrela en tu navegador
   - Selecciona tu servidor y autoriza el bot

## 🎮 Uso

Ejecuta el bot con:
```bash
python bot.py
```

### Comandos disponibles:

- `!hola` - El bot te saluda
- `!ping` - Muestra la latencia del bot
- `!info` - Información del servidor
- `!avatar [@usuario]` - Muestra el avatar de un usuario
- `!clear <cantidad>` - Borra mensajes (requiere permisos de moderador)

## 🛠️ Personalización

Puedes añadir más comandos editando el archivo `bot.py`. Ejemplo:

```python
@bot.command(name='micomando')
async def mi_comando(ctx):
    await ctx.send('¡Este es mi comando personalizado!')
```

## 📚 Recursos

- [Documentación de discord.py](https://discordpy.readthedocs.io/)
- [Discord Developer Portal](https://discord.com/developers/applications)
- [Guía de Discord.py](https://discordpy.readthedocs.io/en/stable/intro.html)

## ⚠️ Notas Importantes

- **Nunca compartas tu token** - Mantenlo en el archivo `.env` y nunca lo subas a repositorios públicos
- El archivo `.env` está en `.gitignore` para evitar subirlo accidentalmente
- Asegúrate de que tu bot tenga los permisos necesarios en el servidor

## 📝 Licencia

Este proyecto es de código abierto y está disponible para uso libre.
