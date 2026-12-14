import hashlib
from pathlib import Path

import pymupdf
import pytest

from blackout_proof.receipt import review


def test_receipt(tmp_path: Path) -> None:
    path = tmp_path / "example.pdf"
    with pymupdf.open() as doc:
        doc.new_page()
        doc.save(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert review(path, digest)["pageCount"] == 1
    with pytest.raises(ValueError):
        review(path, "0" * 64)
