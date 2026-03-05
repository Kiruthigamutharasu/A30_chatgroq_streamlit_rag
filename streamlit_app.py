# =========================================
# PART 4 — Streamlit UI
# Task 7 & 8: Streamlit Chat Interface
# =========================================

# Step 1: Imports
import streamlit as st
from app.rag_chain import rag_chat

st.set_page_config(page_title="Groq RAG Chatbot")

st.title(" ChatGroq RAG Assistant")

# Step 2: Session state for history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Step 3: Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Step 4: User input
query = st.chat_input("Ask about your documents...")

if query:
    st.session_state.messages.append(
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):
        st.write(query)

    # Step 5: Generate answer using RAG
    answer = rag_chat(query)

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )