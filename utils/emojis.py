import discord

from config import CUSTOMIZE_EMOJI_ID, STAFF_EMOJI_ID, WELCOME_EMOJI_ID


FALLBACKS = {
    "welcome": "✨",
    "staff": "👤",
    "customize": "🛠️",
}

EMOJI_IDS = {
    "welcome": WELCOME_EMOJI_ID,
    "staff": STAFF_EMOJI_ID,
    "customize": CUSTOMIZE_EMOJI_ID,
}


def get_emoji(guild: discord.Guild, name: str) -> str:
    emoji_id = EMOJI_IDS[name]
    custom_emoji = guild.get_emoji(emoji_id) if emoji_id else None
    return str(custom_emoji) if custom_emoji else FALLBACKS[name]
