# =========================================
# PART 2 — RAG Backend Pipeline
# Task 3: Document Loading & Text Splitting
# =========================================

# Step 1: Import libraries
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

DATA_PATH = "data/sample_docs"

def create_vector_store():

    # Step 2: Load documents
    documents = []
    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(DATA_PATH, file))
            documents.extend(loader.load())

    # Step 3: Split documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    # =========================================
    # Task 4: Embeddings & Vector Store
    # =========================================

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.from_documents(chunks, embeddings)

    db.save_local("faiss_index")