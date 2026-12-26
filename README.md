# Legal RAG Assistant

A chat assistant that answers questions about contracts and lawyers. A LangGraph agent picks the right tool for each question, and cites the source file when it uses a contract.

Built as my capstone project for the DotPy AI and Data Science diploma.

> The contracts and lawyers are **synthetic sample data**. This is a learning project, not legal advice.

## How it works

```mermaid
flowchart LR
    U[User] --> S[Streamlit chat]
    S --> A[LangGraph agent + Gemini]
    A --> R[Document search<br/>Chroma + BGE embeddings]
    A --> Q[SQL query<br/>SQLite, read-only]
    A --> M[Legal templates<br/>FastMCP server]
```

| Question | Tool |
|---|---|
| What is the penalty for violating the NDA in contract 5? | Document search |
| Who specializes in Corporate Law? | SQL query |
| Fetch a standard NDA template | MCP server |
| Who won the Champions League? | None: the assistant is told to refuse |

## Run it

You need Python 3.10+ and a Gemini API key.

```bash
git clone https://github.com/mohamedsammos66-hue/legal-rag-assistant.git
cd legal-rag-assistant
pip install -r requirements.txt
cp .env.example .env          # then put your key in .env
python -m src.setup_data      # creates the sample contracts and database
streamlit run app.py
```

The first question is slow because the embedding model is downloaded.

To run it on Google Colab, open `legal_rag_assistant.ipynb`.

## Tests

```bash
python -m pytest
```

The tests cover the three tools and need no API key.

## Project structure

```
app.py                      Streamlit chat interface
src/agent.py                Agent and system prompt
src/tools.py                The three tools
src/mcp_server.py           FastMCP template server
src/setup_data.py           Creates the sample data
src/create_eval_dataset.py  Uploads 5 test questions to LangSmith (optional)
tests/                      Tool tests
```

## Limitations

- The 21 contracts are short and almost identical, so retrieval is not tested on realistic documents.
- The LangSmith dataset is created, but automatic scoring is not implemented yet.
