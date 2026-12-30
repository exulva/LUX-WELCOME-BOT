import sqlite3
from pathlib import Path


class Database:
    def __init__(self, path: str):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute(
            """CREATE TABLE IF NOT EXISTS welcome_settings (
                guild_id INTEGER PRIMARY KEY,
                channel_id INTEGER,
                message TEXT NOT NULL DEFAULT 'Welcome to **{guild.name}**\\n{staff_emoji} {user.mention} is server member **#{guild.count}**'
            )"""
        )
        self.connection.commit()

    def get(self, guild_id: int):
        row = self.connection.execute(
            "SELECT * FROM welcome_settings WHERE guild_id=?", (guild_id,)
        ).fetchone()
        if row is None:
            self.connection.execute(
                "INSERT OR IGNORE INTO welcome_settings(guild_id) VALUES(?)",
                (guild_id,),
            )
            self.connection.commit()
            return self.get(guild_id)
        return row

    def set(self, guild_id: int, key: str, value):
        if key not in {"channel_id", "message"}:
            raise ValueError("Geçersiz karşılama ayarı.")
        self.connection.execute(
            f"UPDATE welcome_settings SET {key}=? WHERE guild_id=?",
            (value, guild_id),
        )
        self.connection.commit()
