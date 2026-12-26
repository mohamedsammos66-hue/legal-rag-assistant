"""Streamlit chat interface."""
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from src.agent import build_agent  # noqa: E402  (needs the API key loaded first)

st.set_page_config(page_title="Legal RAG Assistant", page_icon="⚖️")
st.title("⚖️ Legal RAG Assistant")
st.caption("Demo on synthetic contracts. Not legal advice.")

agent = st.cache_resource(build_agent)()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a legal question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Analyzing legal context..."):
                # Send the whole chat so follow-up questions keep their context
                result = agent.invoke({"messages": list(st.session_state.messages)})
            answer = result["messages"][-1].text
            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            st.session_state.messages.pop()  # drop the unanswered question
            st.error(f"An error occurred: {e}")
