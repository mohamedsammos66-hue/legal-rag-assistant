"""The three tools the agent can choose from: document search, SQL and MCP templates."""
import asyncio
import sqlite3
from contextlib import closing
from functools import lru_cache
from pathlib import Path

from fastmcp import Client
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.tools import tool
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.setup_data import DB_PATH, DOCS_DIR, ROOT

MCP_SERVER = Path(__file__).with_name("mcp_server.py")
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"


def load_chunks() -> list[Document]:
    """Read every contract and split it into overlapping chunks."""
    docs = [
        Document(page_content=p.read_text(encoding="utf-8"),
                 metadata={"source": p.relative_to(ROOT).as_posix()})
        for p in sorted(DOCS_DIR.glob("*.txt"))
    ]
    return RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(docs)


@lru_cache(maxsize=1)
def get_vector_db() -> Chroma:
    """Embed the chunks once and keep them in an in-memory Chroma store."""
    from langchain_huggingface import HuggingFaceEmbeddings

    return Chroma.from_documents(load_chunks(), HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL))


@tool
def search_legal_documents(query: str) -> str:
    """Search the legal documents knowledge base for contract clauses and penalties."""
    docs = get_vector_db().similarity_search(query, k=3)
    return "\n\n".join(f"[Source: {d.metadata['source']}]\n{d.page_content}" for d in docs)


@tool
def query_matter_database(sql_query: str) -> str:
    """Run a read-only SQLite SELECT query. Table: Lawyers(id, name, specialty)."""
    try:
        # mode=ro: the LLM writes this SQL, so it must not be able to change the data
        with closing(sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)) as conn:
            return str(conn.execute(sql_query).fetchall())
    except sqlite3.Error as e:
        return f"Database error: {e}"


async def _call_mcp(contract_type: str) -> str:
    async with Client(MCP_SERVER) as client:
        result = await client.call_tool("fetch_template", {"contract_type": contract_type})
        return result.data


@tool
def mcp_fetch_template(contract_type: str) -> str:
    """Fetch a blank legal template from the MCP server (NDA, EMPLOYMENT or LEASE)."""
    try:
        return asyncio.run(_call_mcp(contract_type))
    except Exception as e:
        return f"MCP error: {e}"


TOOLS = [search_legal_documents, query_matter_database, mcp_fetch_template]
