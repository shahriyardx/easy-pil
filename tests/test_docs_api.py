"""Every public name and public method has an API heading."""

import re
from pathlib import Path

import easy_pil
from easy_pil.effect import Effect

API = Path(__file__).resolve().parents[1] / "docs" / "api"
SKIP = {"__version__", "version_info"}


def _headings() -> set[str]:
    text = "\n".join(p.read_text(encoding="utf-8") for p in API.glob("*.md"))
    return set(re.findall(r"^#{2,4}\s+`?([A-Za-z_]\w*)", text, re.MULTILINE))


def test_every_public_name_has_a_heading() -> None:
    headings = _headings()
    missing = sorted(n for n in easy_pil.__all__ if n not in SKIP and n not in headings)
    assert not missing, f"no API heading for: {missing}"


def test_every_public_method_has_a_heading() -> None:
    headings = _headings()
    missing = []
    for name in easy_pil.__all__:
        obj = getattr(easy_pil, name)
        if not isinstance(obj, type) or issubclass(obj, Effect):
            continue
        for attr, value in vars(obj).items():
            if attr.startswith("_"):
                continue
            is_member = callable(value) or isinstance(
                value, (property, classmethod, staticmethod)
            )
            if is_member and attr not in headings:
                missing.append(f"{name}.{attr}")
    assert not missing, f"no API heading for: {sorted(missing)}"


def _api_text() -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in API.glob("*.md"))


def test_no_docstring_leftovers() -> None:
    text = _api_text()
    assert not re.findall(r"[A-Za-z)]\d+(?:\.\d+)?\.\s*\|", text), (
        "cut 'by default' text"
    )
    assert not re.findall(r":(?:class|meth|func|attr|obj|mod):`", text), "Sphinx role"
    assert not re.findall(r"Returns: (\S+) \1\b", text), "repeated return type"


def test_coroutines_are_shown_as_async() -> None:
    import inspect

    text = _api_text()
    names = set()
    for name in easy_pil.__all__:
        obj = getattr(easy_pil, name)
        if inspect.iscoroutinefunction(obj):
            names.add(name)
        elif isinstance(obj, type):
            for attr, value in vars(obj).items():
                func = getattr(value, "__func__", value)
                if not attr.startswith("_") and inspect.iscoroutinefunction(func):
                    names.add(attr)
    assert names
    for name in names:
        assert re.search(rf"^async (?:\w+\.)?{name}\(", text, re.MULTILINE), name


def test_blend_guide_matches_code() -> None:
    from easy_pil import Canvas, Editor

    this = Editor(Canvas((2, 2), color="red"))
    other = Editor(Canvas((2, 2), color="blue"))
    assert this.blend(other, alpha=0).image.getpixel((0, 0))[:3] == (0, 0, 255)
    guide = (API.parent / "guide" / "editor-basics.md").read_text(encoding="utf-8")
    assert "`alpha=0` shows only the other image" in guide
