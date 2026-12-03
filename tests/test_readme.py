"""Run the README's quickstart snippets against the public API."""

import re
from pathlib import Path

import pytest
from PIL import Image


@pytest.mark.parametrize(
    ("section", "output"),
    [("Quick Example", "output.png"), ("Effects System", "out.png")],
)
def test_readme_quickstart(
    section: str, output: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The documented snippets produce readable PNG files."""
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(
        encoding="utf-8",
    )
    section_text = readme.split(f"\n## {section}\n", 1)[1]
    snippet = re.search(r"```python\n(.*?)\n```", section_text, re.DOTALL)
    assert snippet is not None
    monkeypatch.chdir(tmp_path)
    with Image.new("RGB", (32, 32), "orange") as source:
        source.save("image.jpg")

    exec(compile(snippet.group(1), f"README.md ({section})", "exec"), {})

    with Image.open(output) as image:
        assert image.format == "PNG"
        image.load()
