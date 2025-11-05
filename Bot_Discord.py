import discord
from bot_logic import gen_pass
from discord.ext import commands

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()

# Activar el privilegio de lectura de mensajes
intents.message_content = True

# Crear un bot en la variable cliente y transferirle los privilegios
bot= commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f'hemos iniciado sesion como{bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("hi!") 

@bot.command()
async def bye(ctx):
    await ctx.send("😒")

@bot.command()
async def password(ctx, length:int):
    await ctx.send(gen_pass(length))
class MyClient(discord.Client):
    # Suppress error on the User attribute being None since it fills up later
    user: discord.ClientUser

    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

    async def on_message(self, message):
        if message.content.startswith('!deleteme'):
            msg = await message.channel.send('I will delete myself now...')
            await msg.delete()

            # this also works
            await message.channel.send('Goodbye in 3 seconds...', delete_after=3.0)

    async def on_message_delete(self, message):
        msg = f'{message.author} has deleted the message: {message.content}'
        await message.channel.send(msg)


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
bot.run("")
