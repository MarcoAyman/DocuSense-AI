#This file initializes the Intelligence (LLM) and the Translator (Embeddings).
# RAG_Pipeline/models.py
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from RAG_Pipeline.config import LLM_MODEL_ID, EMBEDDING_MODEL_ID, GROQ_API_KEY

class ModelManager:
    """
    Handles the initialization of the Large Language Model and Embedding Model.
    """
    
    @staticmethod
    def get_embedding_model():
        """
        Loads the Qwen embedding model from HuggingFace.
        This runs locally on your machine.
        """
        print(f"🧠 Loading Embedding Model: {EMBEDDING_MODEL_ID}...")
        # trust_remote_code=True is often needed for newer custom architectures like Qwen
        embed_model = HuggingFaceEmbedding(
            model_name=EMBEDDING_MODEL_ID,
            trust_remote_code=True 
        )
        return embed_model

    @staticmethod
    def get_llm():
        """
        Initializes the Llama-3.3-70B model via Groq API.
        Groq is chosen for extreme speed and free tier availability for this model.
        """
        if not GROQ_API_KEY:
            raise ValueError("❌ Groq API Key is missing. Please set GROQ_API_KEY in your env.")
            
        print(f"🤖 Initializing LLM: {LLM_MODEL_ID}...")
        llm = Groq(model=LLM_MODEL_ID, api_key=GROQ_API_KEY)
        return llm