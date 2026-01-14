import discord
import random 
from discord.ext import commands
import os
import requests 
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='.', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

   # .saludo Zoe respuesta: hola zoe 
@bot.command()
async def saludo(ctx, nombre) :
    await  ctx.send(f"Hola {nombre} bienvenido")


@bot.command()
async def suma(ctx, numero1:int, numero2:int):
    await ctx.send(f"La suma es: {numero1 + numero2}")

@bot.command()
async def resta(ctx, numero1:int, numero2:int):
    await ctx.send(f"La resta es: {numero1 - numero2}")
    
@bot.command()
async def potencia (ctx, numero1:int, numero2:int):
    await ctx.send(f"La potencia es: {numero1 ** numero2}")

@bot.command()
async def raiz (ctx, numero1:int):
    await ctx.send(f"La raiz es: {numero1 ** (0.5)}")

@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

@bot.command()
async def meme(ctx):
        with open("imagenes/meme 1.jpeg","rb") as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

@bot.command()
async def memes(ctx):
    imagenes = os.listdir('imagenes')
    with open(f'imagenes/{random.choice(imagenes)}', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def poke(ctx,arg):
    try:
        pokemon = arg.split(" ",1)[0].lower()
        result = requests.get("https://pokeapi.co/api/v2/pokemon/"+pokemon)
        if result.text == "Not Found":
            await ctx.send("Pokemon no encontrado")
        else:
            image_url = result.json()["sprites"]["front_default"]
            print(image_url)
            await ctx.send(image_url)

    except Exception as e:
        print("Error:", e)
@poke.error
async def error_type(ctx,error):
    if isinstance(error,commands.errors.MissingRequiredArgument):
        await ctx.send("Tienes que darme un pokemon")

@bot.command()
async def limpiar(ctx):
    await ctx.channel.purge()
    await ctx.send("Mensajes eliminados", delete_after = 3)

@bot.command()
async def residuos(ctx,*,nombre:str):
    lista_residuos = ["papel","pilas","plastico","vidrio"]
    if nombre in lista_residuos:
        await ctx.send(f"te puedo decir como reciclar el {nombre}")
        if nombre == "papel":
            await ctx.send("Aqui te decimos los pasos para reciclar:")
            await ctx.send("1.es reciclable ")
            await ctx.send("2. tiralo en un contenedor azul")
        if nombre == "pilas":
            await ctx.send("Aqui te decimos los pasos para reciclar:")
            await ctx.send("1.son reciduos especiales ")
            await ctx.send("2. llevarlo a un centro de acopio")
        if nombre == "plastico":
            await ctx.send("Aqui te decimos los pasos para reciclar:")
            await ctx.send("1.es reciclable ")
            await ctx.send("2. tiralo en un contenedor amarillo")
        if nombre == "vidrio":
            await ctx.send("Aqui te decimos los pasos para reciclar:")
            await ctx.send("1.es reciclable ")
            await ctx.send("2. tiralo en un contenedor verde")
             
             
             
