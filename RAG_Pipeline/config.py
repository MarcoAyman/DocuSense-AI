# RAG_Pipeline/config.py
import os

# --- Chunking Settings ---
# 512 is great for precise retrieval; 1024 is better for broad summaries.
CHUNK_SIZE = 1024 
# 10-20% of chunk_size is standard to prevent cutting sentences in half.
CHUNK_OVERLAP = 100

# --- PATH SETTINGS ---
# Get the absolute path of the directory where this file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Define where the ChromaDB data will be stored on disk
CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")

# --- MODEL SETTINGS ---
# The specific HuggingFace ID for the embedding model
# Note: Ensure you have enough VRAM for an 8B embedding model. 
# If slow, switch to "BAAI/bge-m3" or "Alibaba-NLP/gte-Qwen2-1.5B-instruct"
EMBEDDING_MODEL_ID = "BAAI/bge-small-en-v1.5" 

# The LLM Model ID for Groq (Free, Fast access to Llama 3.3 70B)
LLM_MODEL_ID = "llama-3.3-70b-versatile"
# --- API KEYS ---
# It is best practice to load these from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
