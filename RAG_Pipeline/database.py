# We set up ChromaDB here to store the vectors.
# RAG_Pipeline/database.py
import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext
from RAG_Pipeline.config import CHROMA_PATH

class VectorDB:
    """
    Manages the ChromaDB connection and storage context.
    """
    
    def __init__(self):
        # Create a persistent client that saves data to disk
        self.client = chromadb.PersistentClient(path=CHROMA_PATH)
        self.collection_name = "pdf_chat_collection"

    def get_vector_store(self):
        """
        Returns the ChromaVectorStore object linked to our collection.
        """
        # Create or get the collection
        chroma_collection = self.client.get_or_create_collection(self.collection_name)
        
        # Connect LlamaIndex to this Chroma collection
        vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
        return vector_store

    def get_storage_context(self):
        """
        Helper to create a full StorageContext for LlamaIndex indexing.
        """
        vector_store = self.get_vector_store()
        storage_context = StorageContext.from_defaults(vector_store=vector_store)
        return storage_context