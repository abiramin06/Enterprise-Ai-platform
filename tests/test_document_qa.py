import pytest

from src.document_ai.document_qa import DocumentQA


def test_empty_question():
    qa = DocumentQA.__new__(DocumentQA)

    with pytest.raises(ValueError, match="Question cannot be empty"):
        qa.ask_question("sample.txt", "")


def test_whitespace_question():
    qa = DocumentQA.__new__(DocumentQA)

    with pytest.raises(ValueError, match="Question cannot be empty"):
        qa.ask_question("sample.txt", "   ")