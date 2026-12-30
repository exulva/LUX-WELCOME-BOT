import asyncio
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

from database import Database
from cogs.welcome import Welcome
from utils.embeds import LuxEmbed


class WelcomeBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True
        super().__init__(command_prefix=commands.when_mentioned, intents=intents)
        self.db = Database(os.getenv("DATABASE_PATH", "data/welcome.db"))

    async def setup_hook(self):
        await self.add_cog(Welcome(self))
        test_guild_id = os.getenv("TEST_GUILD_ID")
        if test_guild_id:
            guild = discord.Object(id=int(test_guild_id))
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
        else:
            await self.tree.sync()

    async def on_ready(self):
        print(f"LUX Hoşgeldin Botu aktif: {self.user}")

    async def on_app_command_error(self, interaction: discord.Interaction, error: Exception):
        if isinstance(error, discord.app_commands.MissingPermissions):
            message = "Bu komut için sunucuyu yönetme yetkiniz olmalı."
        else:
            message = "Komut uygulanırken hata oluştu. Bot izinlerini ve kanal ayarlarını kontrol edin."
        embed = LuxEmbed.error("Komut Hatası", message)
        if interaction.response.is_done():
            await interaction.followup.send(embed=embed, ephemeral=True)
        else:
            await interaction.response.send_message(embed=embed, ephemeral=True)


async def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN ortam değişkeni tanımlı değil.")
    async with WelcomeBot() as bot:
        await bot.start(token)


if __name__ == "__main__":
    asyncio.run(main())
