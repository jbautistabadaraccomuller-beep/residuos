import discord
from discord.ext import commands

bot = commands.Bot(command_prefix="?", intents=discord.Intents.all())

materiales = {
    "madera": "5 - 10 años (dependiendo del tratamiento)",
    "acero": "50 - 100 años",
    "plástico": "10 - 30 años",
    "vidrio": "Prácticamente ilimitada si no se rompe",
    "hormigón": "50 - 100 años, más con buen mantenimiento",
    "cobre": "200+ años"
}

# ✅ Poner aquí el ID de tu canal
ID_CANAL = 1425249323863773379 # ← Cambia este número por el real

@bot.event
async def on_ready():
    print(f"✅ Bot conectado como: {bot.user}")
    
    canal = bot.get_channel(ID_CANAL)
    if canal:
        await canal.send(
            "👋 ¡Hola! Ya estoy activo ✅\n\n"
            "📌 **Comandos disponibles:**\n"
            "• `?lista` → Muestra todos los materiales\n"
            "• `?vida <material>` → Muestra la vida útil del material\n\n"
            "Ejemplo: `?vida madera`"
        )
    else:
        print("⚠️ No pude encontrar el canal. Revisa el ID.")

@bot.command()
async def vida(ctx, material: str):
    material = material.lower()
    if material in materiales:
        await ctx.send(f"📦 **{material.capitalize()}** → Vida útil: **{materiales[material]}**")
    else:
        await ctx.send("❌ Ese material no está en la lista.\nUsa `?lista` para ver materiales disponibles.")

@bot.command()
async def lista(ctx):
    lista_materiales = ", ".join(materiales.keys())
    await ctx.send(f"📍 Materiales disponibles:\n**{lista_materiales}**")


bot.run("jtewgwavbreiqbwrg4up3qypgtp94wqgptp78gwip4p39pgtpgwpayf4o3")
