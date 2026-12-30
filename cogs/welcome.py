import discord
from discord import app_commands
from discord.ext import commands

from utils.embeds import LuxEmbed
from utils.emojis import get_emoji


class Welcome(commands.GroupCog, group_name="hosgeldin", group_description="Hoş geldin mesajı ayarları"):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        settings = self.bot.db.get(member.guild.id)
        channel = member.guild.get_channel(settings["channel_id"]) if settings["channel_id"] else None
        if not isinstance(channel, discord.TextChannel):
            return

        message = settings["message"]
        replacements = {
            "{guild.name}": member.guild.name,
            "{guild.count}": str(member.guild.member_count or len(member.guild.members)),
            "{user.mention}": member.mention,
            "{channel}": channel.mention,
            "{welcome_emoji}": get_emoji(member.guild, "welcome"),
            "{staff_emoji}": get_emoji(member.guild, "staff"),
            "{customize_emoji}": get_emoji(member.guild, "customize"),
        }
        for placeholder, value in replacements.items():
            message = message.replace(placeholder, value)

        embed = LuxEmbed(f"Welcome to {member.guild.name}", message)
        embed.set_thumbnail(url=member.display_avatar.url)
        await channel.send(embed=embed)

    @app_commands.command(name="kanal", description="Hoş geldin mesajının gönderileceği kanalı ayarlar")
    @app_commands.checks.has_permissions(manage_guild=True)
    async def kanal(self, interaction: discord.Interaction, kanal: discord.TextChannel):
        self.bot.db.set(interaction.guild_id, "channel_id", kanal.id)
        await interaction.response.send_message(
            embed=LuxEmbed.success("Karşılama Kanalı Ayarlandı", f"Mesajlar {kanal.mention} kanalına gönderilecek."),
            ephemeral=True,
        )

    @app_commands.command(name="mesaj", description="Hoş geldin mesajı metnini ve yer tutucularını ayarlar")
    @app_commands.checks.has_permissions(manage_guild=True)
    @app_commands.describe(metin="Metin: {guild.name}, {guild.count}, {user.mention}, {channel}, {welcome_emoji}, {staff_emoji}, {customize_emoji}")
    async def mesaj(self, interaction: discord.Interaction, metin: str):
        self.bot.db.set(interaction.guild_id, "message", metin[:3500])
        await interaction.response.send_message(
            embed=LuxEmbed.success("Karşılama Metni Kaydedildi", "Üye katıldığında yeni metin kullanılacak."),
            ephemeral=True,
        )

    @app_commands.command(name="deneme", description="Karşılama mesajını kendiniz için önizler")
    async def deneme(self, interaction: discord.Interaction):
        settings = self.bot.db.get(interaction.guild_id)
        message = settings["message"]
        replacements = {
            "{guild.name}": interaction.guild.name,
            "{guild.count}": str(interaction.guild.member_count or len(interaction.guild.members)),
            "{user.mention}": interaction.user.mention,
            "{channel}": interaction.channel.mention,
            "{welcome_emoji}": get_emoji(interaction.guild, "welcome"),
            "{staff_emoji}": get_emoji(interaction.guild, "staff"),
            "{customize_emoji}": get_emoji(interaction.guild, "customize"),
        }
        for placeholder, value in replacements.items():
            message = message.replace(placeholder, value)
        embed = LuxEmbed(f"Welcome to {interaction.guild.name}", message)
        embed.set_thumbnail(url=interaction.user.display_avatar.url)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @app_commands.command(name="durum", description="Hoş geldin botu ayar durumunu gösterir")
    async def durum(self, interaction: discord.Interaction):
        settings = self.bot.db.get(interaction.guild_id)
        channel = interaction.guild.get_channel(settings["channel_id"]) if settings["channel_id"] else None
        await interaction.response.send_message(
            embed=LuxEmbed.info(
                "Karşılama Ayarları",
                f"Kanal: {channel.mention if channel else 'Ayarlanmamış'}",
            ),
            ephemeral=True,
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(Welcome(bot))
