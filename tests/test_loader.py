import pytest
from docx import Document
from src.ingestion import loader


def test_load_text(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("This is a RAG test.", encoding="utf-8")

    result = loader.load_text(file)

    assert len(result) == 1
    assert result[0]["text"] == "This is a RAG test."
    assert result[0]["metadata"]["source"] == "sample.txt"
    assert result[0]["metadata"]["file_type"] == "txt"


def test_load_empty_text(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_text("", encoding="utf-8")

    assert loader.load_text(file) == []


def test_load_markdown(tmp_path):
    file = tmp_path / "sample.md"
    file.write_text("# RAG Project", encoding="utf-8")

    result = loader.load_document(file)

    assert result[0]["text"] == "# RAG Project"
    assert result[0]["metadata"]["file_type"] == "md"


def test_load_docx(tmp_path):
    file = tmp_path / "sample.docx"

    doc = Document()
    doc.add_paragraph("First paragraph")
    doc.add_paragraph("")
    doc.add_paragraph("Second paragraph")
    doc.save(file)

    result = loader.load_docx(file)

    assert len(result) == 1
    assert result[0]["text"] == "First paragraph\nSecond paragraph"
    assert result[0]["metadata"]["file_type"] == "docx"
    assert result[0]["metadata"]["page"] is None


def test_load_empty_docx(tmp_path):
    file = tmp_path / "empty.docx"
    Document().save(file)

    assert loader.load_docx(file) == []


def test_load_pdf(monkeypatch, tmp_path):
    class FakePage:
        def __init__(self, text):
            self.text = text

        def extract_text(self):
            return self.text

    class FakeReader:
        def __init__(self, file_path):
            self.pages = [
                FakePage("First PDF page"),
                FakePage("   "),
                FakePage("Third PDF page")
            ]

    monkeypatch.setattr(loader, "PdfReader", FakeReader)

    file = tmp_path / "sample.pdf"
    file.touch()

    result = loader.load_pdf(file)

    assert len(result) == 2
    assert result[0]["text"] == "First PDF page"
    assert result[0]["metadata"]["page"] == 1
    assert result[1]["text"] == "Third PDF page"
    assert result[1]["metadata"]["page"] == 3


def test_unsupported_file_format(tmp_path):
    file = tmp_path / "sample.csv"
    file.touch()

    with pytest.raises(ValueError):
        loader.load_document(file)


def test_load_document_txt(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Document routing test.", encoding="utf-8")

    result = loader.load_document(file)

    assert result[0]["text"] == "Document routing test."
