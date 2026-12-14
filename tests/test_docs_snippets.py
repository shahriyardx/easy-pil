"""Every ```python block in the docs runs."""

import importlib.util
import re
from pathlib import Path

import pytest

from easy_pil import Editor

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted(
    [*(ROOT / "docs" / "guide").glob("*.md"), *(ROOT / "docs" / "api").glob("*.md")]
)
BLOCK = re.compile(r"^```python\n(.*?)^```", re.DOTALL | re.MULTILINE)
CASES = [
    pytest.param(code, id=f"{page.stem}-{i}")
    for page in PAGES
    for i, code in enumerate(BLOCK.findall(page.read_text(encoding="utf-8")))
]


def _samples(dest: Path) -> None:
    spec = importlib.util.spec_from_file_location(
        "build_assets", ROOT / "docs" / "scripts" / "build_assets.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.make_samples(dest)


def test_guide_has_runnable_blocks() -> None:
    assert len(CASES) >= 20


@pytest.mark.parametrize("code", CASES)
def test_block_runs(code: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _samples(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(Editor, "show", lambda self: None)
    exec(compile(code, "<docs>", "exec"), {"__name__": "__main__"})  # noqa: S102
