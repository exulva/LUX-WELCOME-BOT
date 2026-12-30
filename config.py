import os


def emoji_id(variable: str) -> int | None:
    value = os.getenv(variable, "").strip()
    return int(value) if value.isdecimal() else None


WELCOME_EMOJI_ID = emoji_id("WELCOME_EMOJI_ID")
STAFF_EMOJI_ID = emoji_id("STAFF_EMOJI_ID")
CUSTOMIZE_EMOJI_ID = emoji_id("CUSTOMIZE_EMOJI_ID")
