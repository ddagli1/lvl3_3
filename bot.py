import discord
from discord.ext import commands
import random

import config
import database

# Bot başladığında veri tabanını hazırlayalım
database.veritabani_hazirla()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


# 1. BUTON TASARIMI
class MeslekOnerButonu(discord.ui.View):
    @discord.ui.button(label="🎲 Bana Rastgele Meslek Öner!", style=discord.ButtonStyle.green)
    async def butona_tiklandi(self, interaction: discord.Interaction, button: discord.ui.Button):
        # SQLite'dan meslek listesini alıyoruz
        liste = database.meslekleri_getir()
        secilen = random.choice(liste) # (isim, bilgi) seklinde gelir
        
        cevap = f"✨ **Öneri:** {secilen[0]}\n💡 {secilen[1]}"
        await interaction.response.send_message(cevap, ephemeral=True)


# 2. BOT HAZIR OLDUĞUNDA ÇALIŞAN KISIM
@bot.event
async def on_ready():
    print(f"Botumuz açıldı: {bot.user}")


# 3. YAZILI KOMUT 1: !meslekler
@bot.command()
async def meslekler(ctx):
    liste = database.meslekleri_getir()
    
    await ctx.send("📋 **Mevcut Kariyer Yolları (SQLite Veri Tabanından):**")
    for meslek in liste:
        await ctx.send(f"• **{meslek[0]}**: {meslek[1]}")


# 4. YAZILI KOMUT 2: !basla (Butonlu Komut)
@bot.command()
async def basla(ctx):
    await ctx.send("Kariyer keşfine hoş geldin! Butona basarak dene:", view=MeslekOnerButonu())


# Botu çalıştır
bot.run(config.TOKEN)