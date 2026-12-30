import discord
from discord import app_commands
from discord.ext import commands
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

class RiseBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)
        
    async def setup_hook(self):
        await self.tree.sync()
        print("Komutlar senkronize edildi.")

bot = RiseBot()

BILGI = {
    "sinif": "Rise Online'da şu an oynanabilir sınıflar: Warrior, Assassin, Mage, Priest.",
    "irk": "Oyunda 2 ırk var: Human ve Elf.",
    "seviye": "Maksimum seviye şu an 80.",
    "zindan": "Popüler zindanlar: Abyss Dungeon, Crystal Cave, Ancient Temple.",
    "pvp": "PvP alanları: Arena, Castle Siege ve açık dünya PvP.",
    "premium": "Premium hesap ekstra avantajlar verir.",
}

@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı!")

@bot.tree.command(name="soru", description="Rise Online hakkında soru sor")
@app_commands.describe(soru="Sorunu yaz")
async def soru(interaction: discord.Interaction, soru: str):
    soru = soru.lower()
    cevap = "Bu konuda bilgim yok."
    for anahtar, bilgi in BILGI.items():
        if anahtar in soru:
            cevap = bilgi
            break
    await interaction.response.send_message(cevap)

@bot.tree.command(name="siniflar", description="Sınıfları gösterir")
async def siniflar(interaction: discord.Interaction):
    await interaction.response.send_message(BILGI["sinif"])

@bot.tree.command(name="irklar", description="Irkları gösterir")
async def irklar(interaction: discord.Interaction):
    await interaction.response.send_message(BILGI["irk"])

@bot.tree.command(name="seviye", description="Seviye bilgisi")
async def seviye(interaction: discord.Interaction):
    await interaction.response.send_message(BILGI["seviye"])

@bot.tree.command(name="zindan", description="Zindan bilgisi")
async def zindan(interaction: discord.Interaction):
    await interaction.response.send_message(BILGI["zindan"])

@bot.tree.command(name="pvp", description="PvP bilgisi")
async def pvp(interaction: discord.Interaction):
    await interaction.response.send_message(BILGI["pvp"])

@bot.tree.command(name="premium", description="Premium bilgisi")
async def premium(interaction: discord.Interaction):
    await interaction.response.send_message(BILGI["premium"])

@bot.tree.command(name="yardim", description="Komut listesi")
async def yardim(interaction: discord.Interaction):
    embed = discord.Embed(title="Rise Online Bot", color=0x00ff00)
    embed.add_field(name="/soru", value="Soru sor", inline=False)
    embed.add_field(name="/siniflar", value="Sınıflar", inline=True)
    embed.add_field(name="/yardim", value="Bu menü", inline=True)
    await interaction.response.send_message(embed=embed)

bot.run(TOKEN)
