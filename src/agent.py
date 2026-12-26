"""The LangGraph agent: Gemini decides which tool to call, then answers from the result."""
import os

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from src.tools import TOOLS

SYSTEM_PROMPT = """You are an expert Legal Assistant AI.
Your available tools are:
1. search_legal_documents: For contract clauses and penalties.
2. query_matter_database: For finding lawyers and their specialties.
3. mcp_fetch_template: For getting blank contract templates.

RULES:
- Persona: Be highly professional and precise.
- Refusal: ONLY answer questions related to law, contracts, lawyers, or the provided documents.
  For anything else, reply: "I apologize, but I am a legal assistant and can only answer legal or contract-related queries."
- Citations: When you use search_legal_documents, cite the source file in your answer
  (e.g. "According to docs/contract_001.txt...").
"""


def build_agent():
    llm = ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash"), temperature=0)
    return create_agent(llm, TOOLS, system_prompt=SYSTEM_PROMPT)
