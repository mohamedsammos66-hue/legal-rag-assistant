"""Tests for the tools. They need no API key and no model download."""
import pytest
from langchain_chroma import Chroma
from langchain_core.embeddings import DeterministicFakeEmbedding

from src import setup_data, tools


@pytest.fixture(scope="module", autouse=True)
def sample_data():
    setup_data.create_documents()
    setup_data.create_database()


def test_sql_finds_lawyer():
    out = tools.query_matter_database.invoke(
        "SELECT name FROM Lawyers WHERE specialty = 'Corporate Law'")
    assert "Ahmed Youssef" in out


def test_sql_is_read_only():
    out = tools.query_matter_database.invoke("DELETE FROM Lawyers")
    assert "readonly" in out
    assert "Sara Nabil" in tools.query_matter_database.invoke("SELECT name FROM Lawyers")


def test_template_comes_from_mcp_server():
    # This line exists only in mcp_server.py, so the call must have reached the server
    assert "Confidentiality terms apply." in tools.mcp_fetch_template.invoke("nda")


def test_unknown_template():
    assert "not found" in tools.mcp_fetch_template.invoke("WILL")


def test_search_returns_sources(monkeypatch):
    # Fake embeddings: checks loading, storage and citation format, not search quality
    db = Chroma.from_documents(tools.load_chunks(), DeterministicFakeEmbedding(size=32))
    monkeypatch.setattr(tools, "get_vector_db", lambda: db)
    out = tools.search_legal_documents.invoke("NDA penalty")
    assert out.count("[Source: docs/contract_") == 3
