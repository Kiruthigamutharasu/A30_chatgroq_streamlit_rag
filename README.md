**# Assignment 30 — ChatGroq RAG Application with Streamlit UI

##  Project Overview
In this assignment, I built a Retrieval-Augmented Generation (RAG) chatbot using the Groq API and deployed it with a Streamlit-based chat interface.

The goal was to create a fast, document-based Question Answering system that retrieves relevant information from uploaded documents and generates grounded responses using a Large Language Model.

The application focuses on:
- Low-latency LLM inference using Groq
- Context-aware answers using RAG architecture
- Interactive chat experience using Streamlit

---

##  Architecture Overview

User Question  
⬇  
Streamlit Chat UI  
⬇  
RAG Pipeline  
⬇  
FAISS Vector Store Retrieval  
⬇  
Context + Prompt Template  
⬇  
ChatGroq LLM  
⬇  
Grounded Answer Displayed

---

## Technologies Used

- Python 3.11
- Streamlit
- LangChain
- ChatGroq (Groq API)
- FAISS Vector Database
- HuggingFace Embeddings
- Sentence Transformers
- dotenv (Environment variables)

---

## Project Structure
A30_chatgroq_streamlit_rag/
│
├── app/
│ ├── config.py
│ ├── rag_chain.py
│ └── vector_store.py
│
├── data/sample_docs/
│ ├── ai_notes.pdf
│ └── llm_intro.pdf
│
├── faiss_index/
├── streamlit_app.py
├── requirements.txt
├── observations.md
└── README.md


---

##  Setup Instructions

### 1️⃣ Create Virtual Environment (Python 3.11)

```bash
py -3.11 -m venv venv
venv\Scripts\activate

Install Dependencies
pip install -r requirements.txt
3️⃣ Add Environment Variables

Create .env file:

GROQ_API_KEY=your_api_key_here

4️⃣ Create Vector Database
python -c "from app.vector_store import create_vector_store; create_vector_store()"

5️⃣ Run Streamlit App
streamlit run streamlit_app.py

Open browser:

http://localhost:8501

Features Implemented:

ChatGroq integration with LangChain

Document loading and chunking

Embedding generation

FAISS vector search

Context-grounded response generation

Streamlit chat interface

Session state for chat history

Multi-turn conversation support

Testing Performed:

I tested the chatbot using:
Initial factual questions from documents
Follow-up conversational questions
Out-of-context questions

The chatbot successfully:

Retrieved relevant document chunks
Maintained chat history
Avoided hallucinating outside document context

**Challenges I Faced**

During development, I encountered several practical issues:

I faced import errors due to LangChain version updates where some methods like get_relevant_documents() were deprecated. I fixed this by switching to the newer invoke() API.

Initially, VS Code could not detect installed libraries because the wrong Python interpreter was selected. I resolved this by configuring the Python 3.11 virtual environment correctly.

I also faced embedding warnings related to HuggingFace models, which I learned were deprecation notices rather than actual errors.

Understanding how retriever, prompt template, and LLM chain connect together in LangChain took some experimentation, but building the pipeline step by step helped me understand the RAG workflow clearly.

These challenges helped me better understand real-world debugging and dependency management.

 Results & Observations

Groq responses were noticeably fast compared to traditional APIs.

RAG ensured answers stayed grounded in uploaded documents.

Streamlit allowed rapid UI creation without frontend complexity.

Conclusion

Through this assignment, I implemented a complete end-to-end RAG chatbot system combining backend AI logic with an interactive UI. The project helped me understand document retrieval, prompt engineering, and real-time LLM integration in a practical setup.