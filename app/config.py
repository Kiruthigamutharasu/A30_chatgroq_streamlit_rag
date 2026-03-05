# =========================================
# PART 1 — Groq Setup & Basic Chat
# Task 1: ChatGroq Setup
# =========================================

# Step 1: Import libraries
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Step 2: Load environment variables
load_dotenv()

# Step 3: Initialize ChatGroq model
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)