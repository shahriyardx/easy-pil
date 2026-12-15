"""Recognize emoji as indivisible text units and resolve their artwork at draw time."""

from collections.abc import Iterator, Mapping
from functools import lru_cache
import re

import emoji
import grapheme
from PIL.Image import Image
from requests import RequestException

from .utils import load_image

EmojiSource = bool | Mapping[str, Image]
_DISCORD = re.compile(r"<a?:[a-zA-Z0-9_]+:([0-9]{1,20})>")


def clusters(text: str, source: EmojiSource) -> Iterator[str]:
    """Keep Discord tags and grapheme clusters intact when cutting a line."""
    start = 0
    if source:
        for match in _DISCORD.finditer(text):
            yield from grapheme.graphemes(text[start : match.start()])
            yield match.group()
            start = match.end()
    yield from grapheme.graphemes(text[start:])


def runs(text: str, source: EmojiSource) -> Iterator[tuple[str, bool]]:
    """Keep neighboring letters together for shaping and kerning."""
    if not source:
        yield text, False
        return

    start = 0
    end = 0
    for token in clusters(text, source):
        end += len(token)
        if source is True:
            is_icon = emoji.is_emoji(token) or _DISCORD.fullmatch(token)
        else:
            is_icon = token in source
        if is_icon:
            if start < end - len(token):
                yield text[start : end - len(token)], False
            yield token, True
            start = end
    if start < end:
        yield text[start:], False


@lru_cache(maxsize=256)
def _download(url: str) -> Image:
    return load_image(url)


def artwork(token: str, source: EmojiSource) -> Image | None:
    """Fetch only recognized IDs. A mapping is always local, even on a miss."""
    if isinstance(source, Mapping):
        return source[token]

    match = _DISCORD.fullmatch(token)
    if match:
        url = f"https://cdn.discordapp.com/emojis/{match[1]}.png"
    else:
        # Twemoji retains variation selectors only inside joined sequences.
        if "\u200d" not in token:
            token = token.replace("\ufe0f", "")
        code = "-".join(f"{ord(char):x}" for char in token)
        url = f"https://cdn.jsdelivr.net/gh/jdecked/twemoji@17.0.2/assets/72x72/{code}.png"

    try:
        return _download(url)
    except (RequestException, OSError):
        return None
