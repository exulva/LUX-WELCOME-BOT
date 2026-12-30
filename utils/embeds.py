from datetime import datetime, timezone

import discord


class LuxEmbed(discord.Embed):
    def __init__(self, title: str, description: str | None = None, *, color=None):
        super().__init__(
            title=f"✦ {title}",
            description=description,
            color=color or discord.Color.from_rgb(91, 48, 190),
            timestamp=datetime.now(timezone.utc),
        )
        self.set_footer(text="LUX TECHNOLOGIES | WELCOME SYSTEM")

    @classmethod
    def success(cls, title: str, description: str | None = None):
        return cls(title, f"🟢 {description}" if description else None, color=discord.Color.green())

    @classmethod
    def error(cls, title: str, description: str | None = None):
        return cls(title, f"❌ {description}" if description else None, color=discord.Color.red())

    @classmethod
    def info(cls, title: str, description: str | None = None):
        return cls(title, description)
