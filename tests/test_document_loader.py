from pathlib import Path

import pytest

from src.document_ai.document_loader import DocumentLoader


def test_load_text_file(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text(
        "This is a sample HR policy.",
        encoding="utf-8"
    )

    loader = DocumentLoader()
    result = loader.load_document(file_path)

    assert result == "This is a sample HR policy."


def test_load_missing_file():
    loader = DocumentLoader()

    with pytest.raises(FileNotFoundError):
        loader.load_document("missing_document.txt")


def test_unsupported_file(tmp_path):
    file_path = tmp_path / "sample.docx"
    file_path.write_text("Sample content", encoding="utf-8")

    loader = DocumentLoader()

    with pytest.raises(ValueError):
        loader.load_document(file_path)


def test_empty_text_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    loader = DocumentLoader()
    result = loader.load_document(file_path)

    assert result == ""
    
import pymupdf


def test_load_pdf_file(tmp_path):
    file_path = tmp_path / "sample.pdf"

    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((50, 50), "Sample PDF document")
    document.save(file_path)
    document.close()

    loader = DocumentLoader()
    result = loader.load_document(file_path)

    assert "Sample PDF document" in result