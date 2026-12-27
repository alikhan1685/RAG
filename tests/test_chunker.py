import pytest
from src.chunking.chunker import chunk_text


def test_chunk_text_basic():
    result = chunk_text("ABCDEFGHIJ", chunk_size=6, overlap=2)
    assert result == ["ABCDEF", "EFGHIJ"]


def test_chunk_text_empty():
    assert chunk_text("") == []


def test_chunk_text_whitespace():
    assert chunk_text("     ") == []


def test_chunk_text_without_overlap():
    result = chunk_text("ABCDEFGHIJ", chunk_size=5, overlap=0)
    assert result == ["ABCDE", "FGHIJ"]


def test_chunk_size_must_be_positive():
    with pytest.raises(ValueError):
        chunk_text("Hello", chunk_size=0)


def test_negative_overlap():
    with pytest.raises(ValueError):
        chunk_text("Hello", chunk_size=5, overlap=-1)


def test_overlap_must_be_smaller_than_chunk_size():
    with pytest.raises(ValueError):
        chunk_text("Hello", chunk_size=5, overlap=5)
