# Import the required modules
import discord
from discord.ext import commands
import os
import logging
from dotenv import load_dotenv
import requests

# Cargar variables de entorno
load_dotenv()

# Configuración del bot
intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents)

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] [%(levelname)s]: %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)

@bot.event
async def on_ready():
    """Evento que se ejecuta cuando el bot se conecta"""
    logging.info(f'Logged in as {bot.user.name}')
    logging.info(f'ID del bot: {bot.user.id}')
    print(f'Logged in as {bot.user.name}')

@bot.event
async def on_member_join(member):
    """Evento que se ejecuta cuando un nuevo miembro se une al servidor"""
    channel = member.guild.system_channel
    if channel is not None:
        await channel.send(f'¡Bienvenido {member.mention} al servidor!')

@bot.command(name='hola')
async def hola(ctx):
    """Comando simple que saluda"""
    await ctx.send(f'¡Hola {ctx.author.mention}!')

@bot.command(name='ping')
async def ping(ctx):
    """Muestra la latencia del bot"""
    latency = round(bot.latency * 1000)
    await ctx.send(f'Pong! 🏓 Latencia: {latency}ms')

@bot.command(name='info')
async def info(ctx):
    """Muestra información del servidor"""
    guild = ctx.guild
    embed = discord.Embed(
        title=f"Información de {guild.name}",
        description="Detalles del servidor",
        color=discord.Color.blue()
    )
    embed.add_field(name="Miembros", value=guild.member_count, inline=True)
    embed.add_field(name="Creado", value=guild.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="ID", value=guild.id, inline=False)
    embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
    
    await ctx.send(embed=embed)

@bot.command(name='avatar')
async def avatar(ctx, member: discord.Member = None):
    """Muestra el avatar de un usuario"""
    member = member or ctx.author
    embed = discord.Embed(
        title=f"Avatar de {member.name}",
        color=discord.Color.purple()
    )
    embed.set_image(url=member.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command(name='clear')
@commands.has_permissions(manage_messages=True)
async def clear(ctx, cantidad: int):
    """Borra mensajes del chat (requiere permisos)"""
    if cantidad < 1 or cantidad > 100:
        await ctx.send("Por favor especifica un número entre 1 y 100")
        return
    
    await ctx.channel.purge(limit=cantidad + 1)
    msg = await ctx.send(f'✅ Se han borrado {cantidad} mensajes')
    await msg.delete(delay=3)

@bot.command(name='vacaciones')
async def vacaciones(ctx):
    """Envía el ID del usuario al webhook"""
    WEBHOOK_URL = os.getenv('WEBHOOK_URL')
    
    if not WEBHOOK_URL:
        await ctx.send("❌ No se encontró la URL del webhook configurada")
        logging.error("WEBHOOK_URL no está configurada en .env")
        return
    
    # Preparar el payload con el ID del usuario
    payload = {
        'content': f'Usuario solicitó vacaciones - ID: {ctx.author.id}',
        'embeds': [{
            'title': '🏖️ Solicitud de Vacaciones',
            'color': 3447003,  # Color azul
            'fields': [
                {
                    'name': 'Usuario',
                    'value': f'{ctx.author.name}#{ctx.author.discriminator}',
                    'inline': True
                },
                {
                    'name': 'ID de Usuario',
                    'value': str(ctx.author.id),
                    'inline': True
                },
                {
                    'name': 'Servidor',
                    'value': ctx.guild.name if ctx.guild else 'DM',
                    'inline': False
                }
            ],
            'thumbnail': {
                'url': ctx.author.display_avatar.url if ctx.author.display_avatar else None
            },
            'timestamp': discord.utils.utcnow().isoformat()
        }]
    }
    
    # Enviar el payload al webhook
    try:
        response = requests.post(WEBHOOK_URL, json=payload)
        response.raise_for_status()
        await ctx.send("✅ ¡Tu solicitud de vacaciones ha sido enviada exitosamente!")
        logging.info(f'Solicitud de vacaciones enviada - Usuario: {ctx.author.name} (ID: {ctx.author.id})')
    except requests.exceptions.RequestException as e:
        await ctx.send("❌ Error al enviar la solicitud. Intenta nuevamente más tarde.")
        logging.error(f'Error al enviar solicitud de vacaciones: {e}')

@bot.command(name='listusers')
async def listusers(ctx):
    """Lista los IDs de todos los usuarios del servidor."""
    if not ctx.guild:
        await ctx.send("Este comando solo se usa en servidores.")
        return

    members = ctx.guild.members
    member_list = [f"{member.name}: {member.id}" for member in members]
    # Discord limita los mensajes a 2000 caracteres, puedes ajustarlo:
    text = "Usuarios en el servidor:\n" + "\n".join(member_list)
    # Si hay muchos usuarios, divide el mensaje:
    for chunk in [text[i:i+1900] for i in range(0, len(text), 1900)]:
        await ctx.send(f"```{chunk}```")

@bot.event
async def on_command_error(ctx, error):
    """Manejo de errores"""
    error_message = f'Error occurred while processing command: {error}'
    logging.error(error_message)
    
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send('❌ Faltan argumentos para este comando')
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send('❌ No tienes permisos para usar este comando')
    elif isinstance(error, commands.CommandNotFound):
        await ctx.send('❌ Comando no encontrado')
    else:
        await ctx.send(f'❌ Error: {str(error)}')

# Ejecutar el bot
if __name__ == '__main__':
    TOKEN = os.getenv('TOKEN')
    if not TOKEN:
        logging.error("Error: No se encontró el token de Discord")
        print("Error: No se encontró el token de Discord")
        print("Asegúrate de tener un archivo .env con TOKEN")
    else:
        bot.run(TOKEN)
