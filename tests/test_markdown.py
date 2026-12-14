"""Tests for markdown text rendering."""

import unittest

from easy_pil import Canvas, Editor, Font
from easy_pil.gif_editor import frame_method
from easy_pil.markdown import parse_block, parse_inline

PLAIN = frozenset()
BOLD = frozenset({"bold"})
ITALIC = frozenset({"italic"})


class TestParseInline(unittest.TestCase):
    """Inline marks become styled runs."""

    def test_plain_text(self) -> None:
        assert parse_inline("hello") == [("hello", PLAIN)]

    def test_bold(self) -> None:
        assert parse_inline("a **b** c") == [("a ", PLAIN), ("b", BOLD), (" c", PLAIN)]

    def test_italic_with_star_and_underscore(self) -> None:
        assert parse_inline("*a* _b_") == [("a", ITALIC), (" ", PLAIN), ("b", ITALIC)]

    def test_underscore_inside_word_is_text(self) -> None:
        assert parse_inline("snake_case_name") == [("snake_case_name", PLAIN)]

    def test_strike(self) -> None:
        assert parse_inline("~~old~~") == [("old", frozenset({"strike"}))]

    def test_code_content_is_not_parsed(self) -> None:
        assert parse_inline("`**x**`") == [("**x**", frozenset({"code"}))]

    def test_italic_inside_bold(self) -> None:
        assert parse_inline("**bold *it***") == [
            ("bold ", BOLD),
            ("it", frozenset({"bold", "italic"})),
        ]

    def test_unclosed_mark_is_text(self) -> None:
        assert parse_inline("**open") == [("**open", PLAIN)]


class TestParseBlock(unittest.TestCase):
    """Line prefixes become block kinds."""

    def test_headings(self) -> None:
        assert parse_block("# Title") == ("h1", "Title")
        assert parse_block("## Sub") == ("h2", "Sub")
        assert parse_block("### Small") == ("h3", "Small")

    def test_bullets(self) -> None:
        assert parse_block("- item") == ("bullet", "item")
        assert parse_block("* item") == ("bullet", "item")

    def test_quote(self) -> None:
        assert parse_block("> said") == ("quote", "said")

    def test_blank_and_plain(self) -> None:
        assert parse_block("   ") == ("blank", "")
        assert parse_block("#hashtag") == ("text", "#hashtag")


class TestEditorMarkdown(unittest.TestCase):
    """Editor.markdown draws the parsed text."""

    def _draw(self, text: str, max_width: float | None = None) -> Editor:
        editor = Editor(Canvas((600, 400), color="white"))
        return editor.markdown((10, 10), text, size=24, max_width=max_width)

    @staticmethod
    def _ink(editor: Editor) -> int:
        return sum(editor.image.convert("L").histogram()[:128])

    def test_returns_editor_and_sets_bbox(self) -> None:
        editor = Editor(Canvas((300, 100), color="white"))
        assert editor.markdown((10, 10), "hi") is editor
        left, top, right, bottom = editor.last_text_bbox
        assert left >= 10 and top >= 10 and right > left and bottom > top

    def test_marks_are_not_drawn(self) -> None:
        editor = self._draw("**Hello**")
        width = editor.last_text_bbox[2] - editor.last_text_bbox[0]
        assert abs(width - Font.poppins("bold", 24).getlength("Hello")) <= 3

    def test_bold_uses_more_ink(self) -> None:
        assert self._ink(self._draw("**Hello world**")) > self._ink(
            self._draw("Hello world")
        )

    def test_heading_is_taller(self) -> None:
        plain = self._draw("Hello").last_text_bbox
        heading = self._draw("# Hello").last_text_bbox
        assert heading[3] - heading[1] > plain[3] - plain[1]

    def test_long_text_wraps(self) -> None:
        text = "word " * 30
        wide = self._draw(text, max_width=580).last_text_bbox
        narrow = self._draw(text, max_width=150).last_text_bbox
        assert narrow[3] - narrow[1] > wide[3] - wide[1]
        assert narrow[2] <= 10 + 150

    def test_newline_starts_new_line(self) -> None:
        one = self._draw("a b").last_text_bbox
        two = self._draw("a\nb").last_text_bbox
        assert two[3] - two[1] > one[3] - one[1]

    def test_bullet_and_quote_indent_text(self) -> None:
        plain = self._draw("item").last_text_bbox
        bullet = self._draw("- item")
        quote = self._draw("> item")
        assert self._ink(bullet) > self._ink(self._draw("item"))
        assert quote.last_text_bbox[0] <= plain[0]
        assert quote.last_text_bbox[2] > plain[2]

    def test_custom_font_dict_falls_back_to_regular(self) -> None:
        regular = Font.montserrat(size=20)
        editor = Editor(Canvas((300, 100), color="white"))
        editor.markdown((10, 10), "**a** *b* c", font={"regular": regular})
        assert self._ink(editor) > 0

    def test_unknown_font_family_raises(self) -> None:
        editor = Editor(Canvas((100, 100)))
        with self.assertRaises(ValueError):
            editor.markdown((0, 0), "x", font="comic")

    def test_runs_on_gif_frames(self) -> None:
        assert frame_method("markdown") is not None


if __name__ == "__main__":
    unittest.main()
