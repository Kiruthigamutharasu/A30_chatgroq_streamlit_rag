# =========================================
# PART 3 — ChatGroq RAG Chain
# Task 6: Build RAG Chain
# =========================================

# Step 1: Imports
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import llm

# Step 2: Load vector DB
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever()

# Step 3: Prompt template
prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant.
Answer ONLY from provided context.

Context:
{context}

Question:
{question}
""")

def rag_chat(query):

    # Step 1: retrieve documents (NEW API)
    docs = retriever.invoke(query)

    # Step 2: build context
    context = "\n\n".join([d.page_content for d in docs])

    # Step 3: call LLM
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": query
    })

    return response.content
    