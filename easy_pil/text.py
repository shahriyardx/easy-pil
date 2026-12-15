"""Text module for wrapping text and font together."""

from PIL import ImageFont

from ._emoji import EmojiSource
from ._text_layout import (
    Block,
    Overflow,
    Typesetter,
    dimensions,
    single_line,
    text_block,
)
from .font import Font


class Text:
    """
    Text class.

    Parameters
    ----------
    text : str
        Text
    font : ImageFont.FreeTypeFont
        Font for text
    color : Color, optional
        Font color, by default "black"

    """

    def __init__(
        self,
        text: str,
        font: ImageFont.FreeTypeFont | Font,
        color: int | str | tuple[int, int, int] | tuple[int, int, int, int] = "black",
        anchor: str | None = None,
        *,
        max_width: int | None = None,
        max_lines: int | None = None,
        overflow: Overflow | None = None,
        min_size: int = 1,
        emoji: EmojiSource = False,
    ) -> None:
        """Initialize Text with content, font, and color."""
        self.text = text
        self.color = color
        self.anchor = anchor
        self.max_width = max_width
        self.max_lines = max_lines
        self.overflow: Overflow | None = overflow
        self.min_size = min_size
        self.emoji = emoji

        if isinstance(font, Font):
            self.font = font.font
        else:
            self.font = font

    def _advance(self, space: bool) -> float:
        sentence = self.text + " " if space else self.text
        if self.emoji:
            return Typesetter(self.font, 0, self.emoji).line(sentence).advance
        return self.font.getlength(sentence)

    def _layout(self) -> Block:
        if self.max_width is None:
            if self.max_lines is not None or self.overflow is not None:
                raise ValueError("Text requires max_width for line limits or overflow")
            return single_line(self.text, self.font, 0, self.emoji, "lt")
        return text_block(
            self.text,
            self.font,
            self.max_width,
            max_lines=self.max_lines,
            overflow=self.overflow,
            min_size=self.min_size,
            emoji=self.emoji,
        )

    def getsize(self) -> tuple[float, float]:
        """
        Get the width and height of the text.

        Returns
        -------
        tuple[float, float]
            Width and height of the text bounding box.

        """
        if self.emoji or self.max_width is not None:
            return dimensions(self._layout().bbox)
        bbox = self.font.getbbox(self.text)
        return bbox[2], bbox[3]
