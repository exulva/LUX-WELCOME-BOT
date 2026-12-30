import os


def emoji_id(variable: str) -> int | None:
    value = os.getenv(variable, "").strip()
    return int(value) if value.isdecimal() else None


WELCOME_EMOJI_ID = emoji_id("WELCOME_EMOJI_ID") or 1587788605844361299
STAFF_EMOJI_ID = emoji_id("STAFF_EMOJI_ID") or 158778769116855347
CUSTOMIZE_EMOJI_ID = emoji_id("CUSTOMIZE_EMOJI_ID") or 1587787788864979085
